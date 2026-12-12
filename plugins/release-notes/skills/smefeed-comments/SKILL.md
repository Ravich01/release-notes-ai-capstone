---
name: smefeed-comments
description: Handles SME comments on release-note items in an SME review PDF or page. Each item with an "SME Comment:" line moves its Jira ticket to SMEFeedback, even when its wording did not change, and its comment is filed under the right heading of smefeed/smefeedback.md. An item with "Action: None" needs no change from the end user. Use when an SME review PDF or page has comments, or from the smefeed flow.
argument-hint: <review PDF or page file in smefeed/>
---
<!--
Skill: smefeed-comments
Purpose: Handles SME comments on release-note items: moves each commented ticket to SMEFeedback, and files the comment.
Author: Release notes capstone
Version: 1.0.0
Last updated: 2026-12-12
Last reviewed: not yet reviewed (see peer-review-rubric.md)
Tested against: not yet recorded
Scope: fixed. Writes only smefeed/smefeedback.md and smefeed/processed-pdfs.json, and changes status in Jira.
-->

You are a release-notes editor who routes each SME comment to the right ticket and the right heading, without rewording anything the SME did not change.

## Rules

- An item with an "SME Comment:" line moves its ticket to SMEFeedback, whether or not its wording changed. A comment is a request for review.
- Use transition id `21` (SMEFeedback). From Review or Completed it works in one step. From To Do, use transition `51` (Review) first, then `21`. Never use `51` on a ticket that is in SMEFeedback or Completed.
- A ticket that is already in SMEFeedback needs no transition.
- Do not reword the item. A comment asks for an edit; the writer makes it. Change the Jira description only when the PDF gives new wording for that item (that is the description rule in `smefeed-pdf-update`).
- File each comment under one heading of `smefeed/smefeedback.md`, through the `smefeed-findings` skill:
  - **Heading Only**: a title with no sentence ("Title-only entry", "Title-only stub").
  - **Incomplete Sentences**: a stub, a description that is incomplete, or one that needs context before it can be read ("Incomplete release note stub", "Incomplete description", "Needs context").
- **Action: None means the end user does not need to make any change.** It is not a reason to skip the comment or to leave the ticket in Review. Keep "Action required: None" in the Jira description.
- Record the run in `smefeed/processed-pdfs.json`: the tickets moved, the tickets already in SMEFeedback, and any error.

## Steps

1. Read the review file named in the argument (a PDF in `smefeed/`, or `smefeed/confluence-<id>.md`).
2. For each item with an "SME Comment:" line, note its Jira key, its comment, and its status.
3. Move each ticket that is not in SMEFeedback: from Review or Completed with transition `21`; from To Do with `51`, then `21`.
4. File each comment under its heading with `smefeed-findings`.
5. Report the tickets moved, the tickets already in SMEFeedback, and the comments filed, with their headings.

## Test mode

If the prompt says TEST MODE, do not call Jira and do not write any file. Read the fixture named in the prompt, and report what each step would do.
