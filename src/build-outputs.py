#!/usr/bin/env python3
"""Rebuild every output markdown file from samples/ and samples/jira-map.json.

No Jira calls happen here. The Jira sync step (release-notes-updater agent)
writes build-tmp/jira-state.json. If that file exists, this script applies it
to samples/jira-map.json and the changes files, then deletes it. If it does
not exist, the statuses already stored in jira-map.json are used.

Outputs:
  outputs/sample-md/sample-N/sample-N-{complete,draft,review,smefeedback}.md
  outputs/consoli_md/consolid{complete,review,draft,smefeedback}.md
"""
import argparse
import importlib.util
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SAMPLES = ROOT / "samples"
OUT = ROOT / "outputs"
SAMPLE_MD = OUT / "sample-md"
CONSOLI_MD = OUT / "consoli_md"
MAP = SAMPLES / "jira-map.json"
STATE = ROOT / "build-tmp" / "jira-state.json"

# Reuse the deterministic drafter, fixer, checklist and review report.
_spec = importlib.util.spec_from_file_location("run_pipeline", ROOT / "src" / "run-pipeline.py")
rp = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(rp)

CONSOLIDATED = {
    "consolidcomplete": "complete",
    "consolidreview": "review",
    "consoliddraft": "draft",
    "consolismefeedback": "smefeedback",
}


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def dump_json(path, data):
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def norm(text):
    return re.sub(r"[^a-z0-9]+", " ", text.lower()).strip()


def shown(text):
    """The summary as it appears in the outputs: always ends with a full stop.
    The changes file and Jira keep the text as written."""
    text = text.rstrip()
    return text if text.endswith((".", "!", "?")) else text + "."


def changes_path(sample):
    return SAMPLES / f"{sample}-changes.json"


def set_change_jira(sample, change_id, key):
    """Write the jira field into the changes file, leaving everything else as it was."""
    path = changes_path(sample)
    data = load_json(path)
    for change in data["changes"]:
        if change["id"] == change_id:
            change["jira"] = key
            dump_json(path, data)
            return


CHANGE_FIELDS = ["type", "summary", "audience", "action_required"]
CHANGE_TYPES = {"feature", "improvement", "fix", "known_issue", "breaking"}


def parse_change_json(description):
    """Read the change fields a person pasted into a Jira description.

    Accepts a JSON object (with or without a code fence), or bare
    "key": value lines with no braces. Returns (fields, problem).
    """
    text = description or ""
    decoder = json.JSONDecoder()
    for match in re.finditer(r"\{", text):
        try:
            obj, _ = decoder.raw_decode(text[match.start():])
        except ValueError:
            continue
        if isinstance(obj, dict) and "summary" in obj:
            return obj, None

    # Bare "key": value pairs, separated by commas and/or newlines, with no braces.
    try:
        obj = json.loads("{" + text.strip().strip(",") + "}")
        if isinstance(obj, dict) and "summary" in obj:
            return obj, None
    except ValueError:
        pass

    fields = {}
    for line in text.splitlines():
        m = re.match(r'^\s*"(\w+)"\s*:\s*(.+?),?\s*$', line)
        if not m:
            continue
        try:
            fields[m.group(1)] = json.loads(m.group(2))
        except ValueError:
            fields[m.group(1)] = m.group(2).strip().strip('"')
    if "summary" in fields:
        return fields, None
    return None, "description has no change JSON (needs at least type, summary, audience, action_required)"


def validate_change(fields):
    missing = [f for f in CHANGE_FIELDS if not str(fields.get(f, "")).strip()]
    if missing:
        return f"JSON is missing: {', '.join(missing)}"
    if fields["type"] not in CHANGE_TYPES:
        return f"type '{fields['type']}' is not one of {', '.join(sorted(CHANGE_TYPES))}"
    return None


def next_change_id(sample):
    ids = [int(c["id"][1:]) for c in load_json(changes_path(sample))["changes"]
           if re.fullmatch(r"C\d+", c["id"])]
    return f"C{max(ids, default=0) + 1}"


def add_change(sample, change):
    path = changes_path(sample)
    data = load_json(path)
    data["changes"].append(change)
    dump_json(path, data)


