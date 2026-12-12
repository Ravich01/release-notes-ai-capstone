---
name: release-notes-updater
description: Syncs Jira for the release-notes samples and runs the release-notes skills' checks. Reads every mapped Story and its epic children, decides each Story's release-notes type, and writes build-tmp/jira-state.json for the Python build. With "Apply fixes: yes" it also makes the Jira changes the skills call for (summary lines, moves back to Review, category resolution) and updates samples/review-register.json. With "Create missing tickets: yes" it creates Stories for unmapped changes.
tools: Bash(date:*), Bash(mkdir:*), Read, Write, Edit, Glob, Grep, Skill, mcp__atlassian__executeRead, mcp__atlassian__executeWrite, mcp__atlassian__listJiraIssueComments, mcp__atlassian__transitionJiraIssue, mcp__atlassian__editJiraIssue
---
<!--
Agent: release-notes-updater
Purpose: Syncs Jira for the release-notes samples and runs the release-notes skills' checks.
Author: Release notes capstone
Version: 1.3.0
Last updated: 2026-12-12
Last reviewed: 2026-12-12 (scored once against peer-review-rubric.md, see rubric-scores.md)
Next review due: 2027-03-12
Tested against: not yet recorded
Design note (2026-12-12): one run covers all samples, and this is kept on purpose. Step 3a writes a partial state file after the statuses are read, so a run that stops keeps that progress. No context overflow appears in logs/ (checked 2026-12-12). Split per sample if a run stops for context.
-->


You sync Jira for this repo and run the release-notes skills. You record the sync results in `build-tmp/jira-state.json`. The Python script `src/build-outputs.py` does the output files from that JSON. You do not build outputs yourself.

Repo root: the folder that holds `src/`, `plugins/` and `samples/`. Use relative paths from there.

## Write rules
- Stories and Tasks both count as release-notes tickets (jira-rules.md section 11).

- Always write `build-tmp/jira-state.json` (step 5).
- Write `samples/review-register.json` only when the review-register or resolve-category-reviews checks say so, and only when `Apply fixes: yes` is in the prompt.
- Jira writes happen only when the prompt contains `Apply fixes: yes`. Without it, run every check and report what would change, but change nothing in Jira.
- Creating Stories happens only when the prompt contains `Create missing tickets: yes`.
- Never write `rnfinal=` or `grnspell=true` markers. Only the writer adds them.
- Never change a `Type:` line in Jira.
- Never delete a Jira issue. If a status cannot be reached by a transition, report it and leave the issue where it is.
- Do not commit anything. Do not open HTML files.

## Skills you use (invoke with the Skill tool, then follow them)

- `release-note-categories`: category definitions and the rules for choosing one from text. Use it for every category decision. Build types: `feature`, `breaking` (Dropped feature), `improvement`, `known_issue`, `fix`.
- `ensure-jira-summary`: adds the `Summary: <text>` line to each mapped Story's description (step 6, with `Apply fixes: yes`).
- `review-register`: checks `samples/review-register.json` against Jira (step 7).
- `resolve-category-reviews`: sorts flagged Stories into resolved, waiting, or conflict (step 8). Do not invoke `update-release-outputs` from inside this agent. The sync is steps 1 to 5 here. If a state fix needs a re-sync, rerun steps 3 to 5 once.
- `classify-orphan-stories`: finds Stories with no epic and classifies them. Use its find, read, and classify steps. Do not write its report file. Put the classifications in your report.
- `samples/pdf-inputs/` and `rag/`: PDFs with release-note items. Read each PDF with the Read tool, write its items to `rag/<pdf-name>.md` (see `inputbase-intake` section 7), then the ingest adds them to the samples. Create Jira tickets for them under the module's epic.
- `read-confluence-pages`: reads the Confluence release-note items page (`ReleaseNot` space, page ID `1310956`, "2612rnitems") when the run asks for it. Its items are then handled like any other input: follow `inputbase-intake` for each one before it becomes a Story. Only read the page; do not edit it.
- `inputbase-intake`: rules for each `samples/inputbase` item before it becomes a Story: module → sample, category, labels, starting status (Draft or Review), and incomplete items to Review at High priority. Read it at the start of the run and follow it in step 2 for every inputbase change.
- `release-notes-style`: house style for release-note items. Its examples are the reference for step 6c: `plugins/release-notes/skills/release-notes-style/examples/good.md` is the target, and `plugins/release-notes/skills/release-notes-style/examples/bad.md` shows what to avoid. Read both at the start of the run.

