---
name: jira-ticket-heading
description: Keeps Jira ticket headings (the Summary field) to at most 7 words, not counting a, an and the. Makes sure the release-notes outputs (outputs/*.md and outputs/html/*.html) show the change summary from samples/<sample>-changes.json, never the Jira heading. Use when checking or shortening ticket headings, or when a user asks why an output shows a heading.
---

# Jira Ticket Heading

Two rules, one skill:

1. **Jira heading: at most 7 words.** Count the words in the Jira Summary field. Do not count `a`, `an` and `the`, in any case. A heading with 7 or fewer counted words passes. Anything longer is too long.
2. **Outputs show the change summary only.** Every item in `outputs/*.md` and `outputs/html/*.html` uses the `summary` from `samples/<sample>-changes.json`. The Jira heading never goes into an output.

Run everything from the repo root: `D:\release-notes-ai-capstone\release-notes-ai-capstone`.

## Counting

- Split the heading on spaces. Drop tokens that are only punctuation. Keep ticket ids such as `NW-1042` and numbers such as `40%` as words.
- Drop `a`, `an` and `the` (case-insensitive) before counting.
- Example: "Added dark mode option in Settings (NW-1042)" counts 7 words: Added, dark, mode, option, in, Settings, (NW-1042). It passes.
- Example: "Sample 1 C1: Added dark mode option in Settings (NW-1042)" counts 10 words, so it is too long.
- Example: "The audit log viewer and filters" counts 5 words. "The" is dropped. "and" is kept, because only a, an and the are dropped.

## Checking the headings

1. Read the Summary of every KAN Story and Task that maps to a change, using `samples/jira-map.json` and a `searchJiraIssuesUsingJql` call with `fields: ["summary"]`.
2. Count each heading as above.
3. Report every heading over 7 words, with its key, its count, and the heading.

## Checking the outputs

1. Build an index from `samples/sample-N-changes.json`: change id to summary.
2. Look for each output item's text in that index. An item that matches no change summary means the output is using some other text. Report it.
3. Confirm the outputs never contain a Jira heading prefix such as `Sample 1 C1:`.

Both checks are read-only.

## Shortening a heading

Shortening is a Jira edit. Only do it when the user asks. Then:
- Write the new heading yourself, within 7 counted words, using the wording of the change summary.
- Use `editJiraIssue` on the `summary` field only. Do not change the description, status, labels, or the epic link.
- Keep a record of the old heading in the report so the change can be reverted.

## Rules

- Never copy a Jira heading into an output or into `samples/*-changes.json`.
- Never change the change summary to make a heading shorter. The change summary is the release-notes text.
- Headings over 7 words are reported. They are not changed automatically.
