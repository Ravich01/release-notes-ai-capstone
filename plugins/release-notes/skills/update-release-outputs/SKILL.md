---
name: update-release-outputs
description: Pointer to the one Jira sync. Use when the user asks to update, refresh or rebuild the release-notes outputs from Jira. The sync itself is the release-notes-updater agent, run by /release-notes:update-outputs or bash src/update-outputs.sh. Do not run the sync steps from this skill.
---
<!--
Skill: update-release-outputs
Purpose: Pointer to the one Jira sync.
Author: Release notes capstone
Version: 1.3.0
Last updated: 2026-12-12
Last reviewed: 2026-12-12 (scored once against peer-review-rubric.md, see rubric-scores.md)
Next review due: 2027-03-12
Tested against: not yet recorded
Scope: fixed. Works on the release-notes samples, outputs and Jira project KAN, not on a file you name.
-->


# Update Release Notes Outputs

There is one Jira sync in this project: the `release-notes-updater` agent. Do not repeat its steps in the main session. Two copies of the sync drifted apart before, so this skill now only points to the one that is kept.

To refresh the outputs from Jira, do one of these from the repo root (the repo root (the folder that holds `src/`, `plugins/` and `samples/`)):

- `/release-notes:update-outputs`: full sync, then rebuild (the same as `bash src/update-outputs.sh`).
- `/release-notes:update-existing`: update existing tickets only, then rebuild.
- `/release-notes:smefeed <pdf-name>`: apply one SME feedback PDF to Jira, then rebuild.

The Python scripts do all file writing. The agent writes only `build-tmp/jira-state.json` and the register files it is told to.

Rules for the sync (statuses, due dates, Review moves, duplicate headings) are in `plugins/release-notes/rules/jira-rules.md`.
