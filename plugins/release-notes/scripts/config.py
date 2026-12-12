#!/usr/bin/env python3
"""Read and change the release-notes settings in config/release-notes.config.json.

Every value is checked against its type and range before it is written, so a bad
value is refused and the file is left as it was.

Usage:
  python plugins/release-notes/scripts/config.py init                 # write the file with defaults if missing
  python plugins/release-notes/scripts/config.py show                 # list every setting
  python plugins/release-notes/scripts/config.py get flags.monitor_strict
  python plugins/release-notes/scripts/config.py set flags.monitor_strict true
  python plugins/release-notes/scripts/config.py set samples.pdf_inputs_keep 3
  python plugins/release-notes/scripts/config.py set jira.flow '[{"from": "To Do", "to": "Review", "transition_id": "51"}]'
  python plugins/release-notes/scripts/config.py reset samples.pdf_inputs_keep
  python plugins/release-notes/scripts/config.py check                # validate the whole file

Booleans take true/false (also yes/no, on/off, 1/0). The jira.flow value is a JSON list.
"""
import argparse
import copy
import datetime as dt
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONFIG_PATH = ROOT / "config" / "release-notes.config.json"

DEFAULTS = {
    "flags": {
        "create_missing_tickets": True,
        "apply_jira_fixes": True,
        "monitor_strict": False,
    },
    "rate_limit": {
        "mcp_calls_per_server_per_hour": 300,
    },
    "samples": {
        "pdf_inputs_keep": 5,
    },
    "jira": {
        "new_ticket_status": "To Do",
        "high_priority_goes_to_review": True,
        "draft_to_review_after_days": 3,
        "review_before_due_days": 5,
        "due_date": {
            "standard": "2026-12-21",
            "high": "2026-12-18",
            "ceiling": "2026-12-21",
        },
        "flow": [
            {"from": "To Do", "to": "Review", "transition_id": "51"},
            {"from": "Review", "to": "SMEFeedback", "transition_id": "21"},
            {"from": "Completed", "to": "SMEFeedback", "transition_id": "21"},
            {"from": "SMEFeedback", "to": "Completed", "transition_id": "41"},
        ],
    },
}

# Each setting: (type, low, high). Ranges apply to int only.
RULES = {
    "flags.create_missing_tickets": ("bool",),
    "flags.apply_jira_fixes": ("bool",),
    "flags.monitor_strict": ("bool",),
    "rate_limit.mcp_calls_per_server_per_hour": ("int", 1, 100000),
    "samples.pdf_inputs_keep": ("int", 0, 1000),
    "jira.new_ticket_status": ("str",),
    "jira.high_priority_goes_to_review": ("bool",),
    "jira.draft_to_review_after_days": ("int", 0, 365),
    "jira.review_before_due_days": ("int", 0, 365),
    "jira.due_date.standard": ("date",),
    "jira.due_date.high": ("date",),
    "jira.due_date.ceiling": ("date",),
    "jira.flow": ("flow",),
}

TRUE_WORDS = {"true", "yes", "on", "1"}
FALSE_WORDS = {"false", "no", "off", "0"}


def leaves(tree, prefix=""):
    """Yield (dotted key, value) for every setting in a nested dict."""
    for name, value in tree.items():
        key = f"{prefix}{name}"
        if isinstance(value, dict):
            yield from leaves(value, key + ".")
        else:
            yield key, value


def get_setting(data, key):
    node = data
    for part in key.split("."):
        node = node[part]
    return node


def set_setting(data, key, value):
    parts = key.split(".")
    node = data
    for part in parts[:-1]:
        node = node[part]
    node[parts[-1]] = value


def parse_value(key, raw):
    """Turn the command-line text into a typed value, or raise ValueError."""
    kind = RULES[key][0]
    if kind == "bool":
        word = raw.strip().lower()
        if word in TRUE_WORDS:
            return True
        if word in FALSE_WORDS:
            return False
        raise ValueError(f"{key} takes true or false, not {raw!r}")
    if kind == "int":
        try:
            return int(raw.strip())
        except ValueError:
            raise ValueError(f"{key} takes a whole number, not {raw!r}") from None
    if kind == "date":
        try:
            return dt.date.fromisoformat(raw.strip()).isoformat()
        except ValueError:
            raise ValueError(f"{key} takes a date as YYYY-MM-DD, not {raw!r}") from None
    if kind == "flow":
        try:
            return json.loads(raw)
        except json.JSONDecodeError as exc:
            raise ValueError(f"{key} takes a JSON list: {exc}") from None
    return raw


