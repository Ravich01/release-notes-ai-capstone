---
name: pdf-cleanup
description: Deletes SME feedback PDFs in smefeed/ that are already processed (listed in a processed-*.json file) or more than 3 days old. samples/pdf-inputs/ is excluded. Dry run by default; deletes only with --apply. Use when the user asks to clear, clean up or delete old or processed PDFs.
---
<!--
Skill: pdf-cleanup
Purpose: Deletes SME feedback PDFs in smefeed/ that are already processed or older than 3 days.
Author: Release notes capstone
Version: 1.0.0
Last updated: 2026-12-12
Last reviewed: 2026-12-12
Next review due: 2027-03-12
Tested against: tests/test_pdf_cleanup.py (temporary folders only)
Scope: fixed. Works on smefeed/ in this repo. samples/pdf-inputs/ is excluded. Does not touch outputs/, rag/ markdown or the processed-*.json records.
-->

# PDF cleanup

This skill removes SME feedback PDFs in `smefeed/` that are no longer needed. `samples/pdf-inputs/` is excluded and is never deleted by this skill:

- **Processed:** the file name is listed as processed in `rag/processed-pdfs.json`, `samples/processed-pdfs.json`, `smefeed/processed-pdfs.json` or `smefeed/processed-comments.json`.
- **Old:** the file's modification time is more than 3 days ago, and it is not processed.
- **Over the sample limit:** `samples/pdf-inputs/` keeps only the newest N PDFs, where N is `samples.pdf_inputs_keep` in `config/release-notes.config.json` (default 5). Older PDFs there are listed as "beyond the newest N kept". Change N with the `customize` skill, or for one run with `--keep <n>`. README and other non-PDF files are never counted.

The work is done by `plugins/release-notes/scripts/pdf_cleanup.py`. The skill runs it and reports the result.

## Rules

1. **Dry run first.** Run the script without `--apply`, and show the list. Do not delete until the user confirms the list.
2. **Delete only with `--apply`.** Run `python plugins/release-notes/scripts/pdf_cleanup.py --apply` only after the user has confirmed the list.
3. **Scope.** Only the top level of `smefeed/`, and only `.pdf` files. Nothing in `samples/pdf-inputs/`, `outputs/`, `rag/` or the record files is changed.
4. **Records stay.** The `processed-*.json` entries are kept. A deleted processed PDF is still listed as processed, so it is never read again.
5. **Age uses the modification time.** A file copied in or checked out again gets a new time, so it may look newer than it is.
6. **Recovery.** Files tracked in git (most of `smefeed/`) can be restored with `git checkout -- <file>`. Files that are not tracked cannot be recovered after deletion.

## Steps

1. From the repo root, run `python plugins/release-notes/scripts/pdf_cleanup.py`.
2. Show the list: each file, and whether it is deleted because it is processed or because it is older than 3 days.
3. Ask the user to confirm. Then run it again with `--apply`, and report the count and any failures.
4. Use `--days <n>` only if the user asks for a different age.

## Output

```
Would delete (dry run, add --apply to delete):
  smefeed/12december_smefeed.pdf  (processed)
  smefeed/old_draft.pdf  (older than 3 days)
```

If nothing matches, the script prints `No PDFs to delete.`
