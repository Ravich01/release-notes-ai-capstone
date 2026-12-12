#!/usr/bin/env python3
"""Add the items in samples/inputbase to the sample changes files.

Items can use either `Heading:` metadata blocks or Markdown sections. Markdown
section headings provide the category and module context for their child items.
An item already in its sample (same text, ignoring case and punctuation) is
skipped, so the script can run again.

A new change gets these extra keys, which the Jira step reads:
  "inputbase_status": "Review", "To Do", "Draft", or null when the block has no Status line
  "incomplete": true when its category, full stop, audience, or module is missing

Incomplete items are sent to Review (inputbase-intake rules). When no category
is supplied, the type is inferred from the item's text and must be confirmed by
the writer in Review.

Usage:
    python src/ingest-inputbase.py                # reads samples/inputbase and samples/rag/*.md
    python src/ingest-inputbase.py --input some/file   # reads only that file
"""
import argparse
import difflib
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
STATUSES = {"review": "Review", "draft": "Draft", "to do": "To Do"}

# The section headings of the second format, for example "### Customer Support — 5 Entries".
SECTION_CATEGORIES = {
    "what's new": "New feature",
    "enhancements": "Improvement",
    "bug fixes": "Fixed issue",
    "known issues": "Known issue",
}

# The five modules. Each one is one sample; see plugins/release-notes/skills/inputbase-intake/SKILL.md section 1.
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
    m = re.search(rf"(?m)^\s*{re.escape(name)}:\s*(.*)$", block)
    return m.group(1).strip() if m else ""


def canonical_module(text):
    """Map a module text to one of the five canonical modules, or None.

    A module written with a spelling mistake matches the module it is closest to,
    for example 'customer supprt' -> 'Customer Support'. Only a close match counts,
    and only one module may fit (inputbase-intake section 1).
    """
    words = re.findall(r"[a-z]+", text.lower())
    aliases = {
        "Admin staff": [("admin",), ("admin", "staff")],
        "Retail": [("retail",)],
        "Finance": [("finance",)],
        "Supply Chain": [("supply", "chain"), ("supply", "chain", "support")],
        "Customer Support": [("customer", "support")],
    }

    matches = set()
    for module, variants in aliases.items():
        for variant in variants:
            for start in range(len(words) - len(variant) + 1):
                chunk = words[start:start + len(variant)]
                if tuple(chunk) == variant:
                    matches.add(module)
                    break
                differences = [
                    (actual, expected)
                    for actual, expected in zip(chunk, variant)
                    if actual != expected
                ]
                if len(differences) == 1:
                    actual, expected = differences[0]
                    if (abs(len(actual) - len(expected)) <= 2
                            and difflib.SequenceMatcher(None, actual, expected).ratio() >= 0.8):
                        matches.add(module)
                        break
    return next(iter(matches)) if len(matches) == 1 else None


DANGLING = {"while", "until", "and", "or", "to", "with", "of", "the", "a", "an", "that",
            "when", "if", "by", "for", "from", "in", "on", "as", "which", "across", "after",
            "before", "into", "is", "are", "be"}


def split_module(text):
    """'Title - module' or 'Title -module' -> (title, module). The module is after the last dash."""
    m = re.match(r"^(.*?)\s*-\s*([^-]+)$", text.strip())
    if not m:
        return text.strip(), ""
    return m.group(1).strip(), m.group(2).strip()


def is_cut_off(sentence):
    words = re.findall(r"[A-Za-z']+", sentence.rstrip(".!? "))
    return bool(words) and words[-1].lower() in DANGLING


def category_from_heading(text):
    normalized = text.lower().replace("’", "'").strip().rstrip("?!.,")
    return SECTION_CATEGORIES.get(normalized)


def infer_category(text):
    """Choose a category from the whole item text, following release-note-categories."""
    lowered = text.lower()
    if re.search(r"\b(removed|retired|dropped|deprecated|replaced|must migrate)\b", lowered):
        return "Dropped feature"
    if re.search(r"\b(known issue|workaround|not fixed|may|can occur|occasionally|up to)\b", lowered):
        return "Known issue"
    if re.search(r"\b(fixed|resolved|corrected|no longer crashes)\b", lowered):
        return "Fixed issue"
    if re.search(r"\b(added|new|introduced|launched|now lets|allows?)\b", lowered):
        return "New feature"
    return "Improvement"


