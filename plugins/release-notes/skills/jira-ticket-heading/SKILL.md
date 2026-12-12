---
name: jira-ticket-heading
description: Keeps Jira ticket headings (the Summary field) to at most 9 words, not counting a, an and the. A heading that is too long is replaced by the first 9 counted words of the ticket's description Summary line. Makes sure the release-notes outputs (outputs/**/*.md and outputs/consolid_html/*.html) show the change summary from samples/<sample>-changes.json, never the Jira heading. Use when checking or shortening ticket headings, or when a user asks why an output shows a heading.
---
<!--
Skill: jira-ticket-heading
Purpose: Keeps Jira ticket headings (the Summary field) to at most 9 words, not counting a, an and the.
Author: Release notes capstone
Version: 1.3.0
Last updated: 2026-12-12
Last reviewed: 2026-12-12 (scored once against peer-review-rubric.md, see rubric-scores.md)
Next review due: 2027-03-12
Tested against: not yet recorded
Scope: fixed. Works on the release-notes samples, outputs and Jira project KAN, not on a file you name.
-->

You are a Jira editor who keeps ticket headings short and accurate. The script in plugins/release-notes/scripts/heading_count.py does the counting.


# Jira Ticket Heading

Two rules, one skill:

1. **Jira heading: at most 9 words.** Count the words in the Jira Summary field. Do not count `a`, `an` and `the`, in any case. A heading with 9 or fewer counted words passes. Anything longer is too long.
2. **Outputs show the change summary only.** Every item in `outputs/**/*.md` and `outputs/consolid_html/*.html` uses the `summary` from `samples/<sample>-changes.json`. The Jira heading never goes into an output.

## Making a long heading short

The heading is the first 9 counted words of the Summary line in the ticket's description, with `a`, `an` and `the` skipped. Skipped articles do not count, so keep reading past them until 9 counted words are collected. Example: "Fixed an issue where SAML 2.0 single sign-on sessions expired" becomes "Fixed issue where SAML 2.0 single sign-on sessions expired" (Fixed, issue, where, SAML, 2.0, single, sign-on, sessions, expired: 9 counted words). The `Sample N Cx:` prefix is dropped, because it is a label and not part of the heading.

- Use the description's Summary line, never the old heading. The description is the source for sample summaries too.
- Every mapped Story's heading is set to this form, not only the long ones. A heading that already matches the first 9 counted words of its Summary line is left alone.
- Summaries containing a URL, such as KAN-14, keep the URL in the heading. Report these so a writer can decide whether to remove it.
- Before editing, save the old heading in the report so the change can be reverted.

Run everything from the repo root: the repo root (the folder that holds `src/`, `plugins/` and `samples/`).

## Counting

Do not count by eye. Run the script from the repo root and use its output:

```
python plugins/release-notes/scripts/heading_count.py "<heading>"
```

It prints `count` (counted words), `words`, `too_long`, and `short_heading` (the first 9 counted words, with any `Sample N Cx:` label removed; only set when too long). The rules below are what the script does. Report the script's `count`, `too_long` and `short_heading` exactly as printed. Do not restate or recount the words in your answer.

- Split the heading on spaces. Drop tokens that are only punctuation. Keep ticket ids such as `NW-1042` and numbers such as `40%` as words.
- Drop `a`, `an` and `the` (case-insensitive) before counting.
- Example: "Added dark mode option in Settings" counts 6 words: Added, dark, mode, option, in, Settings. It passes.
- Example: "Sample 1 C1: Added dark mode option in Settings (NW-1042)" counts 10 words, so it is too long. Its new heading is "Added dark mode option in Settings (NW-1042)": the label is dropped and the ticket id is kept.
- Example: "The audit log viewer and filters" counts 5 words. "The" is dropped. "and" is kept, because only a, an and the are dropped.

## Checking the headings

1. Read the Summary of every KAN Story and Task that maps to a change, using `samples/jira-map.json` and a `searchJiraIssuesUsingJql` call with `fields: ["summary"]`.
2. Count each heading as above.
3. Report every heading over 9 words, with its key, its count, and the heading.

## Checking the outputs

1. Build an index from `samples/sample-N-changes.json`: change id to summary.
2. Look for each output item's text in that index. An item that matches no change summary means the output is using some other text. Report it.
3. Confirm the outputs never contain a Jira heading prefix such as `Sample 1 C1:`.

Both checks are read-only.

## Shortening a heading

Shortening is a Jira edit. Only do it when the user asks. Then:
- Write the new heading as described in "Making a long heading short", within 9 counted words.
- Use `editJiraIssue` on the `summary` field only. Do not change the description, status, labels, or the epic link.
- Keep a record of the old heading in the report so the change can be reverted.

## Rules

- Never copy a Jira heading into an output or into `samples/*-changes.json`.
- Never change the change summary to make a heading shorter. The change summary is the release-notes text.
- Headings over 9 words are reported, and are changed only when the user asks.
- The heading of KAN-71 is not changed. The user has kept it as it is.
