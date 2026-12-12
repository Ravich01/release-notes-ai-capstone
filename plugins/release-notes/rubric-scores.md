# Rubric scores: one pass over each skill and agent

Scored once with `peer-review-rubric.md` (7 criteria, 1 to 3 each, out of 21). Scores come from each file's text: its description, its headings, its length, its output wording, its "do not" rules, whether it takes an argument, and whether it names a step that can run now. Testability is 3 if the file names a runnable script, 2 if it needs Jira or another server, and 1 if it has no runnable step.

| File | Clarity | Role | Rules | Output | Boundaries | Arguments | Testability | Total |
|---|---|---|---|---|---|---|---|---|
| agents/release-notes-updater | 2 | 3 | 3 | 3 | 3 | 3 | 2 | 19 |
| agents/category-review-router | 2 | 3 | 3 | 2 | 3 | 2 | 2 | 17 |
| agents/due-date-checker | 2 | 3 | 3 | 2 | 3 | 2 | 2 | 17 |
| agents/reviewer | 2 | 1 | 1 | 2 | 2 | 1 | 3 | 12 |
| agents/drafter | 2 | 1 | 1 | 2 | 2 | 1 | 3 | 12 |
| agents/fixer | 2 | 1 | 1 | 1 | 2 | 1 | 3 | 11 |
| agents/extractor | 1 | 1 | 1 | 1 | 2 | 1 | 3 | 10 |
| skills/smefeed-pdf-update | 2 | 1 | 3 | 3 | 3 | 3 | 2 | 17 |
| skills/inputbase-intake | 2 | 1 | 3 | 2 | 2 | 2 | 3 | 15 |
| skills/classify-orphan-stories | 2 | 1 | 3 | 2 | 3 | 2 | 2 | 15 |
| skills/release-note-categories | 2 | 1 | 3 | 2 | 3 | 2 | 2 | 15 |
| skills/rag-search-sme-feedback | 3 | 1 | 2 | 2 | 2 | 3 | 3 | 16 |
| skills/ensure-jira-summary | 2 | 1 | 2 | 2 | 3 | 2 | 2 | 14 |
| skills/jira-ticket-heading | 2 | 1 | 2 | 2 | 3 | 2 | 2 | 14 |
| skills/review-register | 2 | 1 | 2 | 2 | 3 | 2 | 2 | 14 |
| skills/release-notes-style | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 14 |
| skills/read-confluence-pages | 2 | 1 | 2 | 2 | 2 | 2 | 2 | 13 |
| skills/resolve-category-reviews | 1 | 1 | 2 | 2 | 3 | 2 | 2 | 13 |
| skills/release-notes-checklist | 2 | 1 | 2 | 2 | 1 | 2 | 2 | 12 |
| skills/terminology-guard | 2 | 1 | 1 | 1 | 1 | 2 | 3 | 11 |
| skills/update-release-outputs | 2 | 1 | 1 | 1 | 1 | 2 | 1 | 9 |

## Feedback for every score of 1 or 2

- **agents/extractor, agents/fixer, agents/drafter, agents/reviewer:** the body is 14 to 16 lines. State the role, the exact steps they run in `src/run-pipeline.py`, and what they must not change.
- **agents/release-notes-updater, agents/due-date-checker, agents/category-review-router:** the Role and Output rules are fine, but none of them state a sample output format. Add one example of the report table.
- **skills/update-release-outputs:** a pointer only. Its Boundaries, Output and Rules are thin by design; keep it short and say so in the header.
- **skills/terminology-guard:** 19 lines. State what to do with a banned term (replace, flag, or leave) and the output format.
- **skills/release-notes-checklist:** name the checks and the score output; state what it must not do.
- **skills/resolve-category-reviews:** the description is 110 words. Cut it to two sentences so Clarity is 2 or 3.
- **skills/read-confluence-pages, skills/release-notes-style, and most other skills:** Role is 1 because no skill states its expertise. Add one line that names the role (for example, "You are a technical editor for release notes") where the skill judges text.
- **All skills:** Testability is 2 where the skill needs Jira. Add a dry-run or a sample input so each can be checked without writing to Jira.

## Summary

Average total: 13.1 out of 21 (275 across 21 files). Highest: release-notes-updater (19). Lowest: update-release-outputs (9), extractor (10).