def apply_state(m, state):
    """Merge the Jira sync result into the map and the changes files."""
    samples = m["samples"]

    # 1. Tickets the agent created this run.
    for sample, found in state.get("created", {}).items():
        for change_id, key in found.items():
            samples[sample]["stories"][change_id] = key
            set_change_jira(sample, change_id, key)

    # Start from the stored statuses, so a partial state file (--new-only,
    # --existing-only) updates only the keys it lists and keeps the rest.
    statuses = dict(m.get("statuses", {}))
    statuses.update(state.get("statuses", {}))
    epic_children = state.get("epic_children", {})

    # 2. Tickets that someone created by hand under an epic.
    #    A child whose summary matches an unmapped change is mapped to it.
    #    Any other child is listed under "unmapped" for review.
    for sample, info in samples.items():
        if sample not in epic_children:
            continue  # the agent did not list this epic; keep what we had
        stories = info["stories"]
        unmapped = []
        entry = epic_children[sample]
        # The agent writes either a plain list of children or {"epic": ..., "children": [...]}.
        children = entry.get("children", []) if isinstance(entry, dict) else entry
        for child in children:
            key, summary, status = child["key"], child["summary"], child["status"]
            if key in stories.values():
                continue
            change_id = None
            for change in load_json(changes_path(sample))["changes"]:
                if change["id"] not in stories and norm(change["summary"]) == norm(summary):
                    change_id = change["id"]
                    break
            if change_id:
                stories[change_id] = key
                set_change_jira(sample, change_id, key)
                statuses.setdefault(key, status)
            else:
                # A new ticket with change JSON in its description becomes a new change.
                fields, problem = parse_change_json(child.get("description", ""))
                if fields is not None:
                    problem = validate_change(fields)
                if problem is None:
                    duplicate = next((c["id"] for c in load_json(changes_path(sample))["changes"]
                                      if norm(c["summary"]) == norm(fields["summary"])), None)
                    if duplicate:
                        problem = f"summary matches existing change {duplicate}"
                if problem is None:
                    new_id = next_change_id(sample)
                    add_change(sample, {
                        "id": new_id,
                        "type": fields["type"],
                        "summary": fields["summary"],
                        "audience": fields["audience"],
                        "action_required": fields["action_required"],
                        "jira": key,
                    })
                    stories[new_id] = key
                    statuses.setdefault(key, status)
                    print(f"[{sample}] added {new_id} from {key}")
                else:
                    unmapped.append({"key": key, "summary": summary, "status": status, "problem": problem})
        info["unmapped"] = unmapped

    # 3. Release-notes type read from the Jira description and comments.
    #    Only "high" confidence changes the type. Others are printed for review.
    key_to_change = {key: (sample, change_id)
                     for sample, info in samples.items()
                     for change_id, key in info["stories"].items()}
    for key, found in state.get("types", {}).items():
        if key not in key_to_change:
            continue
        sample, change_id = key_to_change[key]
        new_type = found.get("type")
        confidence = found.get("confidence")
        if confidence != "high":
            print(f"[{sample}] {change_id} ({key}) type '{new_type}' at {confidence} confidence: not applied")
            continue
        if new_type not in CHANGE_TYPES:
            print(f"[{sample}] {change_id} ({key}) type '{new_type}' is not a valid type: not applied")
            continue
        path = changes_path(sample)
        data = load_json(path)
        for change in data["changes"]:
            if change["id"] == change_id and change["type"] != new_type:
                print(f"[{sample}] {change_id} ({key}) type {change['type']} -> {new_type}")
                change["type"] = new_type
                dump_json(path, data)

    m["statuses"] = statuses
    m["missing"] = state.get("missing", m.get("missing", []))
    m["lastChecked"] = state.get("checked", m.get("lastChecked"))


# Statuses that the manual log reports, in the order it lists them.
LOG_CATEGORIES = [("Completed", "completed"), ("SMEFeedback", "smefeedback"),
                  ("Review", "review"), ("To Do", "draft")]


