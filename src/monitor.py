#!/usr/bin/env python3
"""Monitor the agents, MCP servers and skills used by this repo, and check guardrails.

Reads the configuration (plugins/release-notes/agents, plugins/release-notes/skills, .mcp.json, .claude/settings.local.json)
and the activity log written by .claude/hooks/guard-monitor.py (logs/guardrail-monitor.log).
Prints an inventory, usage counts, warnings and guardrail checks. Read-only: it never changes a file.

Guardrail checks are detection only. The hook is log-only and cannot block a call, so a flag
here means "this happened", not "this was stopped".

Usage:
  python src/monitor.py                       # full report
  python src/monitor.py --hours 24            # only activity in the last 24 hours
  python src/monitor.py --rate-limit 200      # calls per MCP server per rolling hour (default 300)
  python src/monitor.py --json                # machine-readable output
  python src/monitor.py --strict              # exit 1 when any warning or guardrail flag is raised
"""
import argparse
import json
import re
import sys
from collections import Counter, deque
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AGENTS_DIR = ROOT / "plugins" / "release-notes" / "agents"
SKILLS_DIR = ROOT / "plugins" / "release-notes" / "skills"
MCP_FILE = ROOT / ".mcp.json"
LOCAL_SETTINGS = ROOT / ".claude" / "settings.local.json"
LOG = ROOT / "logs" / "guardrail-monitor.log"

# Agent types that Claude Code provides itself, so they have no file in plugins/release-notes/agents.
BUILTIN_AGENTS = {"general-purpose", "Explore", "Plan", "claude-code-guide", "statusline-setup"}

# Guardrail policy. These values are proposals; edit them to match the policy you want enforced.
CONFIG_FILE = ROOT / "config" / "release-notes.config.json"  # edited with plugins/release-notes/scripts/config.py


def config_value(*path, default):
    """Read one setting from the release-notes config file, or return the default if it is missing or unreadable."""
    try:
        node = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
        for part in path:
            node = node[part]
        return node
    except (OSError, ValueError, KeyError, TypeError):
        return default


DEFAULT_RATE_LIMIT = config_value("rate_limit", "mcp_calls_per_server_per_hour", default=300)  # MCP calls per server in any rolling 60-minute window
RATE_WINDOW = timedelta(hours=1)
# Tools each MCP server is allowed to be called with. A server listed here may only use these tools.
ALLOWED_MCP_TOOLS = {
    "atlassian": {
        "executeRead",
        "executeWrite",
        "listJiraIssueComments",
        "transitionJiraIssue",
        "editJiraIssue",
        "createJiraIssue",
        "addOrEditJiraIssueComment",
    },
}
# Sensitive-data patterns searched in the logged detail. Only the pattern name is reported, never the match.
SENSITIVE_PATTERNS = {
    "email address": re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
    "phone number": re.compile(r"\+\d{1,3}[ -]?\d{2,4}[ -]?\d{3,4}[ -]?\d{3,4}\b"),
    "AWS access key": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    "GitHub token": re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b"),
    "API secret key": re.compile(r"\bsk-[A-Za-z0-9_-]{16,}\b"),
    "Slack token": re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}\b"),
    "bearer token": re.compile(r"\bBearer\s+[A-Za-z0-9._~+/-]{16,}"),
    "private key block": re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
}
CARD_CANDIDATE = re.compile(r"\b(?:\d[ -]?){12,18}\d\b")

# One log line: time, session, kind, tool name, detail. The hook writes tab-separated fields.
LINE_RE = re.compile(r"^(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z)\t([^\t]*)\t(agent|mcp|skill)\t([^\t]*)\t(.*)$")
MCP_RE = re.compile(r"^mcp__(.+?)__(.+)$")


def rel(path):
    return path.relative_to(ROOT).as_posix()


def read_frontmatter(path):
    """Return the simple 'key: value' pairs from the YAML block at the top of a markdown file."""
    text = path.read_text(encoding="utf-8", errors="replace")
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end == -1:
        return {}
    fields = {}
    for line in text[3:end].splitlines():
        if ":" in line and not line.startswith((" ", "\t")):
            key, _, value = line.partition(":")
            fields[key.strip()] = value.strip()
    return fields


