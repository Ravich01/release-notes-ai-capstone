#!/usr/bin/env python3
"""Log-only guardrail monitor for MCP calls, agent launches and skill invocations.

Claude Code runs this after each matching tool call and passes the call as JSON on stdin.
It appends one line to logs/guardrail-monitor.log. It never blocks anything: it always exits 0,
and any error is ignored so the monitor cannot break a tool call.
"""
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LOG = ROOT / "logs" / "guardrail-monitor.log"
MAX_FIELD = 200


def kind_of(tool_name):
    if tool_name.startswith("mcp__"):
        return "mcp"
    if tool_name == "Agent":
        return "agent"
    if tool_name == "Skill":
        return "skill"
    return None


def describe(tool_name, tool_input):
    """A short, single-line summary of the call. Only the fields that name the target are kept."""
    if tool_name == "Agent":
        parts = [tool_input.get("subagent_type") or "general-purpose", tool_input.get("description", "")]
    elif tool_name == "Skill":
        parts = [tool_input.get("skill", ""), tool_input.get("args", "")]
    else:
        parts = [json.dumps(tool_input, ensure_ascii=False, sort_keys=True)]
    text = " | ".join(str(p) for p in parts if p)
    text = " ".join(text.split())
    return text[:MAX_FIELD] + ("..." if len(text) > MAX_FIELD else "")


def main():
    try:
        event = json.load(sys.stdin)
        tool_name = event.get("tool_name", "")
        kind = kind_of(tool_name)
        if kind is None:
            return
        tool_input = event.get("tool_input") or {}
        now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        session = str(event.get("session_id", ""))[:8]
        line = f"{now}\t{session}\t{kind}\t{tool_name}\t{describe(tool_name, tool_input)}\n"
        LOG.parent.mkdir(parents=True, exist_ok=True)
        with LOG.open("a", encoding="utf-8") as f:
            f.write(line)
    except Exception:
        pass  # Log-only: never fail the tool call.


if __name__ == "__main__":
    main()
    sys.exit(0)
