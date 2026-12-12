---
name: resolve-category-reviews
argument-hint: <report path, or the pasted report>
description: Resolves the open problems from a release-notes category review run. Takes the report (build-tmp/category-review.json, or a pasted report) and sorts each flagged Story into one of four states: the writer's marker is present and applied, the marker is present but not applied, the decision is waiting for the writer (medium or low confidence, or a conflict), or a text-only decision that needs confirming. It then fixes what can be fixed, keeps the rest in Review and in the review register, and produces one question list for the writer. Use when the user pastes a category review report, asks to resolve category review problems, or asks why items are "not applied".
---
<!--
Skill: resolve-category-reviews
Purpose: Resolves the open problems from a release-notes category review run.
Author: Release notes capstone
Version: 1.3.0
Last updated: 2026-12-12
Last reviewed: 2026-12-12 (scored once against peer-review-rubric.md, see rubric-scores.md)
Next review due: 2027-03-12
Tested against: not yet recorded
-->

You are a release-notes editor who resolves open category questions with the writer.


# Resolve Category Reviews

A category review run leaves three kinds of problem behind:

- **Not applied.** The build did not change a Story's type, for example "type 'feature' at medium confidence: not applied".
- **Conflicts.** The Type line, a comment, and the text disagree.
- **Unconfirmed.** The decision came from the text only, and no writer has confirmed it.

This skill resolves what it can by reading the evidence. It never makes up a decision. A category is decided only by the writer's marker, or by an explicit `Type:` line that the report has already accepted.

Run everything from the repo root: the repo root (the folder that holds `src/`, `plugins/` and `samples/`).

## Accepted writer values

A writer may type the category in several forms. The value after `rnfinal=` is matched to a category as follows.

**Matching.** Lower-case the value. Turn `_` and `-` into spaces. Remove apostrophes and other punctuation. Trim the spaces. Then compare it with the table below, ignoring a final `s` (so `known issues` matches `known issue`). `what's new` and `whats new` both become `whats new`.

| Writer value (any listed form) | Category | Build type |
|---|---|---|
| known issue, known issues, known_issue | Known issue | `known_issue` |
| fixed issue, fixed issues, resolved issue, resolved issues, fix, fixes, bug fix, bug fixes | Fixed issue | `fix` |
| what's new, whats new, new feature, new features, feature | New feature | `feature` |
| improvement, improvements, enhancement, enhancements | Improvement | `improvement` |
| dropped feature, dropped features, breaking change, breaking changes, breaking, deprecated | Dropped feature | `breaking` |

- A value that matches none of these is not a category. Report it with the quote, and leave the Story in Review. Do not guess.
- These variants are accepted at the same confidence as the marker itself. The Fixed/Resolved rule still applies (see step 3, state C). A Known issue whose opening starts with "Fixed" or "Resolved" stays in Review even when the writer's value is a known-issue variant.

**Cases from the last report:**
- KAN-33 and KAN-71: the writer's value is `known issues` or `known issue`, which is accepted as Known issue. Both openings start with "Fixed", so both stay in Review (state C) until the writer rewords the opening or changes the category.
- KAN-116 and KAN-120: no writer marker. They stay in Review (state D) until the writer adds one, for example `rnfinal=New feature` for KAN-116. KAN-120 also needs its cut-off summary fixed first.

## Sources

- The report: `build-tmp/category-review.json`, or the report the user pasted. If the pasted report is cut off, say which part is missing. Do not guess the rest.
- `build-tmp/jira-state.json`: the `types` object the build reads, if it is still present.
- `samples/review-register.json`: the saved register of Stories moved to Review (managed by the `review-register` skill).
- `plugins/release-notes/skills/release-note-categories/SKILL.md`: the categories, the build types, and the confidence rules.
- Jira: each flagged Story's description and comments (`listJiraIssueComments`, paged with `startAt` until `isLast`).

## Steps

1. **List the flagged items.** Take every Story in the report that is listed as "not applied", every conflict, and every item marked medium or low confidence. Include each item named under "Category decisions to review" as well.

2. **Read the evidence for each item.** For each Story, read its description and comments. Find the newest writer marker, `rnfinal=<category>`, and any `Type:` line. Use the exact quote for the evidence.

3. **Sort each item into one state.**

   - **A. Marker present, applied.** The build already uses the writer's category. Mark it resolved. Record `rn_final` in the register with the `review-register` skill.
   - **B. Marker present, not applied.** Find out why. Check that the Story is in `jira-state.json` `types`, that its confidence is `high`, and that the category maps to a valid build type. If the cause is a stale state file, fix it by running the sync (step 5). Do not edit the outputs or the `types` object by hand.
   - **C. No marker, medium or low confidence, or a conflict.** Leave it in Review. Make sure it has a register entry, by adding it with the `review-register` skill if it is missing. Put it on the writer's question list (step 4).
   - **D. Text-only decision, no `Type:` line.** The category came from the text, so it needs the writer's confirmation. Put it on the question list, with the candidate category and the sentence that supports it.

   State C also covers a Known issue whose summary or description starts with "Fixed" or "Resolved", even with a `known issue` marker (KAN-71). Keep it in Review and add it to the question list with that reason.

   A comment that states a category without a marker is a conflict, not a decision. For example, "this is not fixed, it will be known issues" is strong evidence, but the writer must still add `rnfinal=` before the build will apply it at high confidence.

4. **Write the writer's question list.** One line per item in state C or D. Give the key, the candidate category, the evidence in a quote, and the marker the writer should add, for example `rnfinal=Known issue`. Keep it short enough to paste into Jira.

5. **Re-run the sync when needed.** Only when a state B fix needs it, run the `update-release-outputs` skill. It reads Jira, writes `build-tmp/jira-state.json`, and rebuilds the outputs. Do not edit the outputs or the state file by hand.

## Rules

- Never write `rnfinal=` yourself. Only the writer adds them.
- Never change a `Type:` line in Jira, and never change a category in a changes file to force it through.
- Do not raise a text-only decision to high confidence. Only a writer marker, or a `Type:` line that the report has already accepted, gives high confidence.
- Do not change a Story's status to fix a category problem. Items waiting for the writer stay in Review. The `review-register` skill moves a Story back to Review if someone moved it.
- Do not create or delete tickets.

## Output

1. A table with these columns: key, sample, change id, state (A/B/C/D), what was done, and the open question if there is one.
2. The writer's question list from step 4.
3. The counts: resolved, fixed and re-synced, waiting for the writer, and errors. For every error, give the key and the exact message.
4. If a re-sync ran, say whether the "not applied" count went down, and which items are still not applied.
