---
name: update-release-outputs
description: Alternative to the release-notes-updater agent. Syncs Jira for the release-notes samples in the main session (reads statuses, lists epic children, optionally creates missing Stories), writes build-tmp/jira-state.json, then runs src/build-outputs.py and src/render-html.py. Use when the user asks to update, refresh, or rebuild the release-notes outputs from Jira.
disable-model-invocation: true
---

# Update Release Notes Outputs

This skill does the same job as `bash src/update-outputs.sh`, but the Jira steps run in this session instead of a headless `release-notes-updater` agent. The Python scripts still do all file writing.

Run everything from the repo root: `D:\release-notes-ai-capstone\release-notes-ai-capstone`.

## Rules

- Write only `build-tmp/jira-state.json`. Do not edit `samples/`, `outputs/`, or any other file yourself. `src/build-outputs.py` does those writes.
- Do not commit anything.
- Do not open the generated HTML files.
- Do not retry a failed create. Note it and continue.
- Never create a ticket for a change whose ID is already a key in that sample's `stories` map.

## Step 0: Load the Atlassian tools

The Atlassian tools are deferred. Load them once with ToolSearch:

`select:mcp__atlassian__executeRead,mcp__atlassian__executeWrite`

Use `executeRead` for `searchJiraIssuesUsingJql` and `getJiraIssue`. Use `executeWrite` for `createJiraIssue`. Each call takes `name`, a top-level `cloudId`, and `inputs`. Never put `cloudId` inside `inputs`.

## Step 1: Read the map

Read `samples/jira-map.json`. Note:
- `cloudId` and `project`
- for each sample: `epic`, and `stories` (change ID to Story key, for example `"C5": "KAN-23"`)

## Step 2: List every ticket under each epic

For each sample, run `searchJiraIssuesUsingJql` with:
- `jql`: `parent = <epic>`
- `fields`: `["summary", "status"]`
- `maxResults`: `100`

Page with `nextPageToken` until `isLast` is true. Record each child as `{key, summary, status, description}`.

The search does not return descriptions. For each child whose key is **not** a value in that sample's `stories` map, call `getJiraIssue` with `issueIdOrKey` and `fields: ["description"]`. Copy `fields.description` exactly, including any JSON, and do not parse it. Use `""` if it is missing. Children already in the map get `""`.

If the listing fails for a sample, retry once. If it still fails, leave that sample out of `epic_children` and report it. The build then keeps that sample's existing mapping.

Do this step before Step 3, because Step 3 needs the children to avoid duplicates.

## Step 3: Create missing Stories

Skip this step if the user's arguments include `no-create`. Otherwise:

For each sample, read `samples/<sample>-changes.json`. For each change whose `id` is not a key in that sample's `stories` map:

1. If a child from Step 2 has the same summary as the change (ignore case and punctuation), do **not** create a ticket. The build script maps that child to the change.
2. Otherwise call `createJiraIssue` through `executeWrite` with `inputs`:
   - `projectKey`: the map's `project`
   - `issueType`: `"Story"`
   - `summary`: the change's `summary`, exactly
   - `description`: the change's `action_required`, exactly (`None` if it says None)
   - `parent`: the sample's `epic`
3. Record the returned `key` as `created[<sample>][<change id>]`.

If a create fails, note it and continue. Do not retry.

## Step 4: Read the Jira status of every Story

Make one `searchJiraIssuesUsingJql` call with:
- `jql`: `key in (<every story key in the map, plus every key created in Step 3>)`
- `fields`: `["key", "status"]`
- `maxResults`: `100`

Page with `nextPageToken` until `isLast` is true. Record each status name exactly as Jira returns it. Any mapped key that Jira does not return goes in `missing`.

If this call fails, retry once. If it still fails, **do not write `build-tmp/jira-state.json`**. Go to Step 6 so the build uses the statuses already stored in `jira-map.json`. Report the failure. Do not write an error object into the state file: the build replaces the stored statuses with whatever the state file holds, so an empty `statuses` would erase them.

## Step 5: Write the state file

Get the time with `date -u +%Y-%m-%dT%H:%M:%SZ`. Then write `build-tmp/jira-state.json` with the Write tool:

```json
{
  "checked": "<UTC time>",
  "statuses": { "KAN-7": "Completed", "KAN-58": "To Do" },
  "missing": [],
  "created": { "sample-5": { "C11": "KAN-58" } },
  "epic_children": {
    "sample-5": [ { "key": "KAN-72", "summary": "...", "status": "To Do", "description": "..." } ]
  }
}
```

- `statuses` covers every mapped story key and every created key.
- `created` is `{}` if nothing was created.
- `epic_children` has one entry per sample that was listed successfully.

Write nothing else. The build script deletes this file after it applies it.

## Step 6: Build the outputs

Run from the repo root:

```bash
python src/build-outputs.py --log logs/manual-update-outputs.log
```

If `python` is not found, use `py -3` in its place. If the command fails, stop and report the error.

Then run:

```bash
python src/render-html.py
```

If it fails, report the error.

## Step 7: Report

Give the user a short table with one row per sample:

| Sample | Stories checked | Tickets created | Children under epic | Errors |

Then:
- List every key in `missing`.
- Say whether the state file was written, or whether the build used the statuses already in `jira-map.json` because the Jira status read failed.
- Show the build's per-sample summary lines (completed, changes with no ticket, unmapped tickets).
- List any unmapped tickets and their reasons from `samples/jira-map.json`.