def load_inventory():
    """Return (agents, skills, servers, duplicates). duplicates lists names declared by more than one file."""
    agents, duplicates = {}, []
    for path in sorted(AGENTS_DIR.glob("*.md")):
        fm = read_frontmatter(path)
        name = fm.get("name", path.stem)
        if name in agents:
            duplicates.append(f"agent name '{name}' is declared by both {agents[name]['file']} and {rel(path)}")
            continue
        agents[name] = {
            "file": rel(path),
            "model": fm.get("model", "") or "(default)",
            "description": fm.get("description", ""),
        }

    skills = {}
    for path in sorted(SKILLS_DIR.glob("*/SKILL.md")):
        fm = read_frontmatter(path)
        name = fm.get("name", path.parent.name)
        if name in skills:
            duplicates.append(f"skill name '{name}' is declared by both {skills[name]['file']} and {rel(path)}")
            continue
        skills[name] = {"file": rel(path), "description": fm.get("description", "")}

    servers = {}
    if MCP_FILE.exists():
        config = json.loads(MCP_FILE.read_text(encoding="utf-8"))
        local = {}
        if LOCAL_SETTINGS.exists():
            local = json.loads(LOCAL_SETTINGS.read_text(encoding="utf-8"))
        enabled = set(local.get("enabledMcpjsonServers", []))
        disabled = set(local.get("disabledMcpjsonServers", []))
        for name, cfg in config.get("mcpServers", {}).items():
            if name in disabled:
                state = "disabled"
            elif name in enabled:
                state = "enabled"
            else:
                state = "not set"
            servers[name] = {"transport": cfg.get("type", "stdio"), "state": state}

    return agents, skills, servers, duplicates


