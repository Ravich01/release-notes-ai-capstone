#!/usr/bin/env python3
"""Delete SME feedback PDFs in smefeed/ that are already processed or older than N days.

Checked folders:
  - smefeed/ (top level only). A PDF is deleted when either its file name is listed as
    processed in a processed-*.json file (rag/, samples/ or smefeed/), or its modification
    time is more than --days days ago.
  - samples/pdf-inputs/ (top level only). Only the newest N PDFs are kept, where N is
    samples.pdf_inputs_keep in config/release-notes.config.json (default 5, or --keep).
    The older PDFs are deleted. README.md and other non-PDF files are not counted.

Dry run is the default. Nothing is deleted unless --apply is given.
The processed-*.json files are never changed, so the record of what was processed stays.
Outputs (outputs/) are not touched.

Usage:
  python plugins/release-notes/scripts/pdf_cleanup.py            # report only
  python plugins/release-notes/scripts/pdf_cleanup.py --apply    # delete
  python plugins/release-notes/scripts/pdf_cleanup.py --keep 3   # keep only the newest 3 sample PDFs for this run
"""
import argparse
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONFIG_FILE = "config/release-notes.config.json"
SAMPLE_FOLDER = "samples/pdf-inputs"
FOLDERS = ["smefeed"]
RECORDS = [
    "rag/processed-pdfs.json",
    "samples/processed-pdfs.json",
    "smefeed/processed-pdfs.json",
    "smefeed/processed-comments.json",
]


def processed_names(root):
    """File names (not paths) recorded as processed in any record file."""
    names = set()
    for rel in RECORDS:
        path = root / rel
        if not path.exists():
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        for entry in data.get("processed", []):
            value = entry.get("pdf") if isinstance(entry, dict) else entry
            if isinstance(value, str) and value:
                names.add(Path(value.replace("\\", "/")).name)
    return names


def candidates(root, days, now=None):
    """Yield (path, reason) for each PDF that should be deleted."""
    now = time.time() if now is None else now
    cutoff = now - days * 86400
    done = processed_names(root)
    for folder in FOLDERS:
        base = root / folder
        if not base.is_dir():
            continue
        for path in sorted(base.iterdir()):
            if not path.is_file() or path.suffix.lower() != ".pdf":
                continue
            if path.name in done:
                yield path, "processed"
            elif path.stat().st_mtime < cutoff:
                yield path, f"older than {days} days"


def sample_candidates(root, keep):
    """Yield (path, reason) for each PDF in samples/pdf-inputs beyond the newest `keep` files."""
    base = root / SAMPLE_FOLDER
    if not base.is_dir():
        return
    pdfs = [p for p in base.iterdir() if p.is_file() and p.suffix.lower() == ".pdf"]
    pdfs.sort(key=lambda p: p.stat().st_mtime, reverse=True)
    for path in pdfs[keep:]:
        yield path, f"beyond the newest {keep} kept in {SAMPLE_FOLDER}/"


def samples_keep_default(root):
    """The samples.pdf_inputs_keep setting from config/release-notes.config.json, or 5 if it is missing."""
    try:
        data = json.loads((root / CONFIG_FILE).read_text(encoding="utf-8"))
        value = data["samples"]["pdf_inputs_keep"]
        return value if isinstance(value, int) and not isinstance(value, bool) and value >= 0 else 5
    except (OSError, ValueError, KeyError, TypeError):
        return 5


def main(argv=None):
    parser = argparse.ArgumentParser(description="Delete processed or old input PDFs, and keep only the newest samples.")
    parser.add_argument("--days", type=float, default=3, help="delete smefeed PDFs older than this many days (default 3)")
    parser.add_argument("--keep", type=int, default=None,
                        help=f"keep only the newest N PDFs in {SAMPLE_FOLDER}/ (default: samples.pdf_inputs_keep in the config)")
    parser.add_argument("--apply", action="store_true", help="delete the files (default: report only)")
    parser.add_argument("--root", type=Path, default=ROOT, help=argparse.SUPPRESS)
    args = parser.parse_args(argv)

    root = args.root
    keep = args.keep if args.keep is not None else samples_keep_default(root)
    if keep < 0:
        print("--keep must be 0 or more.", file=sys.stderr)
        return 2
    found = list(candidates(root, args.days)) + list(sample_candidates(root, keep))
    if not found:
        print("No PDFs to delete.")
        return 0

    mode = "Deleting" if args.apply else "Would delete (dry run, add --apply to delete)"
    print(f"{mode}:")
    errors = 0
    for path, reason in found:
        rel = path.relative_to(root).as_posix()
        if args.apply:
            try:
                path.unlink()
                print(f"  deleted  {rel}  ({reason})")
            except OSError as exc:
                errors += 1
                print(f"  FAILED   {rel}  ({reason}): {exc}")
        else:
            print(f"  {rel}  ({reason})")
    if args.apply:
        print(f"{len(found) - errors} deleted, {errors} failed.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