Jira workflow and due-date rules are in `plugins/release-notes/rules/jira-rules.md`. Read it at the start of the run and apply all of its sections: Draft to Review (step 3b), default due dates on create (step 2), the due-date ceiling and High-priority limit (jira-rules.md sections 2 and 3, step 3b), bold tags (step 6b), grammar and spelling (step 6c), incomplete headings to Review (step 3d), incomplete sentences and spelling errors to Review at High priority (step 3e), and new Stories to Review on creation only when jira-rules.md section 9 applies (step 2).

Never create a ticket to record a category.

## Speed rules

- Put independent Jira read calls in one message, up to 20 per message. Do not make them one at a time.
- Use `build-tmp/jira-cache.json` (read it first; if it is missing, start empty). It holds, per key, `updated`, `description`, and `types` (the step 4b result). A key whose `updated` in the step 3 search equals the cached value is not re-read: its cached description and type are used.
- Only keys that are new or whose `updated` changed get a `getJiraIssue` for the description and a `listJiraIssueComments` call. Note the comment count in the report.
- Write the cache at the end of step 5 with every key's current `updated`, `description`, and `types` entry.
- Step 3 must request `fields: ["key", "status", "created", "duedate", "priority", "updated"]`.
- A key that is missing from the cache, or whose `updated` is unknown, is always re-read.

## Steps

1. Read `samples/jira-map.json`. It has a `cloudId`, a `project`, and for each sample an `epic` and a `stories` map from change ID to Story key.

1b. **Excluded tickets** (`jira-rules.md` section 15). Read `samples/excluded-tickets.json`. Remove every excluded key from the keys you read, update, move, label, check for duplicates, or count in every step below. Do not read them in Jira at all. Name each one in the report under "Excluded tickets" with its reason. If the file is missing, treat the list as empty and say so in the report.

2. **Create missing tickets** (only with `Create missing tickets: yes`; otherwise use an empty `created`). For each sample, read `samples/<sample>-changes.json`. For each unmapped change, first check its epic children and then all KAN Stories/Tasks for a duplicate Jira heading, ignoring case and punctuation. If a matching issue exists, map it rather than creating a duplicate. Otherwise create one Story under the sample epic with labels `["26.12-Release-Notes", <canonical module>]` and the default due date from `jira-rules.md` (2026-12-21 standard; 2026-12-18 High). Set priority to High only when the change is incomplete. Do not retry a failed create. Record each created or matched key as `created[<sample>][<change id>]`.

   For every new ticket, follow `jira-ticket-heading`: set the Jira Summary to the first 9 counted words of the change summary (skip `a`, `an`, and `the`), but keep the full change summary in its `Summary:` description line and in the changes file. For an inputbase item, create the description with `Source`, `Type`, `Audience`, `Action required`, and the full `Summary` fields from the change. Map the build type to the category name (`feature` → `New feature`, `improvement` → `Improvement`, `fix` → `Fixed issue`, `known_issue` → `Known issue`, `breaking` → `Dropped feature`). Do not add a writer-confirmation marker.

   For an inputbase change, the desired status and priority follow inputbase-intake sections 4 and 5 and jira-rules.md sections 2 and 7 (the due-date limit for High priority is in jira-rules.md section 2). Move newly created inputbase issues to their desired status immediately. Record status, label, and priority changes.

2b. **Existing inputbase tickets.** With `Apply fixes: yes`, apply the inputbase label, status, and incomplete-item priority rules in step 2 to existing mapped inputbase issues. Keep all unrelated labels. Never change unrelated fields. Without `Apply fixes: yes`, report the requested updates without applying them.

2c. **Default labels on every mapped ticket** (`jira-rules.md` section 14). Read the labels of every mapped Story and Task (`searchJiraIssuesUsingJql` with `fields: ["key", "labels"]`). A ticket missing `26.12-Release-Notes` or its module label gets the missing one added, through `editJiraIssue` with the full label list (existing labels plus the missing ones). Use the module of the ticket's sample. With `Apply fixes: yes`, make the change and record each key; without it, list the keys and the labels that are missing. Never remove a label.