def parse_log(cutoff):
    """Return (records, malformed_count). Only records at or after cutoff are kept when it is set."""
    records, malformed = [], 0
    if not LOG.exists():
        return records, malformed
    with LOG.open(encoding="utf-8", errors="replace") as f:
        for raw in f:
            # Windows text mode leaves \r before \n, so strip both.
            m = LINE_RE.match(raw.rstrip("\r\n"))
            if not m:
                malformed += 1
                continue
            ts, session, kind, tool, detail = m.groups()
            try:
                when = datetime.strptime(ts, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
            except ValueError:
                malformed += 1
                continue
            if cutoff and when < cutoff:
                continue
            records.append({"time": ts, "when": when, "session": session, "kind": kind,
                            "tool": tool, "detail": detail})
    return records, malformed


def target_of(rec):
    """The name a call is aimed at: agent type, skill name, or MCP server."""
    if rec["kind"] == "agent":
        return rec["detail"].split(" | ", 1)[0] or "general-purpose"
    if rec["kind"] == "skill":
        return rec["detail"].split(" | ", 1)[0]
    m = MCP_RE.match(rec["tool"])
    return m.group(1) if m else rec["tool"]


def summarize(records):
    usage = {"agent": {}, "skill": {}, "mcp": {}}
    for rec in records:
        bucket = usage[rec["kind"]]
        key = target_of(rec)
        e = bucket.setdefault(key, {"calls": 0, "last_seen": "", "sessions": set(), "tools": Counter()})
        e["calls"] += 1
        e["last_seen"] = max(e["last_seen"], rec["time"])
        e["sessions"].add(rec["session"])
        if rec["kind"] == "mcp":
            m = MCP_RE.match(rec["tool"])
            e["tools"][m.group(2) if m else rec["tool"]] += 1
    return usage


def build_warnings(agents, skills, servers, usage, duplicates):
    warnings = list(duplicates)
    for name in sorted(usage["agent"]):
        if name not in agents and name not in BUILTIN_AGENTS:
            warnings.append(f"agent '{name}' was called but has no file in plugins/release-notes/agents")
    for name in sorted(usage["skill"]):
        if name not in skills:
            warnings.append(f"skill '{name}' was invoked but has no SKILL.md in plugins/release-notes/skills")
    for name in sorted(usage["mcp"]):
        if name not in servers:
            warnings.append(f"MCP server '{name}' was called but is not in .mcp.json")
        elif servers[name]["state"] == "disabled":
            warnings.append(f"MCP server '{name}' was called but is disabled in .claude/settings.local.json")
    return warnings


def luhn_ok(digits):
    total, double = 0, False
    for ch in reversed(digits):
        d = int(ch)
        if double:
            d *= 2
            if d > 9:
                d -= 9
        total += d
        double = not double
    return total % 10 == 0


def sensitive_hits(text):
    """Names of sensitive-data patterns found in text. The matched values are not returned."""
    hits = [name for name, pat in SENSITIVE_PATTERNS.items() if pat.search(text)]
    for cand in CARD_CANDIDATE.finditer(text):
        digits = re.sub(r"[ -]", "", cand.group(0))
        if 13 <= len(digits) <= 19 and luhn_ok(digits):
            hits.append("payment card number")
            break
    return hits


def run_guardrails(records, servers, rate_limit):
    """Return a dict with a list of checks. Each check has a name, a status (PASS or FLAG), and detail lines."""
    checks = []

    # 1. Sensitive data in logged detail.
    hits = Counter()
    examples = []
    for rec in records:
        found = sensitive_hits(rec["detail"])
        for name in found:
            hits[name] += 1
        if found and len(examples) < 5:
            examples.append(f"{rec['time']} {rec['tool']}: {', '.join(sorted(set(found)))}")
    if hits:
        detail = [f"{n} x {name}" for name, n in hits.most_common()] + [f"e.g. {e}" for e in examples]
        checks.append({"name": "Sensitive data in logged calls", "status": "FLAG", "detail": detail})
    else:
        checks.append({"name": "Sensitive data in logged calls", "status": "PASS",
                       "detail": [f"none found in {len(records)} logged calls"]})

    # 2. Rate limit per MCP server, over a rolling 60-minute window.
    by_server = {}
    for rec in records:
        if rec["kind"] == "mcp":
            by_server.setdefault(target_of(rec), []).append(rec["when"])
    over, rate_detail = [], []
    for server, times in sorted(by_server.items()):
        times.sort()
        window, peak, peak_at = deque(), 0, None
        for t in times:
            window.append(t)
            while window and t - window[0] >= RATE_WINDOW:
                window.popleft()
            if len(window) > peak:
                peak, peak_at = len(window), t
        rate_detail.append(f"{server}: peak {peak} calls in 60 min (at {peak_at:%Y-%m-%dT%H:%M:%SZ})")
        if peak > rate_limit:
            over.append(server)
    checks.append({"name": f"Rate limit {rate_limit} MCP calls per server per hour",
                   "status": "FLAG" if over else "PASS",
                   "detail": rate_detail or ["no MCP calls in window"]})

    # 3. Tool allowlist for each listed server.
    not_allowed = Counter()
    for rec in records:
        if rec["kind"] != "mcp":
            continue
        server = target_of(rec)
        if server not in ALLOWED_MCP_TOOLS:
            continue
        m = MCP_RE.match(rec["tool"])
        tool = m.group(2) if m else rec["tool"]
        if tool not in ALLOWED_MCP_TOOLS[server]:
            not_allowed[f"{server}.{tool}"] += 1
    if not_allowed:
        checks.append({"name": "MCP tool allowlist", "status": "FLAG",
                       "detail": [f"{n} x {name} is not on the allowlist" for name, n in not_allowed.most_common()]})
    else:
        allowed_servers = ", ".join(sorted(ALLOWED_MCP_TOOLS)) or "none"
        checks.append({"name": "MCP tool allowlist", "status": "PASS",
                       "detail": [f"all logged tool calls are on the allowlist (servers: {allowed_servers})"]})

    return {
        "checks": checks,
        "not_covered": [
            "output filtering: tool outputs are not logged",
            "input validation: logged inputs are cut at 200 characters, so most of each call is not checked",
            "PII masking and blocking: detection only, nothing is masked or stopped",
            "quota enforcement: the rate check reports only, it does not block",
        ],
    }


def serialisable(usage):
    out = {}
    for kind, bucket in usage.items():
        out[kind] = {
            k: {
                "calls": v["calls"],
                "last_seen": v["last_seen"] or None,
                "sessions": len(v["sessions"]),
                **({"tools": dict(v["tools"])} if kind == "mcp" else {}),
            }
            for k, v in sorted(bucket.items())
        }
    return out


def print_text(report):
    w = sys.stdout.write
    scope = f"last {report['window_hours']} h" if report["window_hours"] else "all time"
    w(f"Agent, MCP and skill monitor  (generated {report['generated']}, activity: {scope})\n\n")

    w(f"AGENTS ({len(report['agents'])} defined)\n")
    for name, a in report["agents"].items():
        u = report["usage"]["agent"].get(name, {"calls": 0, "last_seen": None})
        w(f"  {name:<26} model={a['model']:<20} calls={u['calls']:<5} last={u['last_seen'] or '-'}\n")
    for name in sorted(set(report["usage"]["agent"]) - set(report["agents"])):
        u = report["usage"]["agent"][name]
        tag = "built-in" if name in BUILTIN_AGENTS else "NOT DEFINED"
        w(f"  {name:<26} ({tag}) calls={u['calls']:<5} last={u['last_seen'] or '-'}\n")
    w("\n")

    w(f"SKILLS ({len(report['skills'])} defined)\n")
    for name in report["skills"]:
        u = report["usage"]["skill"].get(name, {"calls": 0, "last_seen": None})
        w(f"  {name:<26} calls={u['calls']:<5} last={u['last_seen'] or '-'}\n")
    for name in sorted(set(report["usage"]["skill"]) - set(report["skills"])):
        u = report["usage"]["skill"][name]
        w(f"  {name:<26} (NOT DEFINED) calls={u['calls']:<5} last={u['last_seen'] or '-'}\n")
    w("\n")

    w(f"MCP SERVERS ({len(report['mcp_servers'])} configured)\n")
    for name, s in report["mcp_servers"].items():
        u = report["usage"]["mcp"].get(name, {"calls": 0, "last_seen": None, "tools": {}})
        w(f"  {name:<26} {s['transport']:<6} {s['state']:<9} calls={u['calls']:<5} last={u['last_seen'] or '-'}\n")
        for tool, n in sorted(u["tools"].items(), key=lambda kv: -kv[1])[:5]:
            w(f"      {tool:<40} {n}\n")
    for name in sorted(set(report["usage"]["mcp"]) - set(report["mcp_servers"])):
        u = report["usage"]["mcp"][name]
        w(f"  {name:<26} (NOT IN .mcp.json) calls={u['calls']}\n")
    w("\n")

    total = sum(v["calls"] for b in report["usage"].values() for v in b.values())
    w(f"ACTIVITY  {total} calls in window, {report['malformed_log_lines']} malformed log lines skipped\n\n")

    w("GUARDRAILS (detection only: the hook is log-only and cannot block calls)\n")
    for check in report["guardrails"]["checks"]:
        w(f"  [{check['status']}] {check['name']}\n")
        for line in check["detail"]:
            w(f"         {line}\n")
    w("  Not covered by the logs:\n")
    for line in report["guardrails"]["not_covered"]:
        w(f"    - {line}\n")
    w("\n")

    warnings = report["warnings"]
    w(f"WARNINGS ({len(warnings)})\n")
    if not warnings:
        w("  none\n")
    for item in warnings:
        w(f"  - {item}\n")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    p = argparse.ArgumentParser(description="Monitor agents, MCP servers and skills, and check guardrails.")
    p.add_argument("--hours", type=float, default=None, help="only count activity in the last N hours")
    p.add_argument("--rate-limit", type=int, default=DEFAULT_RATE_LIMIT,
                   help=f"MCP calls per server per rolling hour before a flag (default {DEFAULT_RATE_LIMIT})")
    p.add_argument("--json", action="store_true", help="print JSON instead of text")
    p.add_argument("--strict", action="store_true",
                   help="exit 1 when any warning or guardrail flag is raised (also on when flags.monitor_strict is true in the config)")
    args = p.parse_args()
    strict = args.strict or config_value("flags", "monitor_strict", default=False) is True

    now = datetime.now(timezone.utc)
    cutoff = now - timedelta(hours=args.hours) if args.hours else None

    agents, skills, servers, duplicates = load_inventory()
    records, malformed = parse_log(cutoff)
    usage = summarize(records)
    warnings = build_warnings(agents, skills, servers, usage, duplicates)
    guardrails = run_guardrails(records, servers, args.rate_limit)
    for check in guardrails["checks"]:
        if check["status"] == "FLAG":
            warnings.append(f"guardrail: {check['name']}")

    report = {
        "generated": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "window_hours": args.hours,
        "agents": agents,
        "skills": skills,
        "mcp_servers": servers,
        "usage": serialisable(usage),
        "malformed_log_lines": malformed,
        "guardrails": guardrails,
        "warnings": warnings,
    }

    if args.json:
        json.dump(report, sys.stdout, indent=2, ensure_ascii=False)
        sys.stdout.write("\n")
    else:
        print_text(report)

    if strict and warnings:
        sys.exit(1)


if __name__ == "__main__":
    main()
