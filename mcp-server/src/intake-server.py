#!/usr/bin/env python3
"""Intake MCP server: lets outside software add changes to the release-notes samples.

Speaks MCP over stdio (newline-delimited JSON-RPC 2.0). Standard library only.

Tools:
  list_modules  Lists the modules (product names) and their Jira epic keys.
  add_changes   Adds one or more changes to a module or an epic.

Resources (read-only reference data, see resources/list):
  release-notes://terminology   terms.csv: banned terms and approved replacements
  release-notes://spelling      spelling.csv: misspellings and corrections
  release-notes://jira-rules    rules/jira-rules.md: the Jira rules, one copy
  release-notes://checklist     release-notes-checklist SKILL.md: the review checks

Per change, only `summary` is required. `type`, `audience` and `action_required`
are optional. If `type` is missing it is inferred from the summary with the rules in
plugins/release-notes/skills/release-note-categories/SKILL.md, and the response flags it so a writer
can confirm it. `audience` defaults to "All users" and `action_required` to "None".

The target is given as `module` (product name), `epic` (Jira key), or both if they agree.
Added changes are written to samples/<sample>-changes.json without a Jira key. The
release-notes-updater agent creates their Story under the epic on the next update.

Run:  python mcp-server/src/intake-server.py [--samples-dir PATH]
"""
import argparse
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
DEFAULT_SAMPLES = ROOT / "samples"

PROTOCOL_VERSION = "2025-06-18"
SERVER_INFO = {"name": "release-notes-intake", "version": "1.0.0"}
INSTRUCTIONS = (
    "Adds changes to the release-notes samples. Call list_modules first to see valid "
    "module names and Jira epic keys. Each change needs a summary. Give a module or an epic."
)

CHANGE_TYPES = ["feature", "improvement", "fix", "known_issue", "breaking"]
CHANGE_KEYS = {"summary", "type", "audience", "action_required"}
MAX_SUMMARY = 500
MAX_BATCH = 100

# Same order as the release-note-categories skill: breaking, known issue, fix, feature, improvement.
TYPE_RULES = [
    ("breaking", r"\bremoved\b|\bno longer (supported|available|offered)\b|\bdropped\b|"
                 r"\breplaced by\b|\bmust migrate\b|\bincompatible\b|\buse the .+ instead\b|"
                 r"\bretired\b|\bdeprecated\b"),
    ("known_issue", r"\bknown issue\b|\bnot fixed\b|\bwill be fixed in\b|\bworkaround\b|"
                    r"\bmay\b|\bcan occur\b|\bup to\b"),
    ("fix", r"\bfixed\b|\bresolved\b|\bcorrected\b|\bfailed to\b|\bno longer (crashes|fails)\b"),
    ("feature", r"\badded\b|\bnew\b|\bintroduces\b|\bnow lets\b|\ballows\b"),
]


def log(msg):
    sys.stderr.write(f"[intake] {msg}\n")
    sys.stderr.flush()


def infer_type(summary):
    text = summary.lower()
    for kind, pattern in TYPE_RULES:
        if re.search(pattern, text):
            return kind
    return "improvement"


def norm(text):
    return re.sub(r"[^a-z0-9]+", " ", text.lower()).strip()


def dedupe_key(summary):
    # Same idea as extract() in src/run-pipeline.py: ignore ticket ids like (NW-1042).
    return norm(re.sub(r"\(?\b[A-Z]{2,6}-\d{2,6}\)?", "", summary))


class ToolError(Exception):
    pass


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_json_atomic(path, data):
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    os.replace(tmp, path)


def load_samples(samples_dir):
    """Return {sample: {"epic", "product", "version", "path", "data"}} for every mapped sample."""
    mapping = read_json(samples_dir / "jira-map.json")
    out = {}
    for sample, info in mapping["samples"].items():
        path = samples_dir / f"{sample}-changes.json"
        if not path.exists():
            continue
        data = read_json(path)
        out[sample] = {
            "epic": info.get("epic"),
            "product": data.get("product", ""),
            "version": data.get("version", ""),
            "path": path,
            "data": data,
        }
    return out


def resolve_target(samples, module, epic):
    if not module and not epic:
        raise ToolError("Give either 'module' (module name) or 'epic' (Jira epic key).")

    by_epic = by_module = None
    if epic:
        matches = [s for s, v in samples.items() if (v["epic"] or "").upper() == epic.strip().upper()]
        if not matches:
            known = ", ".join(sorted(v["epic"] for v in samples.values() if v["epic"]))
            raise ToolError(f"No module has epic '{epic}'. Known epics: {known}.")
        by_epic = matches[0]
    if module:
        matches = [s for s, v in samples.items() if norm(v["product"]) == norm(module)]
        if not matches:
            known = ", ".join(sorted(v["product"] for v in samples.values()))
            raise ToolError(f"No module named '{module}'. Known modules: {known}.")
        by_module = matches[0]
    if by_epic and by_module and by_epic != by_module:
        raise ToolError(f"Module '{module}' and epic '{epic}' belong to different samples.")
    return by_epic or by_module