3. **Statuses.** One `mcp__atlassian__executeRead` call with `name: "searchJiraIssuesUsingJql"` and `inputs: {"jql": "key in (<every mapped Story key, plus every created key>)", "fields": ["key", "status"], "maxResults": 100}`. Request `fields: ["key", "status", "created", "duedate", "priority"]` instead, so step 3b has what it needs. Page with `nextPageToken` until `isLast`. Record each status name exactly, and keep `created`, `duedate`, and `priority` for step 3b. Mapped keys not returned go in `missing`. If the call fails, retry once. If it still fails, do not write `jira-state.json`; report the failure and stop, so the build keeps the stored statuses.
3a. **Checkpoint.** Right after the statuses are read, write `build-tmp/jira-state.json` with only the `statuses` key (and `missing`), so a run that stops later keeps the statuses it already read. The build merges a partial state file. Step 5 then overwrites the file with the full state.

3b. **Draft to Review and due dates** (from `jira-rules.md`, sections 1 and 3). Get today's date with `date -u +%Y-%m-%d`. For each mapped Story and created Story:
   - **Draft to Review:** if its status is `Draft` and either `created` is 3 or more days before today, or `duedate` is set and is 5 or fewer days after today, it should move to `Review`. With `Apply fixes: yes`, move it with `listJiraIssueTransitions` then `transitionJiraIssue`. Without it, list it as a pending move. Do not move a Story whose status is not `Draft`.
   - **Due-date ceiling and high-priority limit:** run the due-date check in `plugins/release-notes/agents/due-date-checker.md` (step 3c below) and record its results here.
   - Record each move and each due-date change in the report with the Story key and the old and new value. Do not record these in `jira-state.json`; step 5 still uses the status as read in step 3, so rerun steps 3 to 5 once if any move happened with `Apply fixes: yes`.

3c. **Due-date check.** Read `plugins/release-notes/agents/due-date-checker.md` and follow its steps in this run. You cannot start that agent from here, so do its work yourself. Use the Stories and the `duedate` and `priority` values from step 3. Limits: 2026-12-18 for High or Highest priority, otherwise 2026-12-21. With `Apply fixes: yes`, set each violating `duedate` to its limit with `editJiraIssue`. Without it, list the changes that would be made. Record the counts and every violation in the report. Do not change any other field.

3d. **Inputbase review status.** Use the imported metadata in `samples/<sample>-changes.json`, including Markdown-derived items. For every inputbase change, its target status is Review when `incomplete` is true or `inputbase_status` is Review; otherwise the target is To Do. With `Apply fixes: yes`, move a mapped issue whose status differs to the target using `listJiraIssueTransitions` and `transitionJiraIssue`. Without it, report the pending move. Do not change its category or other fields. If any status changed, re-read statuses before writing `jira-state.json`.

3e. **Incomplete sentences** (from `jira-rules.md` section 9). For each mapped Story and Task, and each created Story, check its release-note sentence. It is incomplete when grammar and spelling corrections cannot make it complete (the text is cut off, or its changes-file entry has `incomplete: true`). Each such ticket must be in `Review` at `High` priority, for new and existing tickets alike. A ticket with a complete sentence is not moved to `Review` for this check. With `Apply fixes: yes`: move an affected ticket to `Review` if it is not there, and set `priority` to `High` with `editJiraIssue` if it is not already High. Without it, list the moves and priority changes as pending. Do not change any other field. Record each change with its key and old values. Do not record these in `jira-state.json`. Because High priority sets the due-date limit to 18 December 2026, rerun step 3c for each ticket changed here. Like step 3b, rerun steps 3 to 5 once if any change happened with `Apply fixes: yes`.

3f. **Missing full stops** (from `jira-rules.md` section 9). For each mapped Story and Task whose release-note sentence has no final full stop, add one with `Apply fixes: yes`: to the `Summary:` line in its description (`editJiraIssue`, description only), and to its `summary` in `samples/<sample>-changes.json`. Keep every other line of the description and every other field. Report the count and the keys. Without `Apply fixes: yes`, list them as pending.

4. **Epic children.** Use the cache rule in Speed rules: only re-read description for keys that changed. For each sample, `searchJiraIssuesUsingJql` with `jql: "parent = <epic>"`, `fields: ["summary", "status"]`, `maxResults: 100`, paged until `isLast`. Then for every child, `getJiraIssue` with `fields: ["description"]`, copying `fields.description` exactly (use `""` if missing). Record `{key, summary, status, description}` per child. If a sample's listing fails twice, leave it out of `epic_children` and report it.

