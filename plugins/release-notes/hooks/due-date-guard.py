#!/usr/bin/env python3
"""PreToolUse guard: block a Jira write that sets a due date later than the rules allow.

The limits are read from rules/jira-rules.md (section 2: High priority limit;
section 3: ceiling), so the dates are written in one place only.

Exit 2 blocks the call; the message on stderr is shown to Claude.
Exit 0 lets it through. A call with no due date is always allowed.

If a call sets a due date but the priority is not in the same call, the ceiling
is applied. The High-priority limit is then checked by the due-date-checker step.
"""
import json
import re
import sys
from datetime import datetime
from pathlib import Path

RULES = Path(__file__).resolve().parents[1] / "rules" / "jira-rules.md"
WRITE_TOOLS = ("mcp__atlassian__editJiraIssue", "mcp__atlassian__executeWrite")
DATE_RE = re.compile(
    r"\b(\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \d{4})\b"
)
DUE_NAMES = ("duedate", "due date")


def parse_date(text):
    for fmt in ("%d %B %Y", "%Y-%m-%d"):
        try:
            return datetime.strptime(text.strip(), fmt).date()
        except ValueError:
            pass
    raise ValueError(f"cannot read the date '{text}'")


def limits():
    """Return (ceiling, high_priority_limit) from jira-rules.md sections 2 and 3."""
    sections, current = {}, None
    for line in RULES.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^## (\d+)\.", line)
        if m:
            current = m.group(1)
            sections.setdefault(current, [])
        elif current:
            sections[current].append(line)

    high = ceiling = None
    for line in sections.get("2", []):
        m = DATE_RE.search(line)
        if m and "High priority" in line:
            high = parse_date(m.group(1))
    for line in sections.get("3", []):
        m = DATE_RE.search(line)
        if m and ceiling is None:
            ceiling = parse_date(m.group(1))
    if high is None or ceiling is None:
        raise ValueError("the limits were not found in jira-rules.md sections 2 and 3")
    return ceiling, high


def priority_name(value):
    if isinstance(value, dict):
        return str(value.get("name", ""))
    return str(value) if isinstance(value, str) else ""


def collect(node, dates, priorities):
    """Find every due date and priority in the tool input, however it is nested."""
    if isinstance(node, dict):
        name = str(node.get("name") or node.get("id") or node.get("key") or "").lower()
        if "duedate" in node and node["duedate"] is not None:
            dates.append(node["duedate"])
        if name in DUE_NAMES and node.get("value") is not None:
            dates.append(node["value"])
        if name == "priority" and "value" in node:
            priorities.append(priority_name(node["value"]))
        if "priority" in node:
            priorities.append(priority_name(node["priority"]))
        for value in node.values():
            collect(value, dates, priorities)
    elif isinstance(node, list):
        for value in node:
            collect(value, dates, priorities)


def main():
    try:
        event = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0
    if event.get("tool_name") not in WRITE_TOOLS:
        return 0

    dates, priorities = [], []
    collect(event.get("tool_input", {}), dates, priorities)
    if not dates:
        return 0

    try:
        ceiling, high = limits()
    except (OSError, ValueError) as error:
        print(f"Due date guard blocked the write: {error}.", file=sys.stderr)
        return 2

    known = any(priorities)
    is_high = any(p in ("High", "Highest") for p in priorities)
    limit = min(ceiling, high) if is_high else ceiling
    for raw in dates:
        try:
            due = parse_date(str(raw))
        except ValueError as error:
            print(f"Due date guard blocked the write: {error}.", file=sys.stderr)
            return 2
        if not known and due > high:
            print(
                f"Due date guard blocked the write: {due} is later than {high}, the High-priority limit, "
                "and the priority is not in this call, so the limit cannot be checked. Include the priority "
                "in the same call (Standard or High), or set the due date to "
                f"{high} or earlier.",
                file=sys.stderr,
            )
            return 2
        if due > limit:
            kind = "High-priority" if is_high else "ceiling"
            print(
                f"Due date guard blocked the write: {due} is later than the {kind} limit {limit} "
                f"(jira-rules.md sections 2 and 3). Set the due date to {limit} or earlier.",
                file=sys.stderr,
            )
            return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
