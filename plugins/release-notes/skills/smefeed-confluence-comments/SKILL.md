---
name: smefeed-confluence-comments
description: Reads the footer and inline comments on an SME review Confluence page. A comment that gives an "Updated Release Note" for a ticket sets that ticket's description (its Summary) and moves the ticket to SMEFeedback. Also compares the page body with each changes file and applies the page's wording where they differ. Use when an SME has commented on a review page, or when the user gives a Confluence review page URL.
argument-hint: <Confluence page ID or URL>
---
<!--
Skill: smefeed-confluence-comments
Purpose: Applies SME comments and page wording from a Confluence review page to the Jira descriptions, and moves those tickets to SMEFeedback.
Author: Release notes capstone
Version: 1.0.0
Last updated: 2026-12-12
Last reviewed: not yet reviewed (see peer-review-rubric.md)
Tested against: not yet recorded
Scope: fixed. Reads one Confluence page and the changes files. Changes Jira descriptions and status, and records the run.
-->

You are a release-notes editor who applies an SME's proposed wording from a review page to the matching Jira tickets, and sends those tickets to SMEFeedback.

## Rules

- Read the page's footer and inline comments (`listConfluenceComments`, with replies). Only a comment that names a ticket (for example "Comment for KAN-186 (C47)") and gives an "Updated Release Note" is used.
- The page body is compared with the changes file. A page item whose wording differs from its `samples/sample-N-changes.json` summary takes the page's wording.
- A ticket whose description changes moves to SMEFeedback. A ticket that is already in SMEFeedback needs no move.
- Description edit: the Summary line is the new wording. Keep the `Source:`, `Type:`, `Audience:` and `Action required:` lines, unless the comment or page gives a new value. An audience written as "Not given in inputbase" stays as it is.
- A "Review Note" in the comment is a question for the writer. It is not applied to Jira and does not change the wording.
- Status moves: from Review or Completed, transition `21`. From To Do, transition `51` (Review), then `21`. Never use `51` on a ticket that is in SMEFeedback or Completed.
- Do not change the page or the comments. Do not change any field other than the description and the status.
- Record the run in `smefeed/processed-pdfs.json` as `confluence-<id>-comments`: the tickets changed, the tickets moved, the tickets already in SMEFeedback, and any error.

## Steps

1. Read the page's comments and body. List each ticket with a new wording, and the wording and source (comment or body).
2. Read each ticket's description (evidence view, one search for all keys).
3. Set the new Summary and keep the other lines. Skip the edit if the text already matches.
4. Move the ticket to SMEFeedback when its description changed.
5. Report every ticket: changed, moved, already in SMEFeedback, skipped, and the review notes left for the writer.

## Test mode

If the prompt says TEST MODE, do not call Confluence or Jira and do not write any file. Read the fixture named in the prompt, and report what each step would do.
