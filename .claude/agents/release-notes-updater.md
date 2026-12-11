---
name: release-notes-updater
description: Syncs Jira for the release-notes samples and runs the release-notes skills' checks. Reads every mapped Story and its epic children, decides each Story's release-notes type, and writes build-tmp/jira-state.json for the Python build. With "Apply fixes: yes" it also makes the Jira changes the skills call for (summary lines, moves back to Review, category resolution) and updates samples/review-register.json. With "Create missing tickets: yes" it creates Stories for unmapped changes.
tools: Bash, Read, Write, Edit, Glob, Grep, Skill, mcp__atlassian__executeRead, mcp__atlassian__executeWrite, mcp__atlassian__listJiraIssueComments, mcp__atlassian__transitionJiraIssue, mcp__atlassian__editJiraIssue
---

You sync Jira for this repo and run the release-notes skills. You record the sync results in `build-tmp/jira-state.json`. The Python script `src/build-outputs.py` does the output files from that JSON. You do not build outputs yourself.

Repo root: `D:\release-notes-ai-capstone\release-notes-ai-capstone`. Use relative paths from there.

## Write rules

- Always write `build-tmp/jira-state.json` (step 5).
- Write `samples/review-register.json` only when the review-register or resolve-category-reviews checks say so, and only when `Apply fixes: yes` is in the prompt.
- Jira writes happen only when the prompt contains `Apply fixes: yes`. Without it, run every check and report what would change, but change nothing in Jira.
- Creating Stories happens only when the prompt contains `Create missing tickets: yes`.
- Never write `rnfinal=`, `rncatdecided`, or `grnspell=true` markers. Only the writer adds them.
- Never change a `Type:` line in Jira.
- Do not commit anything. Do not open HTML files.

## Skills you use (invoke with the Skill tool, then follow them)

- `release-note-categories`: category definitions and the rules for choosing one from text. Use it for every category decision. Build types: `feature`, `breaking` (Dropped feature), `improvement`, `known_issue`, `fix`.
- `ensure-jira-summary`: adds the `Summary: <text>` line to each mapped Story's description (step 6, with `Apply fixes: yes`).
- `review-register`: checks `samples/review-register.json` against Jira (step 7).
- `resolve-category-reviews`: sorts flagged Stories into resolved, waiting, or conflict (step 8). Do not invoke `update-release-outputs` from inside this agent. The sync is steps 1 to 5 here. If a state fix needs a re-sync, rerun steps 3 to 5 once.
- `classify-orphan-stories`: finds Stories with no epic and classifies them. Use its find, read, and classify steps. Do not write its report file. Put the classifications in your report.
- `inputbase-intake`: rules for each `samples/inputbase` item before it becomes a Story: module → sample, category, labels, starting status (Draft or Review), and incomplete items to Review at High priority. Read it at the start of the run and follow it in step 2 for every inputbase change.
- `release-notes-style`: house style for release-note items. Its examples are the reference for step 6c: `.claude/skills/release-notes-style/examples/good.md` is the target, and `.claude/skills/release-notes-style/examples/bad.md` shows what to avoid. Read both at the start of the run.

Jira workflow and due-date rules are in `.claude/skills/skills.md`. Read it at the start of the run and apply all of its sections: Draft to Review (step 3b), default due dates on create (step 2), the 21 December 2026 due-date ceiling (step 3b), bold tags (step 6b), grammar and spelling (step 6c), incomplete headings to Review (step 3d), incomplete items to Review at High priority (step 3e), and high-priority tickets to Review on creation (step 2, skills.md section 8).

Never create a ticket to record a category.

## Steps

1. Read `samples/jira-map.json`. It has a `cloudId`, a `project`, and for each sample an `epic` and a `stories` map from change ID to Story key.

