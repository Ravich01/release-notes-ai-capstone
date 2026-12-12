---
name: smefeed-pdf-update
argument-hint: <pdf-file-name>
description: Applies an SME feedback PDF (smefeed/<name>.pdf) to Jira. Each [KAN-n] item in the PDF gives the Summary, Audience and Action of a release-notes Story. Updates a ticket's description only where it differs, moves only those changed tickets to SMEFeedback (regardless of status), and records the run in smefeed/processed-pdfs.json. Use when a new SME feedback PDF is given, or from `bash src/update-outputs.sh --smefeed <name>`.
---
<!--
Skill: smefeed-pdf-update
Purpose: Applies an SME feedback PDF (smefeed/<name>.pdf) to Jira.
Author: Release notes capstone
Version: 1.3.0
Last updated: 2026-12-12
Last reviewed: 2026-12-12 (scored once against peer-review-rubric.md, see rubric-scores.md)
Next review due: 2027-03-12
Tested against: not yet recorded
-->


# SME feedback PDF update

Applies one SME feedback PDF to Jira. The PDF is the source for the wording. Run it from the repo root: the repo root (the folder that holds `src/`, `plugins/` and `samples/`).

## Inputs

- The PDF: `smefeed/<name>.pdf`. Read it page by page with the Read tool.
- The record: `smefeed/processed-pdfs.json`.

## 1. Skip a PDF already applied

If `smefeed/processed-pdfs.json` has an entry whose `pdf` is this file name, stop and report "already processed". Do not check it again.

## 2. Read the items

Each item in the PDF begins with a tag `[KAN-n]`. Take from it:

- the sentence (the Summary), without the tag and without the "(Audience). Action:" part,
- the audience, from the first parenthesis, for example `(All users)` gives `All users`,
- the action, after `Action:`, with the final full stop removed. `None.` stays `None`.

A PDF item with no `[KAN-n]` tag is reported and not used. Do not create a Jira ticket.

### 2a. Match each item to its source (confirmation only)

For each item, run the `rag-search-sme-feedback` skill with the item sentence as the query (`python src/build-rag-index.py --query "<sentence>"`). Record the top match (file, heading and score) next to the item.

- A match that agrees with the item's `[KAN-n]` tag confirms the tag. Note it in the results.
- A match with a score under about 0.3, or one that points to a different item, is reported as "no reliable match". The `[KAN-n]` tag still decides which ticket is updated.
- For an item with no tag, a strong match (score 0.5 or more) is reported with the key of its change, if `samples/*-changes.json` gives one. The writer confirms it. The item is not applied.
- The search never changes a ticket's wording or status on its own.
- A high score is not proof. A test with "Faster sign in on slow networks" returned an unrelated retail item at 0.626. Always show the matched heading so the writer can check it.

## 3. Compare with Jira, ticket by ticket

For each `KAN-n`:

1. Read the ticket with `getJiraIssue` (description and status).
2. Build the new description. Keep the existing `Source:` and `Type:` lines exactly as they are. Replace the Summary, the Audience and the Action required with the PDF values.
3. Compare the new Summary, Audience and Action with the existing ones. Ignore case differences in the audience, the trailing full stop, and whitespace. Compare the text, not the layout.
   - **Same:** the ticket is unchanged. Do not edit it. Do not change its status.
   - **Different:** go to step 4.

## 4. Update the description, then move the ticket

1. Write the new description with `editJiraIssue` (field `description`). Keep the rest of the ticket unchanged.
2. Only if the edit succeeded, move the ticket to SMEFeedback with `transitionJiraIssue`, transition id `21`. It works from Completed and from Review.
3. If the edit fails, do not transition the ticket. Record the error.
4. If the transition fails, record the error and leave the ticket where it is. Do not retry more than once.

**Rule:** a ticket is moved to SMEFeedback only when its description changed. An unchanged ticket is never moved, whatever its status.

## 5. Write the results

- `build-tmp/jira-state.json`: `{"statuses": {"KAN-n": "SMEFeedback"}}`, listing only the tickets that were moved, plus any whose status is now different. The build reads this file and then deletes it.
- Append an entry to `smefeed/processed-pdfs.json` with:
  - `pdf`: the file name,
  - `processed_on`: today's date,
  - `description_changed_and_moved`: keys updated and moved,
  - `description_changed_not_moved`: keys updated but not moved (with the reason in `errors`),
  - `unchanged_not_moved`: keys with no change,
  - `errors`: a map of key to error text.

Then report the counts and every error in the run's table. Do not change any other Jira field, and do not add comments.

## Rules

- Never create a ticket or delete one.
- Never change the Source or Type lines.
- Keep to the PDF's wording. Do not write new sentences, and do not fix grammar in the Jira text. Grammar findings go to `smefeed/smefeedback.md`.
- Do not change the status of an unchanged ticket.
- Only the PDF's tickets are touched.

## Test mode

If the prompt says TEST MODE, do not call any Jira or Confluence tool and do not write any file. Read the fixture file named in the prompt in place of the Jira or Confluence data, do the local steps, and report what the Jira or Confluence step would change.