def log_new_entries(path, old_statuses, new_statuses, m):
    """Append the tickets whose status is new since the last build, with counts.

    Only tickets mapped to a change are listed. A ticket is new in a category when
    its status changed to that category's status, or when it was not seen before.
    """
    rows = []
    for sample, info in m["samples"].items():
        summaries = {c["id"]: c["summary"] for c in load_json(changes_path(sample))["changes"]}
        for change_id, key in info["stories"].items():
            rows.append((sample, change_id, key, summaries.get(change_id, "")))

    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    lines = [f"=== {now} update-outputs (manual) ==="]
    for status, label in LOG_CATEGORIES:
        new_rows = [r for r in rows
                    if new_statuses.get(r[2]) == status and old_statuses.get(r[2]) != status]
        lines.append(f"{label}: {len(new_rows)} new")
        lines += [f"  {sample} {change_id} {key} - {summary}" for sample, change_id, key, summary in new_rows]
    lines.append("")

    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def pipeline(name, data, changes):
    """Draft and review for one set of changes, the same way run-pipeline.py does it."""
    deduped = rp.extract({"changes": changes})
    has_breaking = any(c["type"] == "breaking" for c in deduped)
    raw = rp.draft(dict(data, changes=deduped), deduped)
    before, before_checks = rp.check(raw, has_breaking)
    fixed = rp.fix(raw)
    after, after_checks = rp.check(fixed, has_breaking)
    review = rp.review_report(name, before, after, before_checks, after_checks)
    return fixed, review, after


def tag_lines(text, pairs):
    """Add a hidden Jira tag to each item line that starts with a change's summary.

    pairs is a list of (change, key). The render step turns each tag into a link.
    The tag is an HTML comment, so it does not show in rendered markdown.
    """
    prefixes = [(rp.fix(f"- {shown(c['summary'])} ({c['audience']})."), key) for c, key in pairs]
    out = []
    for line in text.split("\n"):
        for prefix, key in prefixes:
            if line.startswith(prefix):
                line = f"{line} <!--jira:{key}-->"
                break
        out.append(line)
    return "\n".join(out)


def bullets(items):
    return "\n".join(items) if items else "None."


DISPLAY_VERSION = "26.12"


def display_product(name):
    """Module instead of App, and Staff capitalised. The source files keep their names."""
    # "Northwind ERP App - Customer Support" -> "Northwind Customer Support Module"
    name = re.sub(r"^Northwind ERP App - (.+)$", r"Northwind \1 Module", name)
    name = name.replace("Supply Chain Support Module", "Supply Chain Module")
    name = re.sub(r"\bApp\b", "Module", name)
    return re.sub(r"\bstaff\b", "Staff", name)


