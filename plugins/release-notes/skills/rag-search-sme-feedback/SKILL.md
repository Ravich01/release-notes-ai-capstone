---
name: rag-search-sme-feedback
argument-hint: <text to search>
description: Read-only RAG lookup for SME feedback. Searches the release-note text indexed in samples/rag (the PDF and Confluence items) for the items that match an SME feedback line or a ticket's summary, and returns the best matches with their file and heading. Use when smefeed-pdf-update needs to match a PDF item to a ticket or to a source item, or when the user asks which indexed item matches some text.
---
<!--
Skill: rag-search-sme-feedback
Purpose: Read-only RAG lookup for SME feedback.
Author: Release notes capstone
Version: 1.3.0
Last updated: 2026-12-12
Last reviewed: 2026-12-12 (scored once against peer-review-rubric.md, see rubric-scores.md)
Next review due: 2027-03-12
Tested against: not yet recorded
-->


# RAG search for SME feedback

This skill only reads. It searches the retrieval index that `src/build-rag-index.py` builds over `samples/rag/*.md`. It does not write to `samples/`, `samples/rag/*.md`, the changes files, or Jira.

Run everything from the repo root: the repo root (the folder that holds `src/`, `plugins/` and `samples/`).

## How to search

```
python src/build-rag-index.py --query "<text>"
```

- The index is rebuilt on each run from `samples/rag/*.md` (one chunk per `### ` item). The output is the best matches: score, file, and heading.
- Use the item sentence or the key summary as the query, without the `[KAN-n]` tag.
- Only the top matches are printed. A score under about 0.3 is a weak match: check the text before using it.

## Using the result

- A match in `samples/rag/` is a source item. Use it to confirm which release-note item a ticket came from. The match does not prove that a Jira description is correct.
- A match is never a reason to change a ticket. Changes to Jira still follow `plugins/release-notes/skills/smefeed-pdf-update/SKILL.md`.
- If nothing matches, say so. Do not guess a match.

## Rules

- Never ingest a SME feedback PDF into `samples/rag/`. The ingest script reads every `samples/rag/*.md` file and would add the items as new release-note changes.
- Report the query, the matches, and the scores in the answer.
