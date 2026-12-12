#!/usr/bin/env python3
"""
Read the comment annotations (sticky notes, highlights, free text) of an SME
feedback PDF and turn each labelled comment into a proposed change for a
release-notes Jira ticket.

Usage (from the repo root):
    python src/read-pdf-comments.py smefeed/<name>.pdf [--out build-tmp/pdf-comments-<name>.json]

Nothing is sent to Jira. The output file is read by the smefeed-pdf-comments
skill, which applies only the entries marked "ready".

Attachment rule
  A comment belongs to the [KAN-n] item whose block on the same page contains
  it: the lowest [KAN-n] line that is still at or above the comment's top edge.
  A comment that sits above the first [KAN-n] line on its page is "unattached".
  A KAN-n written inside the comment text always wins over position, and a
  disagreement between the two is a "conflict".

Comment format (only labelled lines are applied)
    Summary: <new sentence>
    Audience: <new audience>
    Action: <new action>
  Any label left out keeps the value from samples/*-changes.json. A comment with
  no label is reported as "no_label" and never applied.

Statuses
  ready           labelled, resolved to one key, differs from the changes file
  same_as_record  labelled, but the result equals the changes file (no change)
  no_label        comment has no Summary/Audience/Action line
  unattached      no [KAN-n] above it on its page and no KAN-n in the text
  conflict        text names a different key from its position, or two comments
                  disagree for the same key
  unknown_key     the key is not in any samples/*-changes.json
"""
import argparse
import json
import re
import sys
from pathlib import Path

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parent.parent
SKIP_SUBTYPES = {"/Link", "/Popup", "/Widget"}
KAN_LINE = re.compile(r"^\s*\[(KAN-\d+)\]")
KAN_ANY = re.compile(r"KAN-\d+")
LABEL = re.compile(r"^\s*(Summary|Audience|Action)\s*:\s*(.+?)\s*$", re.IGNORECASE | re.MULTILINE)


def norm(text):
    """Comparison form: case, whitespace and one trailing full stop ignored."""
    return re.sub(r"\s+", " ", (text or "").strip()).rstrip(".").strip().lower()


def page_lines(page):
    """Return [(y, text)] for each visual line of the page, top to bottom."""
    pieces = []

    def visitor(text, cm, tm, font_dict, font_size):
        if not text or not text.strip():
            return
        # Text origin in page space: tm multiplied by cm.
        x = tm[4] * cm[0] + tm[5] * cm[2] + cm[4]
        y = tm[4] * cm[1] + tm[5] * cm[3] + cm[5]
        pieces.append((round(y / 2.0), x, text))

    page.extract_text(visitor_text=visitor)
    rows = {}
    for row, x, text in pieces:
        rows.setdefault(row, []).append((x, text))
    lines = []
    for row in sorted(rows, reverse=True):
        parts = sorted(rows[row])
        y = row * 2.0
        lines.append((y, "".join(t for _, t in parts).strip()))
    return lines


def build_index(pdf):
    """Map each page index to its [(y, key)] KAN block starts."""
    index = {}
    for pno, page in enumerate(pdf.pages):
        starts = []
        for y, text in page_lines(page):
            m = KAN_LINE.match(text)
            if m:
                starts.append((y, m.group(1)))
        index[pno] = starts
    return index


LINE_TOP = 10.0  # approximate height of a text line above its baseline


def owner_by_position(starts, top):
    """The KAN block that contains a comment whose top edge is at `top`."""
    candidates = [(y + LINE_TOP - top, key) for y, key in starts if y + LINE_TOP >= top]
    if not candidates:
        return None
    return min(candidates)[1]


