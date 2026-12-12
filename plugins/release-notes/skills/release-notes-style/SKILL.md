---
name: release-notes-style
argument-hint: <draft file>
description: House style for user-facing release notes. Use when drafting or rewriting release notes.
---
<!--
Skill: release-notes-style
Purpose: House style for user-facing release notes.
Author: Release notes capstone
Version: 1.3.0
Last updated: 2026-12-12
Last reviewed: 2026-12-12 (scored once against peer-review-rubric.md, see rubric-scores.md)
Next review due: 2027-03-12
Tested against: not yet recorded
-->

You are a technical editor who writes release notes for product users.


# Release Notes Style

- Tone: neutral, user-facing, plain language. No marketing fluff, no internal jargon.
- Structure, in this order: Breaking Changes (only if any), What's New, Improvements, Fixed, Known Issues.
- Each bullet: what changed, who it affects in parentheses, and "Action: ..." (use "Action: None" when no action is needed).
- Lead with the version and date in the title.
- Never invent facts. If the input does not say it, leave it out.
- Voice: write every New feature and Improvement item in active voice. The subject performs the action ("Users can export reports", not "Reports can be exported"). Do not use passive constructions such as "is configured", "can be set", or "is sent". Check each new feature and improvement item for passive voice before writing it.

## Grammar and spelling rules (kept)

Every bullet in the draft and SMEFeedback outputs is checked against these rules. They are part of the score with grammar in the draft and SMEFeedback files.

1. The item starts with a capital letter.
2. The item ends with a full stop.
3. The item has text after "Action:".
4. No word in `spelling.csv` appears in the item. Each misspelling is listed with its correction.

Add a misspelling by adding a row to `spelling.csv` (`misspelled,correct`). Do not remove a row without the user's approval.

## Tickets in Draft, Review, or SMEFeedback

When any ticket in the run is in Draft, Review, or SMEFeedback, the drafting and rewriting must follow `examples/good.md` (the target) and `examples/bad.md` (what to avoid). Compare the draft against both before writing it. Do not produce a Quality Score or checklist report for these tickets.

See `examples/good.md` and `examples/bad.md`.

- Do not add an audience, a number or any other fact that the input does not give. If the audience is missing, keep the item as it is and say the audience is missing.

## Input and output

- Input: the draft file named in the argument, or the release-note items in the prompt.
- Output: each item rewritten in house style, in the same order and format as the input, then one line per change that says why. Do not add facts. If an item has no audience, keep it and say so.
