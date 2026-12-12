---
name: review-register
description: Keeps a saved register (samples/review-register.json) of every Story moved to Review for a release-notes category decision. On each check, looks for the writer's final category (rnfinal= in a Jira comment or description). Any register Story without a final category that is not in Review, including one moved to Completed, is moved back to Review. Use when adding Stories to the register, or checking the register against Jira.
---
<!--
Skill: review-register
Purpose: Keeps a saved register (samples/review-register.json) of every Story moved to Review for a release-notes category decision.
Author: Release notes capstone
Version: 1.3.0
Last updated: 2026-12-12
Last reviewed: 2026-12-12 (scored once against peer-review-rubric.md, see rubric-scores.md)
Next review due: 2027-03-12
Tested against: not yet recorded
Scope: fixed. Works on the release-notes samples, outputs and Jira project KAN, not on a file you name.
-->


# Review Register

The register is the saved list of Stories that were moved to Review because their release-notes category needed a writer's decision. It is kept in `samples/review-register.json` so it survives between runs.

A Story leaves the register's "open" state only when the writer records its final category. Until then it must stay in Review, even if someone moves it to Completed.

Run everything from the repo root: the repo root (the folder that holds `src/`, `plugins/` and `samples/`).

## The register file

```json
{
  "description": "...",
  "entries": [
    {"key": "KAN-86", "sample": "sample-1", "moved_on": "2026-12-07T17:02:29Z", "status_at_move": "Completed", "category_at_move": "New feature", "reason": "summary only", "rn_final": null, "last_checked": null, "history": []}
  ]
}
```

- `rn_final` is `null` until the writer records a category. Then it is the category text, such as `"Improvement"`.
- `history` is a list of `{"when", "from_status", "to_status", "note"}` entries, one for each status move the register made.
- Never delete an entry. An entry with a final category stays in the file as a record.

## The writer's marker

The writer records the final category by adding this line to a comment or the description:

- `rnfinal=<category>`

If there are several, the newest one wins. The category is one of: New feature, Dropped feature, Improvement, Known issue, Fixed issue. Map it with the `release-note-categories` skill.

Only the writer adds these markers. No agent writes them, and no agent invents one.

## Adding to the register

When a Story is moved to Review for a category decision, add an entry with:
- `moved_on`: the UTC time of the move
- `status_at_move`: the status before the move
- `category_at_move`: the category the router decided
- `reason`: the conflict or the reason it could not be decided
- `rn_final`: `null`
- `history`: one entry for the move

Do not add a Story that is already in the register. Do not add a Story that already has a writer marker.

## Checking the register

For every entry, read the Story from Jira: its status, its description, and its comments (`listJiraIssueComments`).

1. **Writer marker present.** Set `rn_final` to the newest marker's category. Record `last_checked`. Do not change the Story's status. A Story that is Completed or SMEFeedback with a marker stays where it is.

2. **No writer marker, and the status is not Review.** This applies even when the status is Completed. Move the Story back to Review. Find the transition with `listJiraIssueTransitions` for that Story, then call `transitionJiraIssue` with its `transitionId`. Check that the returned status is Review. Add a `history` entry with the old and new status. If no transition to Review exists from the current status, record an error on the entry and do not guess one.

3. **No writer marker, and the status is already Review.** Nothing to do. Record `last_checked`.

Never change any other Jira field. Never add a comment. Never change a marker.

## Rules

- The register is a record, so entries are not removed, even after a writer marker is recorded.
- Do not reverse a writer's decision. If a marker says a category, the Story's category is that value.
- Report every move and every error in the run's table.

## Test mode

If the prompt says TEST MODE, do not call any Jira or Confluence tool and do not write any file. Read the fixture file named in the prompt in place of the Jira or Confluence data, do the local steps, and report what the Jira or Confluence step would change.