def load_records():
    """Map KAN key -> {summary, audience, action, file} from samples/*-changes.json."""
    records = {}
    for path in sorted((ROOT / "samples").glob("*-changes.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        for change in data.get("changes", []):
            key = change.get("jira")
            if key:
                records[key] = {
                    "summary": change.get("summary", ""),
                    "audience": change.get("audience", ""),
                    "action": change.get("action_required", ""),
                    "file": path.name,
                }
    return records


def parse_labels(text):
    labels = {}
    for label, value in LABEL.findall(text or ""):
        labels[label.lower()] = value.strip()
    return labels


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pdf", help="path to smefeed/<name>.pdf")
    ap.add_argument("--out", help="output JSON (default build-tmp/pdf-comments-<name>.json)")
    args = ap.parse_args()

    pdf_path = Path(args.pdf)
    if not pdf_path.is_file():
        sys.exit(f"not found: {pdf_path}")
    out_path = Path(args.out) if args.out else ROOT / "build-tmp" / f"pdf-comments-{pdf_path.stem}.json"

    pdf = PdfReader(str(pdf_path))
    starts_by_page = build_index(pdf)
    records = load_records()

    raw = []
    for pno, page in enumerate(pdf.pages):
        for annot_ref in page.get("/Annots") or []:
            annot = annot_ref.get_object()
            subtype = str(annot.get("/Subtype", ""))
            if subtype in SKIP_SUBTYPES:
                continue
            contents = str(annot.get("/Contents") or "").strip()
            rect = [float(v) for v in annot.get("/Rect", [0, 0, 0, 0])]
            top = max(rect[1], rect[3])
            text_key = sorted(set(KAN_ANY.findall(contents)))
            pos_key = owner_by_position(starts_by_page.get(pno, []), top)
            raw.append({
                "page": pno + 1,
                "subtype": subtype.lstrip("/"),
                "author": str(annot.get("/T") or ""),
                "comment": contents,
                "text_keys": text_key,
                "position_key": pos_key,
                "top": round(top, 1),
            })

    # Decide the key for each comment.
    items = []
    for r in raw:
        item = {k: r[k] for k in ("page", "subtype", "author", "comment", "top")}
        item["position_key"] = r["position_key"]
        labels = parse_labels(r["comment"])
        if len(r["text_keys"]) > 1:
            item.update(key=None, key_source=None, status="conflict",
                        reason=f"comment names more than one key: {', '.join(r['text_keys'])}")
        elif r["text_keys"] and r["position_key"] and r["text_keys"][0] != r["position_key"]:
            item.update(key=r["text_keys"][0], key_source="comment", status="conflict",
                        reason=f"comment names {r['text_keys'][0]} but sits in the {r['position_key']} item")
        elif r["text_keys"]:
            item.update(key=r["text_keys"][0], key_source="comment")
        elif r["position_key"]:
            item.update(key=r["position_key"], key_source="position")
        else:
            item.update(key=None, key_source=None, status="unattached",
                        reason="no [KAN-n] above this comment on its page; add KAN-n to the comment text")
        items.append((item, labels))

    # Resolve the status of each comment that has no status yet.
    for item, labels in items:
        if "status" in item:
            continue
        key = item["key"]
        if not labels:
            item.update(status="no_label", reason="no Summary, Audience or Action line; not applied")
            continue
        if key not in records:
            item.update(status="unknown_key", reason=f"{key} is not in any samples/*-changes.json")
            continue
        rec = records[key]
        new = {
            "summary": labels.get("summary", rec["summary"]),
            "audience": labels.get("audience", rec["audience"]),
            "action": labels.get("action", rec["action"]),
        }
        old = {"summary": rec["summary"], "audience": rec["audience"], "action": rec["action"]}
        item["old"] = old
        item["new"] = new
        if all(norm(new[f]) == norm(old[f]) for f in old):
            item.update(status="same_as_record", reason="result equals samples/" + rec["file"])
        else:
            changed = [f for f in old if norm(new[f]) != norm(old[f])]
            item.update(status="ready", reason="changed: " + ", ".join(changed))

    # Two labelled comments for the same key must agree.
    by_key = {}
    for item, _ in items:
        if item.get("status") in ("ready", "same_as_record") and item.get("key"):
            by_key.setdefault(item["key"], []).append(item)
    for key, group in by_key.items():
        if len(group) > 1 and len({json.dumps(g["new"], sort_keys=True) for g in group}) > 1:
            for g in group:
                g.update(status="conflict", reason=f"{len(group)} comments give different values for {key}")

    results = [item for item, _ in items]
    ready = sorted({r["key"] for r in results if r["status"] == "ready"}, key=lambda k: int(k.split("-")[1]))
    counts = {}
    for r in results:
        counts[r["status"]] = counts.get(r["status"], 0) + 1

    out = {
        "pdf": pdf_path.name,
        "pages": len(pdf.pages),
        "comments_read": len(results),
        "counts": counts,
        "ready_keys": ready,
        "comments": results,
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")

    print(f"{pdf_path.name}: {len(results)} comment(s) on {len(pdf.pages)} page(s)")
    for status, n in sorted(counts.items()):
        print(f"  {status}: {n}")
    print(f"ready to apply: {', '.join(ready) if ready else 'none'}")
    print(f"wrote {out_path}")


if __name__ == "__main__":
    main()