def check_change(raw):
    """Return (change, type_inferred, None) or (None, False, reason)."""
    if not isinstance(raw, dict):
        return None, False, "change must be an object"
    unknown = set(raw) - CHANGE_KEYS
    if unknown:
        return None, False, f"unknown field(s): {', '.join(sorted(unknown))}"
    summary = raw.get("summary")
    if not isinstance(summary, str) or not summary.strip():
        return None, False, "summary is required"
    summary = summary.strip()
    if len(summary) > MAX_SUMMARY:
        return None, False, f"summary is longer than {MAX_SUMMARY} characters"

    ctype = raw.get("type")
    inferred = False
    if ctype in (None, ""):
        ctype, inferred = infer_type(summary), True
    elif ctype not in CHANGE_TYPES:
        return None, False, f"type '{ctype}' is not one of {', '.join(CHANGE_TYPES)}"

    audience = str(raw.get("audience") or "").strip() or "All users"
    action = str(raw.get("action_required") or "").strip() or "None"
    change = {"id": None, "type": ctype, "summary": summary, "audience": audience, "action_required": action}
    return change, inferred, None


def tool_list_modules(samples_dir, _args):
    samples = load_samples(samples_dir)
    modules = [
        {"module": v["product"], "epic": v["epic"], "version": v["version"],
         "changes": len(v["data"].get("changes", []))}
        for _, v in sorted(samples.items())
    ]
    return {"modules": modules}


def tool_add_changes(samples_dir, args):
    raw_changes = args.get("changes")
    if not isinstance(raw_changes, list) or not raw_changes:
        raise ToolError("'changes' must be a non-empty array.")
    if len(raw_changes) > MAX_BATCH:
        raise ToolError(f"At most {MAX_BATCH} changes per call.")

    samples = load_samples(samples_dir)
    sample = resolve_target(samples, args.get("module"), args.get("epic"))
    target = samples[sample]
    data = target["data"]
    existing = data.setdefault("changes", [])

    seen = {dedupe_key(c.get("summary", "")) for c in existing}
    next_num = max([int(c["id"][1:]) for c in existing if re.fullmatch(r"C\d+", c.get("id", ""))], default=0)

    added, skipped = [], []
    for index, raw in enumerate(raw_changes):
        change, inferred, problem = check_change(raw)
        if problem:
            skipped.append({"index": index, "reason": problem})
            continue
        key = dedupe_key(change["summary"])
        if not key:
            skipped.append({"index": index, "reason": "summary has no words after removing ticket ids"})
            continue
        if key in seen:
            skipped.append({"index": index, "reason": "a change with this summary already exists in this module"})
            continue
        seen.add(key)
        next_num += 1
        change["id"] = f"C{next_num}"
        existing.append(change)
        added.append({"index": index, "id": change["id"], "type": change["type"],
                      "type_inferred": inferred, "summary": change["summary"]})

    if added:
        write_json_atomic(target["path"], data)

    return {
        "module": target["product"],
        "epic": target["epic"],
        "file": target["path"].name,
        "added": added,
        "skipped": skipped,
        "next_step": ("Added changes have no Jira Story yet. Run the release-notes updater "
                      "with 'Create missing tickets: yes', then bash src/update-outputs.sh to rebuild outputs.")
        if added else None,
    }


TOOLS = [
    {
        "name": "list_modules",
        "description": "List the modules (product names) that changes can be added to, with each module's Jira epic key.",
        "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False},
    },
    {
        "name": "add_changes",
        "description": (
            "Add release-note changes to one module. Target the module by name or the Jira epic key "
            "(give one, or both if they agree). Each change needs only a summary. type is inferred if "
            "omitted; audience defaults to 'All users' and action_required to 'None'. Duplicate summaries "
            "in the same module are skipped. Partial success is allowed: results list what was added and what was skipped."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "module": {"type": "string", "description": "Module name, e.g. 'Northwind Finance App'."},
                "epic": {"type": "string", "description": "Jira epic key, e.g. 'KAN-4'."},
                "changes": {
                    "type": "array",
                    "minItems": 1,
                    "maxItems": MAX_BATCH,
                    "items": {
                        "type": "object",
                        "properties": {
                            "summary": {"type": "string", "maxLength": MAX_SUMMARY},
                            "type": {"type": "string", "enum": CHANGE_TYPES},
                            "audience": {"type": "string"},
                            "action_required": {"type": "string"},
                        },
                        "required": ["summary"],
                        "additionalProperties": False,
                    },
                },
            },
            "required": ["changes"],
            "additionalProperties": False,
        },
    },
]

