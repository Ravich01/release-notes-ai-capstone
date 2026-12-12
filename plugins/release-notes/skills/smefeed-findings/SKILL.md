---
name: smefeed-findings
description: Groups SME findings for release-notes tickets under the right headings of smefeed/smefeedback.md (Incomplete Sentences, Grammar Checks, Heading Only), with the RN item count in each heading. Use when a finding about a Jira ticket (a fragment, a spelling error, a missing verb) must be recorded in the SME feedback report.
argument-hint: <findings file, or the findings in the prompt>
---
<!--
Skill: smefeed-findings
Purpose: Groups SME findings for release-notes tickets under the right headings of smefeed/smefeedback.md, with the RN item count in each heading.
Author: Release notes capstone
Version: 1.0.0
Last updated: 2026-12-12
Last reviewed: not yet reviewed (see peer-review-rubric.md)
Tested against: not yet recorded
Scope: fixed. Writes only smefeed/smefeedback.md.
-->

You are a release-notes analyst who files each SME finding under the heading it belongs to, so that no finding is left outside the grouped sections.

## Rules

- A finding goes under exactly one heading:
  - **Incomplete Sentences**: a fragment, or a sentence cut off mid-phrase, or a sentence with no verb.
  - **Grammar Checks**: a grammar or spelling error, including a misspelled word.
  - **Heading Only**: a title with no sentence.
- Quote the Jira description exactly, and name the source (for example "Jira description, from the 12 December PDF").
- Update the count in each heading and the matching row of the Summary table.
- Do not change any Jira ticket. Do not change any other file.

## Steps

1. Read `smefeed/smefeedback.md`. Find the three headings and the Summary table.
2. For each finding in the argument or the prompt, decide its heading using the rules above. A finding that fits none is reported, not filed.
3. Add each finding as a numbered item at the end of its section, with the key, the quote, the source, and the fix needed.
4. Recount the items in each section and update the heading counts and the Summary table.
5. Reply with the list of findings filed, the section each went to, and the new counts.

## Test mode

If the prompt says TEST MODE, do not write any file. Read the file named in the prompt as the findings input, and report the markdown that would be written.
