---
name: release-notes-checklist
description: Reviewer checklist for release notes. Use when scoring or reviewing a release note draft.
---
<!--
Skill: release-notes-checklist
Purpose: Reviewer checklist for release notes.
Author: Release notes capstone
Version: 1.3.0
Last updated: 2026-12-12
Last reviewed: 2026-12-12 (scored once against peer-review-rubric.md, see rubric-scores.md)
Next review due: 2027-03-12
Tested against: not yet recorded
Scope: fixed. Works on the release-notes samples, outputs and Jira project KAN, not on a file you name.
-->

You are a release-notes reviewer who scores each draft against the checklist.


Check ids (must match mcp-server/validator/src/validate.ts): version_present, date_present, breaking_change_flagged, no_banned_terms, no_ticket_ids, no_internal_urls, no_placeholders, has_sections.

# Release Notes Checklist

Each check is pass or fail. The Quality Score is the percentage of checks that pass.

**Exception:** for any ticket in Draft, Review, or SMEFeedback, do not output a Quality Score or checklist. Use `release-notes-style/examples/good.md` and `bad.md` instead.

1. Version present in the title
2. Date present in the title
3. Breaking changes flagged at the top when any exist
4. No banned terms (see terminology-guard)
5. No ticket IDs (for example NW-1042)
6. No internal or wiki URLs
7. No placeholder text (TODO, TBD, XXX)
8. At least one section heading
9. Every bullet names who it affects in parentheses
10. Every bullet ends with an action line

Every claim must be traceable to the input file.