def build_sample(sample, info, statuses):
    sdir = SAMPLE_MD / sample
    sdir.mkdir(parents=True, exist_ok=True)
    data = load_json(changes_path(sample))
    data = dict(data, product=display_product(data["product"]), version=DISPLAY_VERSION)
    stories = info["stories"]
    status_of = {c["id"]: statuses.get(stories[c["id"]]) for c in data["changes"] if c["id"] in stories}
    mapped = [c for c in data["changes"] if c["id"] in stories]
    mapped_pairs = [(c, stories[c["id"]]) for c in mapped]
    completed = [c for c in mapped if status_of[c["id"]] == "Completed"]
    to_do = [c for c in mapped if status_of[c["id"]] == "To Do"]
    in_progress = [c for c in mapped if status_of[c["id"]] == "SMEFeedback"]
    in_review = [c for c in mapped if status_of[c["id"]] == "Review"]

    def action(c):
        return c["action_required"].rstrip(".") + "."

    # Complete: completed changes only.
    complete_text, _, _ = pipeline(sample, data, completed)
    # Every completed item gets its Jira key. The live copy keeps links only under Fixed and Known Issues.
    complete_text = tag_lines(complete_text, mapped_pairs)
    (sdir / f"{sample}-complete.md").write_text(complete_text, encoding="utf-8")

    # Draft: every change that is not Completed, then the To Do section. Completed items are left off.
    completed_ids = {c["id"] for c in completed}
    draft_changes = [c for c in data["changes"] if c["id"] not in completed_ids]
    draft_text, review_text, _ = pipeline(sample, data, draft_changes)
    draft_text = tag_lines(draft_text, mapped_pairs)
    # Grouped by change type, the same way as the SMEFeedback section.
    draft_lines = []
    for kind, heading in [("breaking", "Breaking Changes")] + rp.SECTION_ORDER:
        items = [f"- {shown(c['summary'])} ({c['id']}, {stories[c['id']]}, To Do). Action: {action(c)}"
                 for c in to_do if c["type"] == kind]
        if items:
            draft_lines += [f"## {heading}", *items, ""]
    draft_body = "\n".join(draft_lines).rstrip() if draft_lines else "None."
    draft_text = draft_text.rstrip() + f"\n\n## Changes in Draft (Jira status: To Do)\n{draft_body}\n"
    (sdir / f"{sample}-draft.md").write_text(draft_text, encoding="utf-8")

    # SMEFeedback.
    # Grouped by change type, with the same headings as the other files.
    progress_lines = []
    for kind, heading in [("breaking", "Breaking Changes")] + rp.SECTION_ORDER:
        items = [f"- {shown(c['summary'])} ({c['id']}, {stories[c['id']]}). Action: {action(c)}"
                 for c in in_progress if c["type"] == kind]
        if items:
            progress_lines += [f"## {heading}", *items, ""]
    progress_body = "\n".join(progress_lines).rstrip() if progress_lines else "None."
    # No Quality Score or grammar checklist in the outputs.
    (sdir / f"{sample}-smefeedback.md").write_text(f"# {sample} SMEFeedback\n\n{progress_body}\n", encoding="utf-8")

    # Review: the Review section only, without a Quality Score.
    review_items = [f"- {shown(c['summary'])} ({c['id']}, {stories[c['id']]}). Action: {action(c)}" for c in in_review]
    review_text = f"# {sample} In Review\n\n## Changes in Review (Jira status: Review)\n{bullets(review_items)}\n"
    (sdir / f"{sample}-review.md").write_text(review_text, encoding="utf-8")

    return {
        "completed": len(completed),
        "total": len(mapped),
        "unmapped_changes": len(data["changes"]) - len(mapped),
        "unmapped_tickets": len(info.get("unmapped", [])),
    }


def combine(kind, sample_names, release_suffix=""):
    parts = []
    for s in sample_names:
        text = (SAMPLE_MD / s / f"{s}-{kind}.md").read_text(encoding="utf-8").rstrip()
        if release_suffix:
            text = re.sub(r"^(# .* Release Notes)$", rf"\1 ({release_suffix})", text, count=1, flags=re.M)
        parts.append(text)
    return "\n\n".join(parts) + "\n"


def main():
    parser = argparse.ArgumentParser(description="Rebuild outputs from jira-state.json and jira-map.json.")
    parser.add_argument("--log", help="Append the new ticket statuses for this run to this log file.")
    args = parser.parse_args()

    m = load_json(MAP)
    old_statuses = dict(m.get("statuses", {}))
    if STATE.exists():
        apply_state(m, load_json(STATE))
        STATE.unlink()
    else:
        print("No build-tmp/jira-state.json found; using statuses already in jira-map.json.")
    dump_json(MAP, m)
    if args.log:
        log_new_entries(Path(args.log), old_statuses, m.get("statuses", {}), m)

    CONSOLI_MD.mkdir(parents=True, exist_ok=True)
    names = list(m["samples"].keys())
    summary = {}
    for sample, info in m["samples"].items():
        summary[sample] = build_sample(sample, info, m.get("statuses", {}))

    for target, kind in CONSOLIDATED.items():
        suffix = "In Draft" if target == "consoliddraft" else ""
        (CONSOLI_MD / f"{target}.md").write_text(combine(kind, names, suffix), encoding="utf-8")

    for sample in names:
        s = summary[sample]
        print(f"[{sample}] completed {s['completed']}/{s['total']}; "
              f"changes with no ticket: {s['unmapped_changes']}; unmapped tickets: {s['unmapped_tickets']}")
    if m.get("missing"):
        print(f"WARNING: keys in jira-map.json not returned by Jira: {', '.join(m['missing'])}")
    print("Wrote outputs/sample-md/sample-N/*.md and outputs/consoli_md/consolid*.md")


if __name__ == "__main__":
    main()
