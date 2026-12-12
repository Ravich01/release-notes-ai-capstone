#!/usr/bin/env python3
"""Release notes pipeline: extract -> draft -> review -> fix -> review.

Deterministic core. In the full setup, the Drafter and Fixer steps can be
handled by the LLM sub-agents in plugins/release-notes/agents/; this script keeps the
pipeline runnable and testable without an API call.
"""
import argparse
import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TERMS = ROOT / "plugins/release-notes/skills/terminology-guard/terms.csv"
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
    lines = [f"# {data['product']} {data['version']} Release Notes", ""]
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


SPELLING = ROOT / "plugins/release-notes/skills/release-notes-style/spelling.csv"


def load_spelling():
    with SPELLING.open() as f:
        return [(r["misspelled"].strip(), r["correct"].strip()) for r in csv.DictReader(f)]


def grammar_checks(text):
    """Grammar and spelling rules for each bullet item. Returns (results, required changes).

    Grammar: the item starts with a capital letter, ends with a full stop, and has
    text after "Action:". Spelling: no word in spelling.csv appears in the item.
    HTML comments (hidden Jira tags) are ignored.
    """
    misspellings = load_spelling()
    results, fails = [], []
    for line in re.sub(r"<!--.*?-->", "", text).splitlines():
        if not line.startswith("- "):
            continue
        body = line[2:].strip()
        rules = [
            ("starts_capital", body[:1].isupper(), "Capitalise the first letter"),
            ("ends_full_stop", body.endswith("."), "End the item with a full stop"),
            ("action_text", bool(re.search(r"Action: \S", body)), "Add text after 'Action:'"),
        ]
        for name, ok, required in rules:
            results.append((name, ok))
            if not ok:
                fails.append(f"{required}: {body[:90]}")
        bad = [(m.group(0), right) for wrong, right in misspellings
               if (m := re.search(rf"\b{re.escape(wrong)}\b", body, re.I))]
        results.append(("spelling", not bad))
        for found, right in bad:
            fails.append(f"Correct spelling '{found}' to '{right}': {body[:90]}")
    return results, fails


def quality(text, has_breaking):
    """Score with grammar: the base checklist plus the grammar rules, as a percentage."""
    clean = re.sub(r"<!--.*?-->", "", text)
    _, base = check(clean, has_breaking)
    grammar, fails = grammar_checks(clean)
    results = [ok for _, ok in base] + [ok for _, ok in grammar]
    return round(100 * sum(results) / len(results)), fails


def score_section(score, fails, scope):
    lines = ["## Quality Score (with grammar)", f"**Score ({scope}):** {score}/100", "",
             "**Required grammar changes:**"]
    lines += [f"- {f}" for f in fails] or ["None."]
    return "\n".join(lines) + "\n"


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
    out = out / "sample-md" / name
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