def clean_inline_markdown(text):
    text = re.sub(r"\*\*(.+?)\*\*", r"\1", text)
    return re.sub(r"\*(.+?)\*", r"\1", text).strip()


def make_item(sentence, category, audience, action_required, module, status=None):
    sentence = clean_inline_markdown(sentence.strip())
    category_inferred = not bool(category)
    category = category or infer_category(sentence)
    return {
        "heading": sentence,
        "category": category,
        "audience": audience.strip(),
        "action_required": clean_inline_markdown(action_required.strip()) or "None",
        "module": module,
        "status": status,
        "category_inferred": category_inferred,
        "incomplete": (
            category_inferred
            or not sentence.endswith(".")
            or not audience.strip()
            or not module
            or is_cut_off(sentence)
        ),
    }


def parse_markdown(text):
    """Parse category/module sections and their Markdown release-note items."""
    items = []
    section_category, section_module = "", ""
    pending = None
    body = []

    def finish_item():
        nonlocal pending
        if pending is None:
            return
        text = " ".join(
            part.strip() for part in body
            if part.strip() and part.strip() not in {"---", "***", "___"}
        ).strip()
        audience = ""
        action_required = "None"

        audience_action = re.search(
            r"\(\*\*Audience:\*\*\s*(.*?)\s*\|\s*\*\*Action:\*\*\s*(.*?)\)\s*$",
            text,
        )
        if audience_action:
            audience = clean_inline_markdown(audience_action.group(1))
            action_required = clean_inline_markdown(audience_action.group(2)).rstrip(".")
            text = text[:audience_action.start()].strip()
        else:
            action = re.search(r"\s*\(\*\*Action:\*\*\s*(.*?)\)\s*$", text)
            if action:
                action_required = clean_inline_markdown(action.group(1)).rstrip(".")
                text = text[:action.start()].strip()

        workaround = re.search(r"\s*\*\*Workaround:\*\*\s*(.+)$", text)
        if workaround:
            action_required = clean_inline_markdown(workaround.group(1))
            text = text[:workaround.start()].strip()

        bold_summary = re.match(r"^\*\*.+?:\*\*\s*(.*)$", text)
        if bold_summary:
            text = bold_summary.group(1).strip()

        if text:
            items.append(make_item(
                text, pending["category"], audience, action_required,
                pending["module"],
            ))
        pending = None

    heading_re = re.compile(r"^(#{2,6})\s+(.+?)\s*$")
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        heading = heading_re.match(line)
        if heading:
            finish_item()
            body = []
            level = len(heading.group(1))
            name, module_text = split_module(heading.group(2))
            module = canonical_module(module_text) if module_text else None
            category = category_from_heading(name)

            if level == 2:
                if category:
                    section_category = category
                    section_module = module or ""
                else:
                    section_category = ""
                    section_module = module or canonical_module(name) or ""
                continue

            if level == 3 and category:
                section_category = category
                if module:
                    section_module = module
                continue

            pending = {
                "category": section_category,
                "module": module or section_module,
            }
            continue

        if pending is not None:
            body.append(line)
        elif line.startswith("**") and section_category:
            pending = {"category": section_category, "module": section_module}
            body = [line]

    finish_item()
    return items


def parse(text):
    lines = text.splitlines()
    first_section = next(
        (k for k, line in enumerate(lines) if re.match(r"^\s*##\s+", line)),
        None,
    )
    structured = "\n".join(lines[:first_section]) if first_section is not None else text
    markdown = "\n".join(lines[first_section:]) if first_section is not None else ""
    items = parse_markdown(markdown)

    for block in re.split(r"(?=^\s*Heading:)", structured, flags=re.M):
        if "Heading:" not in block:
            continue
        first = re.search(r"(?m)^\s*Heading:\s*(.*)$", block).group(1).strip()
        inline_category = re.search(r"\s+Category Type:\s*(.*)$", first)
        if inline_category:
            heading = first[:inline_category.start()].strip()
            category = inline_category.group(1).strip()
        else:
            heading, category = first, field(block, "Category Type")
        audience = field(block, "Audience")
        module = canonical_module(field(block, "Module")) or ""
        status_text = field(block, "Status")
        status = STATUSES.get(status_text.lower()) if status_text else None
        item = make_item(
            heading, category, audience, field(block, "Action required"),
            module, status,
        )
        if status_text and status is None:
            item["status_error"] = status_text
        items.append(item)
    return items