HANDLERS = {"list_modules": tool_list_modules, "add_changes": tool_add_changes}

PLUGIN = ROOT / "plugins" / "release-notes"
RESOURCES = {
    "release-notes://terminology": ("terms.csv", PLUGIN / "skills" / "terminology-guard" / "terms.csv", "text/csv"),
    "release-notes://spelling": ("spelling.csv", PLUGIN / "skills" / "release-notes-style" / "spelling.csv", "text/csv"),
    "release-notes://jira-rules": ("jira-rules", PLUGIN / "rules" / "jira-rules.md", "text/markdown"),
    "release-notes://checklist": ("release-notes-checklist", PLUGIN / "skills" / "release-notes-checklist" / "SKILL.md", "text/markdown"),
}


def list_resources():
    return {"resources": [
        {"uri": uri, "name": name, "description": f"Read-only reference: {path.relative_to(ROOT).as_posix()}",
         "mimeType": mime}
        for uri, (name, path, mime) in RESOURCES.items()
    ]}


def read_resource(uri):
    """Return the text of one resource, or raise ValueError for an unknown or missing one."""
    if uri not in RESOURCES:
        raise ValueError(f"unknown resource: {uri}")
    name, path, mime = RESOURCES[uri]
    if not path.is_file():
        raise ValueError(f"resource file is missing: {path.relative_to(ROOT).as_posix()}")
    return {"contents": [{"uri": uri, "mimeType": mime,
                          "text": path.read_text(encoding="utf-8")}]}


def call_tool(samples_dir, name, args):
    handler = HANDLERS.get(name)
    if handler is None:
        return {"content": [{"type": "text", "text": f"Unknown tool: {name}"}], "isError": True}
    try:
        result = handler(samples_dir, args or {})
        is_error = name == "add_changes" and not result["added"]
    except ToolError as exc:
        result, is_error = {"error": str(exc)}, True
    except Exception as exc:  # keep the server alive; report the failure to the caller
        log(f"tool {name} failed: {exc!r}")
        result, is_error = {"error": f"internal error: {exc}"}, True
    return {"content": [{"type": "text", "text": json.dumps(result, indent=2, ensure_ascii=False)}],
            "isError": is_error}


def handle(message, samples_dir):
    method = message.get("method")
    msg_id = message.get("id")
    params = message.get("params") or {}
    if msg_id is None:  # notification, e.g. notifications/initialized: no reply
        return None
    if method == "initialize":
        result = {
            "protocolVersion": params.get("protocolVersion") or PROTOCOL_VERSION,
            "capabilities": {"tools": {}, "resources": {}},
            "serverInfo": SERVER_INFO,
            "instructions": INSTRUCTIONS,
        }
    elif method == "ping":
        result = {}
    elif method == "tools/list":
        result = {"tools": TOOLS}
    elif method == "tools/call":
        result = call_tool(samples_dir, params.get("name"), params.get("arguments"))
    elif method == "resources/list":
        result = list_resources()
    elif method == "resources/read":
        try:
            result = read_resource(params.get("uri", ""))
        except ValueError as exc:
            return {"jsonrpc": "2.0", "id": msg_id, "error": {"code": -32002, "message": str(exc)}}
    else:
        return {"jsonrpc": "2.0", "id": msg_id,
                "error": {"code": -32601, "message": f"method not found: {method}"}}
    return {"jsonrpc": "2.0", "id": msg_id, "result": result}


def serve(samples_dir):
    log(f"serving {samples_dir}")
    for raw_line in sys.stdin.buffer:
        line = raw_line.decode("utf-8").strip()
        if not line:
            continue
        try:
            message = json.loads(line)
        except ValueError:
            reply = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "parse error"}}
        else:
            reply = handle(message, samples_dir)
        if reply is not None:
            sys.stdout.buffer.write((json.dumps(reply) + "\n").encode("utf-8"))
            sys.stdout.buffer.flush()


def main():
    parser = argparse.ArgumentParser(description="MCP server that adds changes to the release-notes samples.")
    parser.add_argument("--samples-dir", type=Path, default=DEFAULT_SAMPLES,
                        help="Folder with jira-map.json and the *-changes.json files (default: samples/).")
    args = parser.parse_args()
    serve(args.samples_dir.resolve())


if __name__ == "__main__":
    main()
