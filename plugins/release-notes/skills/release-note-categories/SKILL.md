---
name: release-note-categories
description: Defines the release-notes categories (New feature, Dropped feature, Improvement, Known issue, Fixed issue), maps each to the type value and section heading the build uses, and gives the rules for choosing one from a ticket's text. Use when deciding or checking the category of a release-notes item, or before classifying a Jira ticket.
---
<!--
Skill: release-note-categories
Purpose: Defines the release-notes categories (New feature, Dropped feature, Improvement, Known issue, Fixed issue), maps each to the type value and section heading the build uses, and gives the rules for choosing one from a ticket's text.
Author: Release notes capstone
Version: 1.3.0
Last updated: 2026-12-12
Last reviewed: 2026-12-12 (scored once against peer-review-rubric.md, see rubric-scores.md)
Next review due: 2027-03-12
Tested against: not yet recorded
Scope: fixed. Works on the release-notes samples, outputs and Jira project KAN, not on a file you name.
-->

You are a release-notes editor who puts each change in exactly one category.


# Release Note Categories

This skill defines the five categories a release-notes item can have, and how to choose one. It is a reference: it reads and decides, and writes nothing. It is the single source for categories. The release-notes-updater agent, the update-release-outputs skill, and the classify-orphan-stories skill all use it, and none of them should decide a category on their own.

## The categories

| Category | Build `type` | Section heading in outputs | Use when the item is |
|---|---|---|---|
| New feature | `feature` | What's New | A capability that did not exist before. |
| Improvement | `improvement` | Improvements | An existing capability that is faster, clearer, broader, or better in some measurable way. |
| Fixed issue | `fix` | Fixed (Fixed Issues in the HTML) | A defect that was there before and is now corrected. |
| Known issue | `known_issue` | Known Issues | A problem that is still open, shipped with the release, and not yet corrected. |
| Dropped feature | `breaking` | Breaking Changes | A capability that is removed, retired, or replaced, so users or integrators must act before or after upgrading. |

The build has no separate type for "Dropped feature". Its only type for removals is `breaking`, shown under "Breaking Changes". Do not add a new type without the user's approval; see the note at the end.

Source: `SECTION_ORDER` and `CHANGE_TYPES` in `src/run-pipeline.py` and `src/build-outputs.py`.

## Choosing a category

