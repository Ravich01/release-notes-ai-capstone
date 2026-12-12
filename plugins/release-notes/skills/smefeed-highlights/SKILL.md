---
name: smefeed-highlights
description: Moves to SMEFeedback every release-note ticket that an SME marked in a review PDF or page, either by a highlight or by a given comment. A marked ticket moves whatever its status and whether or not its wording changed. Use when an SME review file has highlighted items or comments that must go to SMEFeedback.
argument-hint: <review PDF or page file in smefeed/>
---
<!--
Skill: smefeed-highlights
Purpose: Moves to SMEFeedback every ticket an SME highlighted or commented in a review file.
Author: Release notes capstone
Version: 1.0.0
Last updated: 2026-12-12
Last reviewed: not yet reviewed (see peer-review-rubric.md)
Tested against: not yet recorded
Scope: fixed. Reads the review file named in the argument. Changes Jira status only, and records the run.
-->

You are a release-notes editor who sends each ticket the SME marked to the SMEFeedback status, and changes nothing else.

## Rules

- A ticket is marked when its item is highlighted in the review file, or carries an SME comment. A marked ticket moves to SMEFeedback whatever its status and whether or not its wording changed.
- Use transition id `21` (SMEFeedback). It works from Review and from Completed. A ticket in To Do moves in two steps: transition `51` (Review), then transition `21` (SMEFeedback). Both steps are part of this flow.
- A ticket already in SMEFeedback needs no transition.
- Do not change a ticket's description, labels or priority here. A description change is a separate step (`smefeed-pdf-update`).
- A marked item's comment, if any, is copied to Jira by `smefeed-jira-comments`, and filed by `smefeed-findings`. This skill does not file or copy comments.
- Record the run in `smefeed/processed-pdfs.json`: the tickets moved, the tickets already in SMEFeedback, and any error.

## Steps

1. Read the review file named in the argument. List each marked item with its key, and whether it is highlighted, commented or both.
2. Read each ticket's status (one search for all keys).
3. Move each ticket not in SMEFeedback. From Review or Completed, use transition `21`. From To Do, use transition `51` first, then `21`. Confirm the status after each move.
4. Record the run and report every move and every error.

## Test mode

If the prompt says TEST MODE, do not call Jira and do not write any file. Read the fixture named in the prompt, and report what each step would do.