def check_value(key, value):
    """Raise ValueError if the value does not fit the setting's rule."""
    rule = RULES[key]
    kind = rule[0]
    if kind == "bool" and not isinstance(value, bool):
        raise ValueError(f"{key} must be true or false")
    if kind == "int":
        if isinstance(value, bool) or not isinstance(value, int):
            raise ValueError(f"{key} must be a whole number")
        if not rule[1] <= value <= rule[2]:
            raise ValueError(f"{key} must be between {rule[1]} and {rule[2]}")
    if kind == "str" and (not isinstance(value, str) or not value.strip()):
        raise ValueError(f"{key} must be non-empty text")
    if kind == "date":
        try:
            dt.date.fromisoformat(str(value))
        except ValueError:
            raise ValueError(f"{key} must be a date as YYYY-MM-DD") from None
    if kind == "flow":
        if not isinstance(value, list):
            raise ValueError("jira.flow must be a list")
        for i, step in enumerate(value, 1):
            if not isinstance(step, dict) or set(step) != {"from", "to", "transition_id"}:
                raise ValueError(f"jira.flow step {i} needs exactly the keys from, to, transition_id")
            for name in ("from", "to"):
                if not isinstance(step[name], str) or not step[name].strip():
                    raise ValueError(f"jira.flow step {i}: {name} must be a status name")
            tid = step["transition_id"]
            if not isinstance(tid, str) or not tid.isdigit():
                raise ValueError(f"jira.flow step {i}: transition_id must be the digits of the Jira transition")


def check_all(data):
    """Check every setting, then the cross-setting rules. Returns a list of problems."""
    problems = []
    for key, _default in leaves(DEFAULTS):
        try:
            check_value(key, get_setting(data, key))
        except (KeyError, TypeError):
            problems.append(f"{key} is missing")
        except ValueError as exc:
            problems.append(str(exc))
    if not problems:
        standard = dt.date.fromisoformat(data["jira"]["due_date"]["standard"])
        high = dt.date.fromisoformat(data["jira"]["due_date"]["high"])
        ceiling = dt.date.fromisoformat(data["jira"]["due_date"]["ceiling"])
        if standard > ceiling:
            problems.append("jira.due_date.standard is later than jira.due_date.ceiling")
        if high > ceiling:
            problems.append("jira.due_date.high is later than jira.due_date.ceiling")
    return problems


def merge(target, source):
    for name, value in source.items():
        if isinstance(value, dict) and isinstance(target.get(name), dict):
            merge(target[name], value)
        else:
            target[name] = value


def load(path):
    """Read the file and fill any missing setting from DEFAULTS."""
    data = copy.deepcopy(DEFAULTS)
    if path.exists():
        merge(data, json.loads(path.read_text(encoding="utf-8")))
    return data


def save(path, data):
    problems = check_all(data)
    if problems:
        raise ValueError("; ".join(problems))
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    tmp.replace(path)


def render(value):
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, (list, dict)):
        return json.dumps(value, ensure_ascii=False)
    return str(value)


def require_key(key):
    if key not in RULES:
        known = ", ".join(sorted(RULES))
        raise ValueError(f"unknown setting {key!r}. Settings are: {known}")


def main(argv=None, path=CONFIG_PATH):
    parser = argparse.ArgumentParser(description="Read and change the release-notes settings.")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("init", help="write the file with defaults if it is missing")
    sub.add_parser("show", help="list every setting, marking the changed ones")
    sub.add_parser("check", help="validate the whole file")
    p_get = sub.add_parser("get", help="print one setting")
    p_get.add_argument("key")
    p_set = sub.add_parser("set", help="change one setting")
    p_set.add_argument("key")
    p_set.add_argument("value")
    p_reset = sub.add_parser("reset", help="put one setting back to its default")
    p_reset.add_argument("key")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "init":
            if path.exists():
                print(f"{path} already exists. Nothing changed.")
            else:
                save(path, copy.deepcopy(DEFAULTS))
                print(f"Wrote {path} with the default settings.")
            return 0

        if args.cmd == "check":
            problems = check_all(load(path))
            if problems:
                for p in problems:
                    print(f"  problem: {p}")
                return 1
            print("All settings are valid.")
            return 0

        data = load(path)

        if args.cmd == "show":
            for key, _ in leaves(DEFAULTS):
                value = get_setting(data, key)
                mark = "" if value == get_setting(DEFAULTS, key) else "  (changed)"
                print(f"{key} = {render(value)}{mark}")
            return 0

        if args.cmd == "get":
            require_key(args.key)
            print(render(get_setting(data, args.key)))
            return 0

        if args.cmd == "set":
            require_key(args.key)
            value = parse_value(args.key, args.value)
            set_setting(data, args.key, value)
            save(path, data)
            print(f"{args.key} = {render(value)}  (saved to {path.name})")
            return 0

        if args.cmd == "reset":
            require_key(args.key)
            set_setting(data, args.key, get_setting(DEFAULTS, args.key))
            save(path, data)
            print(f"{args.key} = {render(get_setting(data, args.key))}  (reset to default)")
            return 0
    except (ValueError, json.JSONDecodeError) as exc:
        print(f"Not saved: {exc}", file=sys.stderr)
        return 2
    return 2


if __name__ == "__main__":
    sys.exit(main())