**Highest priority: the writer's confirmation.** If the ticket has a line `rnfinal=<category>` in its description or in any comment, that value is the category, at `high` confidence. The writer adds this line. It overrides the `Type:` line, the comments, and the text rules. Use the newest one if there are several. Map the value to the build type using the table above. Writers may use variants such as `known issues`, `resolved issue`, `what's new`, `enhancements`, `deprecated`, or `breaking changes`; match them with the table in `resolve-category-reviews` ("Accepted writer values").

When the category is hard to tell, use `medium` confidence and say in the report that the writer must confirm it. The writer then adds the `rnfinal=` line. Do not invent the confirmation yourself.

**Next, check the Jira ticket's `Type:` line.** In this project the ticket's type is its release-notes category. The description looks like this:

```
Source: samples/sample-3-changes.json, id C15
Type: fix
Audience: Finance administrators
Action required: None
```

Take the value after `Type:` as the category and map it to the build type. Write the category name in the Type line, not the build value: `Type: New feature`, `Type: Improvement`, `Type: Fixed issue`, `Type: Known issue`, or `Type: Dropped feature`. The build values are `feature`, `improvement`, `fix`, `known_issue` and `breaking`. Read an old `Type: feature` line as New feature, and do not write new lines in the old form. Use the `Type:` line as the answer when it is present and valid. Use the text rules below only when there is no `Type:` line, or when the value is not one of these.

Keep one category in the description. The `Type:` line is the only place a category is written. Do not repeat a build value such as `Type: feature` or `type: improvement` in any other line, for example in a "Sample: ..." line. If a description has such a leftover, report it, and do not treat it as a second Type line. If it disagrees with the `Type:` line, list it as a conflict.

**A writer marker overrides the `Type:` line.** If the description or any comment has `rnfinal=<category>`, that category is used even when the `Type:` line says something else. Report the `Type:` line as a conflict, and do not change it. The newest marker wins.

If a comment says the category is different from the `Type:` line, report both. Record the category the comment gives, with its quote, and list the `Type:` value as a conflict. Do not silently keep the `Type:` value.

Work through these in order and stop at the first that fits. Base the decision on what the ticket's own text says (description, comments, change JSON), not on the Jira status.

1. **Dropped feature.** The text says something is removed, retired, deprecated with no replacement, or replaced by something users must now use. Phrases: "removed", "no longer", "dropped", "replaced by", "use the v2 … instead", "must migrate", "incompatible".
2. **Known issue.** The text says the problem is still open or will not be fixed in this release. Phrases: "known issue", "not fixed", "will be fixed in", "workaround", "may", "can occur", "up to".
3. **Fixed issue.** The text says a defect is corrected. Phrases: "fixed", "resolved", "corrected", "no longer crashes", "failed to … " (when the failure is now gone).
4. **New feature.** The text says a new capability is added. Phrases: "added", "new", "introduces", "now lets users", "allows … to".
5. **Improvement.** None of the above. The text says an existing capability is made faster, clearer, broader, or more accurate. Phrases: "faster", "improved", "now supports", "more", "updated".

Rules that apply on top of the order:

- **Do not use the Jira status to pick a category.** "Completed" does not mean "Fixed issue". Status only decides which output file an item appears in.
- **The most recent authoritative statement wins.** If the description says "Fixed" and a later comment says "not fixed, it will be a known issue", the category is Known issue. Note the conflict.
- **A fix that leaves a limitation is a known issue** if the text says the limitation remains. Otherwise it is a Fixed issue.
- **Removal of a feature that is replaced is a dropped feature,** even if the replacement is new. The new thing can be a separate New feature item.
- **Every ticket gets one of the five categories.** There is no "unclassified" result. If the description is empty or "None" and there are no comments, classify from the summary, record the confidence as `medium`, and write `summary only` as the evidence. Then say in the report that the Jira ticket has no `Type:` line.
- **Mixed items:** pick the category that matches the change users will notice most, and note the other.
- **A Known issue cannot start with "Fixed" or "Resolved".** A summary or description that starts with either word is not a Known issue. Its category is under review: confidence `medium`, and the writer must confirm it. This holds even when a writer marker says `known issue`, as with KAN-71. Compare the first word only, ignoring case and leading spaces.

## Writing the summary for each category

Phrase the release-notes summary to fit the category:

| Category | Summary pattern | Example |
|---|---|---|
| New feature | Starts with what is new. | "Added dark mode option in Settings" |
| Improvement | States what got better. | "Dashboard loads 40% faster for large teams" |
| Fixed issue | Starts with "Fixed" or names the corrected behaviour. | "Fixed crash when exporting empty reports" |
| Known issue | Says what may happen, and what to do if it applies. | "Audit trail export may truncate user approval timestamps for journal entries exceeding 200 line items" |
| Dropped feature | Says what was removed and what replaces it. | "Removed legacy v1 export API; use the v2 export endpoint instead" |

Do not include ticket IDs, internal URLs, or the words "Sample" or "C<n>" in the summary.

## Output

When asked to categorise an item, report:

```json
{
  "key": "KAN-33",
  "category": "Known issue",
  "type": "known_issue",
  "section": "Known Issues",
  "evidence": "\"this is not fixed, it will be 'known issues'.\" (comment)",
  "conflicts": ["description says 'Type: fix'"],
  "confidence": "high"
}
```

Give the evidence as an exact quote and say where it came from. List any conflicts between sources. Confidence is `high` when a clear phrase matches, `medium` when only indirect wording or the summary supports the category, and `low` when the text is weak and the category is a best judgement. Always give one of the five categories.

## Open question for the user

"Dropped feature" and "Breaking Changes" are the same type in the build. If you want the outputs to show "Dropped feature" as its own section heading, the build needs a new type or a heading change in `SECTION_ORDER`. Ask before changing either file.
