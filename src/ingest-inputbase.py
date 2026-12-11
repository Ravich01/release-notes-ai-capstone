#!/usr/bin/env python3
"""Add the items in samples/inputbase to the sample changes files.

Each item block starts with "Heading:". The block gives the heading text, an
optional "Category Type:", "Audience:", "Module:" and "Status:". The Module is
matched to a sample by its product name. An item already in its sample (same
text, ignoring case and punctuation) is skipped, so the script can run again.

A new change gets these extra keys, which the Jira step reads:
  "inputbase_status": "Review", "To Do", "Draft", or null when the block has no Status line
  "incomplete": true when the heading has no Category Type or does not end with a full stop

An incomplete item is always sent to Review (skills.md section 6). Its type is
inferred from the first word of the heading, so the build has a valid type; the
writer confirms it in Review.

Usage:
    python src/ingest-inputbase.py                # reads samples/inputbase
    python src/ingest-inputbase.py --input some/file
"""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SAMPLES = ROOT / "samples"

CATEGORY_TYPES = {
    "new feature": "feature",
    "feature": "feature",
    "fixed issue": "fix",
    "improvement": "improvement",
    "fix": "fix",
    "known issue": "known_issue",
    "dropped feature": "breaking",
    "breaking": "breaking",
}
FIRST_WORD_TYPES = {
    "added": "feature", "introduced": "feature", "launched": "feature",
    "updated": "improvement", "enhanced": "improvement", "improved": "improvement",
    "fixed": "fix",
}
STATUSES = {"review": "Review", "draft": "Draft", "to do": "To Do", "completed": "Completed"}

# The section headings of the second format, for example "### Customer Support — 5 Entries".
SECTION_CATEGORIES = {
    "what's new": "New feature",
    "enhancements": "Improvement",
    "bug fixes": "Fixed issue",
    "known issues": "Known issue",
}

# The five modules. Each one is one sample; see .claude/skills/inputbase-intake/SKILL.md section 1.
MODULE_SAMPLES = {
    "Admin staff": "sample-1",
    "Retail": "sample-2",
    "Finance": "sample-3",
    "Supply Chain": "sample-5",
    "Customer Support": "sample-4",
}


def norm(text):
    return re.sub(r"[^a-z0-9]+", " ", text.lower()).strip()


def load(path):
    raw = path.read_bytes()
    crlf = b"\r\n" in raw
    return json.loads(raw.decode("utf-8")), crlf


def dump(path, data, crlf):
    text = json.dumps(data, indent=2, ensure_ascii=False)
    if crlf:
        text = text.replace("\n", "\r\n")
    path.write_bytes((text + ("\r\n" if crlf else "\n")).encode("utf-8"))


def field(block, name):
    m = re.search(rf"{name}:\s*(.*)", block)
    return m.group(1).strip() if m else ""


def canonical_module(text):
    """Map a module text to one of the five canonical modules, or None."""
    t = text.lower()
    if "admin" in t:
        return "Admin staff"
    if "retail" in t:
        return "Retail"
    if "finance" in t:
        return "Finance"
    if "supply chain" in t:
        return "Supply Chain"
    if "customer support" in t:
        return "Customer Support"
    return None


def parse_sections(text):
    """The second format: '### <Module> — N Entries', then numbered '**Title** *(Category)* — keywords' lines."""
    items = []
    module = None
    for line in text.splitlines():
        header = re.match(r"^###\s+(.*?)\s*[—-]\s*\d+\s+Entries", line)
        if header:
            module = canonical_module(header.group(1))
            continue
        entry = re.match(r"^\s*\d+\.\s+\*\*(.+?)\*\*\s*\*\((.+?)\)\*\s*[—-]\s*(.*)$", line)
        if entry:
            title, label, rest = entry.group(1).strip(), entry.group(2).strip(), entry.group(3)
            category = SECTION_CATEGORIES.get(label.lower(), "")
            items.append({
                "heading": title,
                "category": category,
                "audience": "",
                "module": module or "",
                "status": None,
                "incomplete": (not category) or (not title.endswith(".")) or "Contains incomplete sentence" in rest,
            })
    return items


def parse(text):
    items = []
    head, sep, tail = text.partition("
### ")
    items.extend(parse_sections(sep + tail) if sep else [])
    for block in re.split(r"(?=^\s*Heading:)", head, flags=re.M):
        if "Heading:" not in block:
            continue
        first = re.search(r"Heading:\s*(.*)", block).group(1).strip()
        if "Category Type:" in first:
            heading, category = [p.strip() for p in first.split("Category Type:", 1)]
        else:
            heading, category = first, ""
        audience = field(block, "Audience")
        module = canonical_module(field(block, "Module")) or ""
        status_text = field(block, "Status")
        status = STATUSES.get(status_text.lower()) if status_text else None
        incomplete = (not category) or (not heading.endswith("."))
        items.append({
            "heading": heading,
            "category": category,
            "audience": audience,
            "module": module,
            "status": status,
            "incomplete": incomplete,
        })
    return items


def change_type(item):
    if item["category"]:
        return CATEGORY_TYPES.get(item["category"].lower(), None)
    first = item["heading"].split()[0].lower() if item["heading"].split() else ""
    return FIRST_WORD_TYPES.get(first, "feature")


def sample_for_module(module):
    sample = MODULE_SAMPLES.get(module)
    if sample is None:
        return None, None
    return sample, SAMPLES / f"{sample}-changes.json"


def main():
    p = argparse.ArgumentParser(description="Add inputbase items to the sample changes files.")
    p.add_argument("--input", default=str(SAMPLES / "inputbase"))
    args = p.parse_args()

    items = parse(Path(args.input).read_text(encoding="utf-8"))
    added = skipped = problems = 0
    touched = {}

    for item in items:
        sample, path = sample_for_module(item["module"])
        if sample is None:
            print(f"SKIP module '{item['module'] or '(missing)'}' is not one of the five modules: {item['heading'][:60]}")
            problems += 1
            continue
        data, crlf = touched.get(sample) or load(path)
        touched[sample] = (data, crlf)
        existing = {norm(c["summary"]) for c in data["changes"]}
        if norm(item["heading"]) in existing:
            skipped += 1
            continue
        same_start = next((c for c in data["changes"]
                           if norm(c["summary"])[:40] == norm(item["heading"])[:40]), None)
        if same_start:
            print(f"CHANGED [{sample}] inputbase text differs from {same_start['id']}, not added. "
                  f"Fix the text by hand. inputbase: {item['heading'][:70]!r}; changes: {same_start['summary'][:70]!r}")
            problems += 1
            continue
        ctype = change_type(item)
        if ctype is None:
            print(f"SKIP unknown category '{item['category']}': {item['heading'][:60]}")
            problems += 1
            continue
        nums = [int(c["id"][1:]) for c in data["changes"] if c["id"][1:].isdigit()]
        new_id = f"C{max(nums, default=0) + 1}"
        status = "Review" if item["incomplete"] else item["status"]
        data["changes"].append({
            "id": new_id,
            "type": ctype,
            "summary": item["heading"],
            "audience": item["audience"] or "None",
            "action_required": "None",
            "module": item["module"],
            "inputbase_status": status,
            "incomplete": item["incomplete"],
        })
        added += 1
        print(f"[{sample}] {new_id} <- {item['heading'][:60]} (status: {status or 'none'}{', incomplete' if item['incomplete'] else ''})")

    for sample, (data, crlf) in touched.items():
        dump(SAMPLES / f"{sample}-changes.json", data, crlf)

    print(f"inputbase: {added} added, {skipped} already present, {problems} skipped")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