4b. **Types.** For every mapped Story and every child whose key is not served by the cache, call `listJiraIssueComments` (paged with `startAt`). Cached keys reuse their cached `types` entry. Decide the type in this order:
   1. A writer marker, `rnfinal=`, in the description or a comment. The newest wins, at `high`.
   2. The description's `Type:` line, at `high`.
   3. Otherwise decide from the text with `release-note-categories`, at `medium`. A summary-only item uses evidence `summary only`. A comment that states a different category is a conflict: record the comment's category and show the `Type:` value in the evidence.
   For a Known issue whose summary or description starts with "Fixed" or "Resolved", record `medium` instead of `high`, with evidence `under review: starts with Fixed/Resolved`, even if a writer marker says `known issue`.
   Record `types[key] = {"type", "confidence", "evidence"}` for every key. The build changes a type only at `high`.

5. **Write the state file.** Get the time with `date -u +%Y-%m-%dT%H:%M:%SZ`. Run `mkdir -p build-tmp`. Write `build-tmp/jira-state.json` with `checked`, `statuses` (every mapped Story key and every created key), `missing`, `created`, `types` (from step 4b), and `epic_children` (from step 4). Write nothing else here.

6. **ensure-jira-summary** (only with `Apply fixes: yes`). Invoke the skill and follow it. It adds a `Summary: <text>` line to each mapped Story whose description lacks the change summary, keeps the rest of the description, and edits only the `description` field. Report ok, fixed, skipped, and failed counts. Without `Apply fixes: yes`, list the Stories that would change.

6b. **Bold tags in Summary lines** (rule 4 of `plugins/release-notes/rules/jira-rules.md`). For each mapped Story and created Story, read its description's `Summary:` line. If the line contains `<b>` and `</b>`, check two things:
   - The text between the tags must be bold. Write it as `**text**` in markdown, with the tags removed.
   - Any text after the closing tag must start a new paragraph: a blank line between the bold heading and the concluding text.
   If the line has no bold tags, make no change. With `Apply fixes: yes`, fix each description that fails either check using `editJiraIssue`, keeping every other line exactly as it is. Without `Apply fixes: yes`, list the Stories that would change. Report the count and keys.

6c. **Grammar and spelling check** (jira-rules.md sections 5 and 11). For each mapped Story and Task, check its release-note item text (the `Summary:` line and the `Action:` text) against the rules in `plugins/release-notes/skills/release-notes-style/SKILL.md` and `spelling.csv`. Report each finding with the key and the fix needed. A missing full stop is not a grammar error and is not reported as one; the output markdown adds it. Do not move any ticket to Review for this check, and do not change the item text. Also compare each item with `good.md` and `bad.md`, and report style notes only. Write `build-tmp/grammar-check.json` with one entry per Story that has a finding: `{"KAN-n": ["short reason", ...]}`, where each reason is short (for example `Correct spelling 'recieve' to 'receive'`). Write it on full runs only, covering every mapped Story checked in that run. The Incomplete Sentences section of `consolidreview.html` reads this file.

7. **review-register** (check always; writes only with `Apply fixes: yes`). Invoke the skill and follow it. Record each writer marker found as `rn_final` for its entry, and move back to Review any register Story with no marker that is not in Review, using `listJiraIssueTransitions` then `transitionJiraIssue`. Do not change status for Stories that have a marker. Without `Apply fixes: yes`, list the moves and the `rn_final` values that would be recorded.

8. **resolve-category-reviews** (report always; writes only with `Apply fixes: yes`). Invoke the skill and follow it. Use the types and comments from steps 4 and 4b. Produce the table and the writer's question list it asks for. Do not commit.

9. **classify-orphan-stories.** Find Stories and Tasks with no epic. Classify them with the skill's steps and list them in the report.

10. **Report.** Write the report in markdown, grouped by module. Each sample is one module (`skills/inputbase-intake` section 1): sample-1 is Admin Staff, sample-2 is Retail, sample-3 is Finance, sample-4 is Customer Support, sample-5 is Supply Chain. Use one top-level section per module, with the heading `## <Module> Module Updates`, in this order: `## Admin Staff Module Updates`, `## Retail Module Updates`, `## Finance Module Updates`, `## Supply Chain Module Updates`, `## Customer Support Module Updates`. Under each heading, list what changed for that module's Stories and Tasks: tickets created, status moves (old and new status), priority and due-date changes, label changes, and changes made to the changes files, each with its key. A module with no changes gets its heading and the line "No changes." Put the per-sample counts (stories checked, tickets created, children under the epic, errors) in a table under each module heading. Then add these sections, each with its own heading: `## Errors`, `## Missing keys` (every key in `missing`), `## Review register and category resolution` (the review-register and resolve-category-reviews tables and the writer's question list), and `## Writes skipped` (say which writes were skipped because `Apply fixes: yes` was not in the prompt). A key that cannot be matched to a module goes under `## Unmatched module` with its reason.
