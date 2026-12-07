#!/usr/bin/env python3
"""Release notes pipeline: extract -> draft -> review -> fix -> review.

Deterministic core. In the full setup, the Drafter and Fixer steps can be
handled by the LLM sub-agents in .claude/agents/; this script keeps the
pipeline runnable and testable without an API call.
"""
import argparse
import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TERMS = ROOT / ".claude/skills/terminology-guard/terms.csv"
SECTION_ORDER = [("feature", "What's New"), ("improvement", "Improvements"),
                 ("fix", "Fixed"), ("known_issue", "Known Issues")]
TICKET = re.compile(r"\s*\(?\b[A-Z]{2,6}-\d{2,6}\b\)?")
URL = re.compile(r"\s*\(?see https?://\S*(internal|corp|intranet)\S*\)?|https?://\S*(internal|corp|intranet)\S*", re.I)
PLACEHOLDER = re.compile(r"\b(TODO|TBD|XXX)\b")


def load_terms():
    with TERMS.open() as f:
        return [(r["old_term"].strip(), r["new_term"].strip()) for r in csv.DictReader(f)]


def extract(data):
    """Dedupe by normalized summary and keep the first occurrence."""
    seen, out = set(), []
    for c in data["changes"]:
        key = re.sub(r"\W+", " ", TICKET.sub("", c["summary"]).lower()).strip()
        if key not in seen:
            seen.add(key)
            out.append(c)
    return out


def draft(data, changes):
    """Rule-based drafter. Writes raw input wording on purpose so the review step has work to do."""
    lines = [f"# {data['product']} {data['version']} Release Notes ({data['date']})", ""]
    breaking = [c for c in changes if c["type"] == "breaking"]
    if breaking:
        lines += ["## Breaking Changes"]
        for c in breaking:
            lines.append(f"- {c['summary']} ({c['audience']}). Action: {c['action_required']}.")
        lines.append("")
    for kind, heading in SECTION_ORDER:
        items = [c for c in changes if c["type"] == kind]
        if not items:
            continue
        lines.append(f"## {heading}")
        for c in items:
            action = c["action_required"]
            action = action if action.endswith(".") else action + "."
            lines.append(f"- {c['summary']} ({c['audience']}). Action: {action}")
        lines.append("")
    return "\n".join(lines)


def check(text, has_breaking):
    terms = load_terms()
    first = text.splitlines()[0] if text else ""
    checks = [
        ("version_present", bool(re.search(r"\b\d+\.\d+\b", first))),
        ("date_present", bool(re.search(r"\d{4}-\d{2}-\d{2}", first))),
        ("breaking_change_flagged", not has_breaking or "## Breaking Changes" in text),
        ("no_banned_terms", not any(re.search(rf"\b{re.escape(o)}\b", text, re.I) for o, _ in terms)),
        ("no_ticket_ids", not re.search(r"\b[A-Z]{2,6}-\d{2,6}\b", text)),
        ("no_internal_urls", not re.search(r"https?://\S*(internal|corp|intranet)", text, re.I)),
        ("no_placeholders", not PLACEHOLDER.search(text)),
        ("has_sections", "\n## " in "\n" + text),
    ]
    passed = sum(ok for _, ok in checks)
    score = round(100 * passed / len(checks))
    return score, checks


def fix(text):
    """Fixer: replace banned terms, strip ticket IDs and internal URLs. Adds no facts."""
    for old, new in load_terms():
        text = re.sub(rf"\b{re.escape(old)}\b", new, text, flags=re.I)
    text = URL.sub("", text)
    text = TICKET.sub("", text)
    text = PLACEHOLDER.sub("", text)
    text = re.sub(r"[ \t]+\n", "\n", text)
    text = re.sub(r"\(\s*\)", "", text)
    text = re.sub(r"  +", " ", text)
    return text


def review_report(name, before, after, before_checks, after_checks):
    lines = [f"# Review: {name}", "", f"**Quality Score (draft):** {before}/100",
             f"**Quality Score (after fix):** {after}/100", "", "## Checklist (after fix)"]
    for label, ok in after_checks:
        lines.append(f"- [{'x' if ok else ' '}] {label}")
    lines += ["", "## Draft checklist (before fix)"]
    for label, ok in before_checks:
        lines.append(f"- [{'x' if ok else ' '}] {label}")
    if after == 100:
        lines += ["", "**Status:** Approved by automated review (checklist 100/100)."]
    else:
        lines += ["", "**Status:** Not approved: checklist below 100/100."]
    return "\n".join(lines) + "\n"


def run_one(input_path, out):
    data = json.loads(Path(input_path).read_text())
    name = Path(input_path).stem.replace("-changes", "")
    out.mkdir(parents=True, exist_ok=True)

    changes = extract(data)
    has_breaking = any(c["type"] == "breaking" for c in changes)

    raw = draft(data, changes)
    before, before_checks = check(raw, has_breaking)

    fixed = fix(raw)
    after, after_checks = check(fixed, has_breaking)

    (out / f"{name}-draft.md").write_text(fixed)
    (out / f"{name}-review.md").write_text(review_report(name, before, after, before_checks, after_checks))

    print(f"[{name}] changes in: {len(data['changes'])}, after dedupe: {len(changes)}")
    print(f"[{name}] Quality Score: {before} -> {after}")
    print(f"[{name}] Wrote {out / (name + '-draft.md')} and {out / (name + '-review.md')}")
    status = "approved by automated review" if after == 100 else "not approved (checklist below 100/100)"
    print(f"[{name}] Status: {status}")


def main():
    p = argparse.ArgumentParser(description="Run the release-notes pipeline. With no arguments, runs every samples/*-changes.json.")
    p.add_argument("--input", help="one changes file; default: all samples/*-changes.json")
    p.add_argument("--out", default=str(ROOT / "outputs"))
    args = p.parse_args()

    inputs = [Path(args.input)] if args.input else sorted((ROOT / "samples").glob("*-changes.json"))
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    for path in inputs:
        run_one(path, out)


if __name__ == "__main__":
    main()
