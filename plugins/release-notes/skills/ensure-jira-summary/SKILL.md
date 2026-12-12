---
name: ensure-jira-summary
description: Makes sure every KAN Story and Task that maps to a release-notes change has the change's summary in its Jira description, as a line "Summary: <text>". Reads the change text from samples/*-changes.json through samples/jira-map.json. Adds the line only where it is missing and keeps the rest of the description. Use when the user asks to ensure, check, or fix the summary in Jira tickets, or after new Stories are created.
---
<!--
Skill: ensure-jira-summary
Purpose: Makes sure every KAN Story and Task that maps to a release-notes change has the change's summary in its Jira description, as a line "Summary: <text>".
Author: Release notes capstone
Version: 1.3.0
Last updated: 2026-12-12
Last reviewed: 2026-12-12 (scored once against peer-review-rubric.md, see rubric-scores.md)
Next review due: 2027-03-12
Tested against: not yet recorded
Scope: fixed. Works on the release-notes samples, outputs and Jira project KAN, not on a file you name.
-->


# Ensure Jira Summary

Every release-notes Story should carry the change's summary in its description, so a reader of the ticket sees the exact release-note text without opening the samples. This skill checks each mapped Story and adds the line where it is missing.

Run everything from the repo root: the repo root (the folder that holds `src/`, `plugins/` and `samples/`).

## Sources of truth

- `samples/jira-map.json`: `cloudId`, and for each sample the `stories` map from change id (for example `C1`) to Jira key (for example `KAN-7`).
- Jira: the description of each Story. The description is the source of truth for the summary and the type.
- `samples/sample-N-changes.json`: the `summary` and `type` of each change. These must follow the Jira description. The sample files are updated from Jira, never the other way round.

Do not use the Jira title for the summary, unless the description has no `Summary:` line (see Step 3b). Titles have a prefix such as `Sample 1 C1:` and sometimes a ticket id.

## Steps

1. **Build the expected list.** For each sample in `jira-map.json`, pair every change id in `stories` with its summary from `samples/sample-N-changes.json`. Skip any change id that is not in the changes file, and report it. Skip any Story key that is not in `jira-map.json`.

2. **Read the descriptions.** Run one JQL search:
   `project = KAN AND issuetype in (Story, Task) ORDER BY key ASC`
   with `view: "evidence"`, `maxResults: 100`, and `responseContentFormat: "markdown"`. The result is too large to read inline and is saved to a file. Parse that file with a short Python script, and read it with the script, not with `Read`. Page with `nextPageToken` if `isLast` is false.

3. **Find the summary for each mapped Story.**
   - a. If the description has a line `Summary: <text>`, that text is the summary.
   - b. If it has no `Summary:` line, use the Jira heading (the summary field) as the summary, with any `Sample N Cx:` prefix and any trailing ticket id such as `(NW-1042)` removed. Then add `Summary: <text>` to the description (step 4).
   - Then compare the summary with the change's `summary` in `samples/sample-N-changes.json`. If they differ, update the changes file to the Jira text. Keep the text exactly as Jira has it.

4. **Fix the description, one ticket at a time.** Add what is missing. Never drop existing text.
   - If there is no `Summary:` line (step 3b), add `Summary: <summary>`.
   - If there is no `Type:` line, decide the category with the `release-note-categories` skill, and add `Type: <category>` (for example `Type: Known issue`). Use the category name, not the build type value.
   - If the description is empty or only `None`, the new description is the lines above, with nothing after them.
   - Otherwise the new description is the lines above, a blank line, then the existing description, unchanged.
   - Write it with `editJiraIssue`, `contentFormat: "markdown"`, and `fields: {"description": <new text>}`. Send the full description, because the edit replaces the field.

5. **Update the sample files.** Set each change's `summary` (and `type`, if a `Type:` line was added or is already present and differs) in `samples/sample-N-changes.json` to match the description. Write the files with the Python `json` module, keeping the existing structure.

6. **Report.** Give the counts: already ok, summary added, type added, sample file updated, skipped, and failed. For every failure, give the key and the error. For every skipped change, give the sample and id.

## Rules

- Only edit the `description` field in Jira. Do not change the Jira summary field, status, labels, or epic links.
- A `Type:` line is added only when there is none. An existing `Type:` line is never changed by this skill.
- Do not create or delete tickets. Creating missing Stories is the `release-notes-updater` job.
- Do not touch Stories outside the mapping, even if they look related.
- Re-running is safe. A Story that already has the summary is skipped.
- If a `Summary:` line in Jira differs from the changes file, the changes file is updated to the Jira text. The Jira description is never overwritten to match the changes file.
- Every `summary` in every `samples/*-changes.json` file (sample-1 through sample-5, and any sample added later) must equal the `Summary:` line in the Jira description of its mapped Story, exactly. Update the sample JSON to match Jira. Never change the Jira description to match the sample JSON.
- Each sample summary comes from the description of its associated Jira Story, never from the Jira heading. If the description has no `Summary:` line, first add one from the heading (step 4), then take the sample summary from that new line. A heading edited on its own (for example, shortened to 7 words) does not change any sample summary.
- Check this on every run. Compare the text exactly, not ignoring case or whitespace, so that a changed word is caught.

## Output after a run

Give a short table of key, sample, change id, and result (`ok`, `fixed`, `failed`). Then say how many were fixed in total.

## Test mode

If the prompt says TEST MODE, do not call any Jira or Confluence tool and do not write any file. Read the fixture file named in the prompt in place of the Jira or Confluence data, do the local steps, and report what the Jira or Confluence step would change.