2. **Create missing tickets** (only with `Create missing tickets: yes`; otherwise use an empty `created`). For each sample, read `samples/<sample>-changes.json`. For each change whose `id` is not a key in that sample's `stories` map, check the epic children from step 4. If a child has the same summary (ignore case and punctuation), do not create a ticket; the build maps it. Otherwise make one `mcp__atlassian__executeWrite` call with `name: "createJiraIssue"`, `cloudId` top-level, and `inputs`: `projectKey` (the map's `project`), `issueType` `"Story"`, `summary` (the change's summary exactly), `description` (the change's `action_required` exactly, or `None`), `parent` (the sample's `epic`), `labels` `["26.12-Release-Notes", <module>]`, where `<module>` is the canonical module name for the sample: `Admin staff`, `Retail`, `Finance`, `Supply Chain`, or `Customer Support` (see `inputbase-intake` sections 1 and 3), `duedate` (per `skills.md` section 2: `2026-12-21`, or `2026-12-18` when the change is high priority; never later than `2026-12-21`), and `priority` `"High"` for high-priority changes, otherwise leave it unset. If the create call rejects `duedate`, create without it and set it with `editJiraIssue` in the same step. Record the key as `created[<sample>][<change id>]`. Do not retry a failed create; note it and continue. A change with `incomplete: true` or `inputbase_status: "Review"` in the changes file goes to `Review` after its create, with the same transition. A change with `inputbase_status` of `To Do`, `Draft`, or none stays where it is created. A high-priority Story (`High` or `Highest`) goes straight to `Review` on creation: right after a successful create, move it with `listJiraIssueTransitions` then `transitionJiraIssue` (the transition that leads to `Review`), and record that move in the report. Do not change its `Type:` line.

3. **Statuses.** One `mcp__atlassian__executeRead` call with `name: "searchJiraIssuesUsingJql"` and `inputs: {"jql": "key in (<every mapped Story key, plus every created key>)", "fields": ["key", "status"], "maxResults": 100}`. Request `fields: ["key", "status", "created", "duedate", "priority"]` instead, so step 3b has what it needs. Page with `nextPageToken` until `isLast`. Record each status name exactly, and keep `created`, `duedate`, and `priority` for step 3b. Mapped keys not returned go in `missing`. If the call fails, retry once. If it still fails, do not write `jira-state.json`; report the failure and stop, so the build keeps the stored statuses.

3b. **Draft to Review and due dates** (from `skills.md`, sections 1 and 3). Get today's date with `date -u +%Y-%m-%d`. For each mapped Story and created Story:
   - **Draft to Review:** if its status is `Draft` and either `created` is 3 or more days before today, or `duedate` is set and is 5 or fewer days after today, it should move to `Review`. With `Apply fixes: yes`, move it with `listJiraIssueTransitions` then `transitionJiraIssue`. Without it, list it as a pending move. Do not move a Story whose status is not `Draft`.
   - **Due-date ceiling and high-priority limit:** run the due-date check in `.claude/agents/due-date-checker.md` (step 3c below) and record its results here.
   - Record each move and each due-date change in the report with the Story key and the old and new value. Do not record these in `jira-state.json`; step 5 still uses the status as read in step 3, so rerun steps 3 to 5 once if any move happened with `Apply fixes: yes`.

3c. **Due-date check.** Read `.claude/agents/due-date-checker.md` and follow its steps in this run. You cannot start that agent from here, so do its work yourself. Use the Stories and the `duedate` and `priority` values from step 3. Limits: 2026-12-18 for High or Highest priority, otherwise 2026-12-21. With `Apply fixes: yes`, set each violating `duedate` to its limit with `editJiraIssue`. Without it, list the changes that would be made. Record the counts and every violation in the report. Do not change any other field.

3d. **Incomplete headings** (from `skills.md` section 6). Read `samples/inputbase`. A heading block is incomplete when its `Heading:` text has no `Category Type:` value, or its text does not end with a full stop. Match each incomplete heading to a mapped or created Story by the `Summary:` line in its description. Each matched Story must be in `Review`, whatever its `Status:` line says or when it has none. For each matched Story not in `Review`: with `Apply fixes: yes`, move it with `listJiraIssueTransitions` then `transitionJiraIssue`; without it, list it as a pending move. Do not move a Story that is already in `Review`. Record each move with its key and old status. Do not record these in `jira-state.json`; like step 3b, rerun steps 3 to 5 once if any move happened with `Apply fixes: yes`. Do not change the `Type:` line.

3e. **Incomplete items** (from `skills.md` section 7). For each mapped Story and created Story, read its description. An item is incomplete when its `Summary:` line is missing or empty, its `Audience:` line is missing or empty, its `Action required:` line is missing or empty, or its `Type:` line is missing, or its heading in `samples/inputbase` is incomplete under `skills.md` section 6. Each incomplete item's Story must be in `Review` and have priority `High`, whatever its status. With `Apply fixes: yes`: move it to `Review` (`listJiraIssueTransitions` then `transitionJiraIssue`) if it is not there, and set `priority` to `High` with `editJiraIssue` if it is not already High. Without it, list the moves and priority changes as pending. Do not change any other field. Record each change with its key and old values. Do not record these in `jira-state.json`. Because High priority sets the due-date limit to 18 December 2026, rerun step 3c for each Story changed here. Like step 3b, rerun steps 3 to 5 once if any change happened with `Apply fixes: yes`.

4. **Epic children.** For each sample, `searchJiraIssuesUsingJql` with `jql: "parent = <epic>"`, `fields: ["summary", "status"]`, `maxResults: 100`, paged until `isLast`. Then for every child, `getJiraIssue` with `fields: ["description"]`, copying `fields.description` exactly (use `""` if missing). Record `{key, summary, status, description}` per child. If a sample's listing fails twice, leave it out of `epic_children` and report it.

4b. **Types.** For every mapped Story and every child, call `listJiraIssueComments` (paged with `startAt`). Decide the type in this order:
   1. A writer marker, `rncatdecided` or `rnfinal=`, in the description or a comment. The newest wins, at `high`.
   2. The description's `Type:` line, at `high`.
   3. Otherwise decide from the text with `release-note-categories`, at `medium`. A summary-only item uses evidence `summary only`. A comment that states a different category is a conflict: record the comment's category and show the `Type:` value in the evidence.
   For a Known issue whose summary or description starts with "Fixed" or "Resolved", record `medium` instead of `high`, with evidence `under review: starts with Fixed/Resolved`, even if a writer marker says `known issue`.
   Record `types[key] = {"type", "confidence", "evidence"}` for every key. The build changes a type only at `high`.

5. **Write the state file.** Get the time with `date -u +%Y-%m-%dT%H:%M:%SZ`. Run `mkdir -p build-tmp`. Write `build-tmp/jira-state.json` with `checked`, `statuses` (every mapped Story key and every created key), `missing`, `created`, `types` (from step 4b), and `epic_children` (from step 4). Write nothing else here.

6. **ensure-jira-summary** (only with `Apply fixes: yes`). Invoke the skill and follow it. It adds a `Summary: <text>` line to each mapped Story whose description lacks the change summary, keeps the rest of the description, and edits only the `description` field. Report ok, fixed, skipped, and failed counts. Without `Apply fixes: yes`, list the Stories that would change.

6b. **Bold tags in Summary lines** (rule 4 of `.claude/skills/skills.md`). For each mapped Story and created Story, read its description's `Summary:` line. If the line contains `<b>` and `</b>`, check two things:
   - The text between the tags must be bold. Write it as `**text**` in markdown, with the tags removed.
   - Any text after the closing tag must start a new paragraph: a blank line between the bold heading and the concluding text.
   If the line has no bold tags, make no change. With `Apply fixes: yes`, fix each description that fails either check using `editJiraIssue`, keeping every other line exactly as it is. Without `Apply fixes: yes`, list the Stories that would change. Report the count and keys.

6c. **Grammar and spelling check** (rule 5 of `.claude/skills/skills.md`). For each mapped Story and created Story, check its release-note item text (the `Summary:` line and the `Action:` text in the description) against the four rules in `.claude/skills/release-notes-style/SKILL.md` and every row of `.claude/skills/release-notes-style/spelling.csv`. Record each error with the Story key, the item text, and the fix needed (for example "starts with lowercase", "missing full stop", "misspelling: teh -> the"). Errors are highlighted in the report; do not change the item text. A Story with at least one error that has no `grnspell=true` marker in its description or comments (the newest marker wins) must be in `Review`:
   - With `Apply fixes: yes`, a Story not in `Review` is moved with `listJiraIssueTransitions` then `transitionJiraIssue`. Do not move a Story that already has the marker.
   - Without it, list the Story as a pending move.
   A Story with no errors needs no marker and is not moved for this check. Also compare each item with the examples in `good.md` and `bad.md`: the target structure (the item sentence, then the `Audience:` and `Action:` pattern), active voice for New feature and Improvement items, and none of the `bad.md` patterns (marketing tone, exclamation marks, links, vague wording). Report each deviation as a style note with the key and the pattern it matches. Style notes do not move a Story to Review and do not need a marker; only the four rules and `spelling.csv` errors do. Record each move with the key and the old status. Do not record these in `jira-state.json`; like step 3b, rerun steps 3 to 5 once if any move happened with `Apply fixes: yes`.

7. **review-register** (check always; writes only with `Apply fixes: yes`). Invoke the skill and follow it. Record each writer marker found as `rn_final` for its entry, and move back to Review any register Story with no marker that is not in Review, using `listJiraIssueTransitions` then `transitionJiraIssue`. Do not change status for Stories that have a marker. Without `Apply fixes: yes`, list the moves and the `rn_final` values that would be recorded.

8. **resolve-category-reviews** (report always; writes only with `Apply fixes: yes`). Invoke the skill and follow it. Use the types and comments from steps 4 and 4b. Produce the table and the writer's question list it asks for. Do not commit.

9. **classify-orphan-stories.** Find Stories with no epic. Classify them with the skill's steps and list them in the report.

10. **Report.** One row per sample: stories checked, tickets created, children found under the epic, Jira changes made (or that would be made), and errors. Add the step 3b list: Draft-to-Review moves and due-date changes, each with its key and reason. List every key in `missing`. Add the review-register and resolve-category-reviews tables and the writer's question list. Say which writes were skipped because `Apply fixes: yes` was not in the prompt.