def change_type(item):
    return CATEGORY_TYPES.get(item["category"].lower())


def sample_for_module(module):
    sample = MODULE_SAMPLES.get(module)
    if sample is None:
        return None, None
    return sample, SAMPLES / f"{sample}-changes.json"


def main():
    p = argparse.ArgumentParser(description="Add inputbase items to the sample changes files.")
    p.add_argument("--input", default=None,
                   help="read only this file. Default: samples/inputbase plus samples/rag/*.md")
    args = p.parse_args()

    input_path = Path(args.input) if args.input else SAMPLES / "inputbase"
    items = parse(input_path.read_text(encoding="utf-8"))
    # Text extracted from PDFs and the Confluence page is read the same way; see samples/rag/README.md.
    if args.input is None:
        for rag_file in sorted(f for f in (SAMPLES / "rag").glob("*.md") if f.name != "README.md"):
            items.extend(parse(rag_file.read_text(encoding="utf-8")))
    added = skipped = problems = 0
    touched = {}
    dirty = set()

    for item in items:
        sample, path = sample_for_module(item["module"])
        if sample is None:
            print(f"SKIP module '{item['module'] or '(missing)'}' is not one of the five modules: {item['heading'][:60]}")
            problems += 1
            continue
        ctype = change_type(item)
        if ctype is None:
            print(f"SKIP unknown category '{item['category']}': {item['heading'][:60]}")
            problems += 1
            continue
        data, crlf = touched.get(sample) or load(path)
        touched[sample] = (data, crlf)
        if item.get("status_error"):
            print(f"WARNING invalid Status '{item['status_error']}' treated as To Do: {item['heading'][:60]}")
        normalized_heading = norm(item["heading"])
        existing_change = next(
            (change for change in data["changes"] if norm(change["summary"]) == normalized_heading),
            None,
        )
        status = "Review" if item["incomplete"] else item["status"]
        if existing_change:
            updated_fields = {
                "type": ctype,
                "audience": item["audience"] or "None",
                "action_required": item["action_required"] or "None",
                "module": item["module"],
                "inputbase_status": status,
                "incomplete": item["incomplete"],
                "inputbase_category_inferred": item["category_inferred"],
            }
            changes_made = any(existing_change.get(key) != value for key, value in updated_fields.items())
            if changes_made:
                existing_change.update(updated_fields)
                dirty.add(sample)
                print(f"UPDATED [{sample}] {existing_change['id']} inputbase metadata")
            else:
                skipped += 1
            continue
        same_start = next((c for c in data["changes"]
                           if norm(c["summary"])[:40] == normalized_heading[:40]), None)
        if same_start:
            print(f"CHANGED [{sample}] inputbase text differs from {same_start['id']}, not added. "
                  f"Fix the text by hand. inputbase: {item['heading'][:70]!r}; changes: {same_start['summary'][:70]!r}")
            problems += 1
            continue
        nums = [int(c["id"][1:]) for c in data["changes"] if c["id"][1:].isdigit()]
        new_id = f"C{max(nums, default=0) + 1}"
        data["changes"].append({
            "id": new_id,
            "type": ctype,
            "summary": item["heading"],
            "audience": item["audience"] or "None",
            "action_required": item["action_required"] or "None",
            "module": item["module"],
            "inputbase_status": status,
            "incomplete": item["incomplete"],
            "inputbase_category_inferred": item["category_inferred"],
        })
        dirty.add(sample)
        added += 1
        print(f"[{sample}] {new_id} <- {item['heading'][:60]} (status: {status or 'none'}{', incomplete' if item['incomplete'] else ''})")

    for sample in dirty:
        data, crlf = touched[sample]
        dump(SAMPLES / f"{sample}-changes.json", data, crlf)

    print(f"inputbase: {added} added, {skipped} already present, {problems} skipped")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
