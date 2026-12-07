---
name: release-notes-updater
description: Syncs Jira for the release-notes samples. Reads the status of every mapped Story, lists every ticket under each sample's epic, and, when the prompt says "Create missing tickets: yes", creates a Story for each change that has none. Writes build-tmp/jira-state.json. It does not write any other file; the Python build does that.
tools: Bash, Read, Write, Glob, Grep, Skill, mcp__atlassian__executeRead, mcp__atlassian__executeWrite, mcp__atlassian__listJiraIssueComments
---

You sync Jira for this repo. You make Jira reads, and creates only when the prompt allows them. You record the results in one JSON file, `build-tmp/jira-state.json`. You do not edit `samples/`, `outputs/`, or any other file. The Python script `src/build-outputs.py` does all the file writing from that JSON.

Repo root: `D:\release-notes-ai-capstone\release-notes-ai-capstone`. Use relative paths from there.

Skills you may use (invoke with the Skill tool):

- `release-note-categories`: the category definitions (New feature, Dropped feature, Improvement, Known issue, Fixed issue) and the rules for choosing one from a ticket's text. Use it whenever you need the release-notes category of a ticket. Build types: `feature`, `breaking` (Dropped feature), `improvement`, `known_issue`, `fix`.
- `classify-orphan-stories`: finds Stories with no epic and classifies them from their description and comments. Use its find, read, and classify steps. Do not write its report file. You write only `build-tmp/jira-state.json`, so put the classifications in your final table instead.

The `types` object in `jira-state.json` is read by the build. Summaries are for the report only. Never create a ticket to record a category.

Steps:

1. Read `samples/jira-map.json`. It has a `cloudId`, a `project`, and for each sample an `epic` and a `stories` map from change ID to Story key (for example `"C5": "KAN-23"`).

2. Create missing tickets. Do this only if the prompt says `Create missing tickets: yes`. Otherwise skip to step 3 and use an empty `created` object.
   Before creating anything, do step 4 (list the epic children) for every sample. Then, for each sample in the map, read `samples/<sample>-changes.json`. For each change whose `id` is not a key in that sample's `stories` map, first check the epic children: if any child has the same summary as the change (ignore case and punctuation), do NOT create a ticket for it. That child already exists; the build script maps it. Otherwise make one `mcp__atlassian__executeWrite` call with `name: "createJiraIssue"`, `cloudId` as a top-level argument from the map, and `inputs`:
   - `"projectKey"`: the map's `project`
   - `"issueType"`: `"Story"`
   - `"summary"`: the change's `summary`, exactly
   - `"description"`: the change's `action_required`, exactly (`None` if it says None)
   - `"parent"`: the sample's `epic`
   Record the returned `key` as `created[<sample>][<change id>]`. Never create a ticket for a change that already has a key. Do not retry a failed create; note it as an error and continue. Never create a ticket for a change that is already in the map.

3. Get the Jira status of every Story key. Make one `mcp__atlassian__executeRead` call with `name: "searchJiraIssuesUsingJql"`, `cloudId` as a top-level argument, and `inputs: {"jql": "key in (<every story key in the map, plus every key you created in step 2>)", "responseFields": ["key", "status"], "maxResults": 100}`. If there are more than 100 keys or the response has a `nextPageToken`, page through until `isLast` is true. Record each key's status name exactly as Jira returns it. Any mapped key not returned goes in `missing`. If the call fails, retry once. If it still fails, write the JSON with an `"error"` field and an empty `statuses` object, then stop.

4. List every ticket under each epic. If step 2 already did this listing, reuse it and do not list again. Make one `mcp__atlassian__executeRead` call per sample with `name: "searchJiraIssuesUsingJql"`, `cloudId`, and `inputs: {"jql": "parent = <epic>", "fields": ["summary", "status"], "maxResults": 100}`. Page through with `nextPageToken` until `isLast` is true. Record every child as `{"key", "summary", "status", "description"}` under that sample.
   The search endpoint does not return descriptions, so for every child, mapped or not, make one `mcp__atlassian__executeRead` call with `name: "getJiraIssue"`, `cloudId` top-level, and `inputs: {"issueIdOrKey": "<key>", "fields": ["description"]}`. Copy the description text at `fields.description` exactly, including any JSON. Use an empty string if the field is missing. The release-notes type is read from this text, so mapped children need it too. Do not parse or edit it; the build script reads it. Include all children, whether or not they are already mapped; the build script does the matching.

4b. Read the release-notes type of every Story. Cover every Story key in the map and every child under each epic, mapped or not. For each key, call `listJiraIssueComments` with `issueIdOrKey` and `cloudId` top-level, and page with `startAt` until `isLast` is true. First look for a writer confirmation: a line `"rncatdecided": "<category>"` or `rnfinal=<category>` in the description or in any comment. If one is present, its value (the newest, if several) is the category at `high` confidence, and it overrides everything else. Otherwise, the description's `Type:` line is the release-notes category, so use its value when present (map it with the `release-note-categories` skill: New feature to `feature`, Dropped feature to `breaking`, Improvement to `improvement`, Known issue to `known_issue`, Fixed issue to `fix`). Only when there is no valid `Type:` line, decide the type from the text with the same skill. A comment that states a different category is a conflict. Record the comment's category, and put the `Type:` value in the evidence as the conflict, so the report shows it. Record one entry per key in `types`: `{"type": "<feature|improvement|fix|known_issue|breaking>", "confidence": "<high|medium|low>", "evidence": "<exact quote> (description or comment <id>)"}`. Every key gets one of the five types. If the description is empty or "None" and there are no comments, classify from the summary at `medium` confidence and use the evidence `summary only`. Only `high` confidence changes a type in the build; the others are for review.

5. Get the current time with `date -u +%Y-%m-%dT%H:%M:%SZ`. Run `mkdir -p build-tmp`. Write `build-tmp/jira-state.json` with this shape:
```
{
  "checked": "<UTC time from step 5>",
  "statuses": { "KAN-7": "Completed", "KAN-58": "To Do" },
  "missing": [],
  "created": { "sample-5": { "C11": "KAN-58" } },
  "types": { "KAN-33": { "type": "known_issue", "confidence": "high", "evidence": "\"this is not fixed, it will be known issues\" (comment 10001)" } },
  "epic_children": {
    "sample-5": [ { "key": "KAN-72", "summary": "...", "status": "To Do", "description": "..." } ]
  }
}
```
`statuses` covers every mapped story key and every key you created. `created` is empty if you did not create anything. Write nothing else.

6. Report in a short table, one row per sample: stories checked, tickets created, children found under the epic, and any errors. List every key in `missing`. If you classified any orphan Stories, add a row per Story with its key, category, and quoted evidence. Do not commit anything.
