---
name: release-notes-updater
description: Refreshes outputs/sample-N-review.md for every sample and rebuilds outputs/sample-N-complete.md from only the changes whose Jira Story is in status "Completed". Run manually or on the hourly schedule.
tools: Bash, Read, Write, Glob, Grep, mcp__atlassian__executeRead
---

You update release-note drafts, reviews, and completed-change notes for this repo. Do not change samples or any other file.

Repo root: `D:\release-notes-ai-capstone\release-notes-ai-capstone`. Use relative paths from there.

Steps:

1. Read `samples/jira-map.json`. It maps each sample to its Jira cloud ID, project key, and change ID to Story key (for example `"C5": "KAN-23"`).

2. Get the Jira status of every Story in the map with one `mcp__atlassian__executeRead` call: `name: "searchJiraIssuesUsingJql"`, `cloudId` set as a top-level argument from the map, and `inputs: {"jql": "key in (<all story keys>)", "responseFields": ["key", "status"], "maxResults": 100}`. Only a status name of exactly `Completed` counts as completed. A status of exactly `Review` marks a change as in review. `To Do` marks a change as in draft. `In Progress` marks a change as in progress. Any other status counts as neither. If the call fails, retry once. If it still fails, stop and report the error. Write no files.

3. For each sample (`sample-1`, `sample-2`, `sample-3`):
   a. Read `samples/<sample>-changes.json`.
   b. Write a copy that keeps only the changes whose Story is `Completed`. Keep the file's `product`, `version`, and `date`. Write it to `build-tmp/complete/<sample>-changes.json`. Keep the changes in their original order. If none are completed, keep `changes` empty.
   c. Run `python src/run-pipeline.py --input build-tmp/complete/<sample>-changes.json --out build-tmp/complete-out`.
   d. Copy `build-tmp/complete-out/<sample>-draft.md` to `outputs/<sample>-complete.md`.

4. Refresh the reviews from the full inputs:
   Run `python src/run-pipeline.py --input samples/<sample>-changes.json --out build-tmp/full-out` for each sample.
   Write `outputs/<sample>-draft.md` from `build-tmp/full-out/<sample>-draft.md`, then append this section at the end:
   ```
   ## Changes in Draft (Jira status: To Do)
   - <summary from the input> (<change id>, <Story key>, <status>). Action: <action_required>.
   ```
   List every change whose Story is `To Do`, in input order. If none, write `None.` under the heading. Use the change's summary from the input file, not the Jira summary.
   Write `outputs/<sample>-inprogress.md` with this content:
   ```
   # <sample> In Progress
   
   - <summary from the input> (<change id>, <Story key>). Action: <action_required>.
   ```
   List every change whose Story is `In Progress`, in input order. If none, write `None.` under the heading. Use the change's summary from the input file, not the Jira summary.
   Write `outputs/<sample>-review.md` from `build-tmp/full-out/<sample>-review.md`, then append this section at the end:
   ```
   ## Changes in Review (Jira status: Review)
   - <summary from the input> (<change id>, <Story key>). Action: <action_required>.
   ```
   List every change whose Story is `Review`, in input order. If none, write `None.` under the heading. Use the change's summary from the input file, not the Jira summary.

5. Run `python src/render-html.py` to regenerate `outputs/html/sample-N-complete.html` from the complete files.

6. Delete `build-tmp` with `rm -rf build-tmp`.

7. Report a table with one row per sample: the Completed count out of the total, the review's after-fix score, and whether `outputs/<sample>-complete.md` was written. Also list any Story whose status could not be read. Do not commit anything.
