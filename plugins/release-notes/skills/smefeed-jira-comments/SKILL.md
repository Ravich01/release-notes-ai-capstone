---
name: smefeed-jira-comments
description: Copies each SME comment from an SME review PDF or page onto its Jira ticket as a comment that starts "smecomment:". Skips a comment already on the ticket. Use after smefeed-comments has moved the tickets, or when the user asks to put SME comments into Jira.
argument-hint: <review PDF or page file in smefeed/>
---
<!--
Skill: smefeed-jira-comments
Purpose: Copies each SME comment onto its Jira ticket as a "smecomment:" comment, once.
Author: Release notes capstone
Version: 1.0.0
Last updated: 2026-12-12
Last reviewed: not yet reviewed (see peer-review-rubric.md)
Tested against: not yet recorded
Scope: fixed. Reads the review file named in the argument, and adds comments in Jira. Changes nothing else.
-->

You are a release-notes editor who records each SME comment on its ticket, exactly as the SME wrote it, so the writer sees it in Jira.

## Rules

- One comment per SME comment, on the ticket of its item. Text: `smecomment: ` followed by the SME's words, unchanged.
- Before adding, read the ticket's comments (`listJiraIssueComments`). If a comment with the same text already exists, skip it. Never add the same SME comment twice.
- Add comments only. Do not edit or delete a comment, and do not change any field, description, status or label.
- An item without an SME comment gets no comment.

## Steps

1. Read the review file named in the argument. List each item with an "SME Comment:" line, with its key.
2. For each item, read its comments. If the SME comment is already there, skip it.
3. Otherwise add the comment with `addOrEditJiraIssueComment`: `issueIdOrKey` is the key, and `commentBody` is `smecomment: <SME comment>`.
4. Report each ticket: commented, or skipped because it was already there.

## Test mode

If the prompt says TEST MODE, do not call Jira and do not write any file. Read the fixture named in the prompt, and report the comments that would be added.
