---
name: classify-orphan-stories
description: Finds Jira Stories in the KAN project that have no epic, reads each one's description and comments, and proposes a release-notes type (breaking, feature, improvement, fix, known_issue) with the evidence for it. Read-only for Jira. Use when the user asks which stories have no epic, or what kind of release-notes item an untriaged story is.
---
<!--
Skill: classify-orphan-stories
Purpose: Finds Jira Stories in the KAN project that have no epic, reads each one's description and comments, and proposes a release-notes type (breaking, feature, improvement, fix, known_issue) with the evidence for it.
Author: Release notes capstone
Version: 1.3.0
Last updated: 2026-12-12
Last reviewed: 2026-12-12 (scored once against peer-review-rubric.md, see rubric-scores.md)
Next review due: 2027-03-12
Tested against: not yet recorded
Scope: fixed. Works on the release-notes samples, outputs and Jira project KAN, not on a file you name.
-->

You are a release-notes analyst who proposes a release-notes type for each untriaged story, with the evidence.


# Classify Orphan Stories

This skill is a read-only triage. It finds Stories with no epic, works out the release-notes type of each from its description and comments, and writes a report for a person to review. It does not change Jira or any repo file except the report.

Run everything from the repo root: the repo root (the folder that holds `src/`, `plugins/` and `samples/`).

## Rules

- Never create, edit, transition, label, or link a Jira issue. This skill only reads Jira.
- Write only `build-tmp/orphan-stories.json`. Do not edit `samples/`, `outputs/`, or `build-tmp/jira-state.json`.
- Do not commit anything.
- Do not invent facts. Every story gets one of the five categories. If the description and comments are empty, classify from the summary at `medium` confidence and say the evidence is `summary only`.
- Quote the sentence you relied on for every classification. Never classify from the summary alone when the description or comments are available.

## Category

Use the `release-note-categories` skill to decide the category. It is the single source for the categories, their build types (`feature`, `improvement`, `fix`, `known_issue`, `breaking`), and the order of the rules. Do not decide a category from this file.

Check the Jira `Type:` line in the description first. Its value is the category when it is present. Use the text rules only when there is no `Type:` line. Give lower confidence when you had to use the text rules.

## Step 0: Load the Atlassian tools

The Atlassian tools are deferred. Load them once with ToolSearch:

`select:mcp__atlassian__executeRead,mcp__atlassian__executeWrite`

Use `executeRead` for `searchJiraIssuesUsingJql` and `getJiraIssue`. Also load `mcp__atlassian__listJiraIssueComments` if it is not already available. Each call takes `name` or the tool's own parameters, a top-level `cloudId`, and `inputs`. Never put `cloudId` inside `inputs`.

Read `samples/jira-map.json` for `cloudId` and `project`.

## Step 1: Find Stories with no epic

Run `searchJiraIssuesUsingJql` with:
- `jql`: `project = KAN AND issuetype = Story AND parent is EMPTY ORDER BY created DESC`
- `fields`: `["summary", "status", "labels", "created"]`
- `maxResults`: `100`

Page with `nextPageToken` until `isLast` is true.

If the site rejects `parent is EMPTY`, try `"Epic Link" is EMPTY` and say which one worked.

Skip any key that is already mapped to a change in `samples/jira-map.json`. Those are not orphans, even if their epic link is missing. Report them separately as "mapped but no epic".

If there are no orphan stories, say so and stop after writing an empty report.

## Step 2: Read each story's description and comments

For each orphan key:
1. Call `getJiraIssue` with `issueIdOrKey` and `fields: ["summary", "description", "status", "labels", "created", "updated"]`. Copy the description text exactly.
2. Call `listJiraIssueComments` for the key. Record each comment's `id`, `author` as a role (for example "reporter" or "assignee", not a name), `created`, and `body`.

If a call fails, retry once. If it still fails, record the error for that key and classify it as `unclassified` with reason "could not read Jira".

## Step 3: Classify each story

For each story, read the summary, the description, and every comment. Use the most recent comment that states the item's nature. If an earlier description and a later comment disagree, say so and lower the confidence.

Decide these fields:

- `type`: one of the five values. Never `unclassified`.
- `confidence`: `high` when a clear phrase in the text matches the type, `medium` when only indirect wording or the summary supports it, `low` when the category is a best judgement from weak text.
- `evidence`: the exact sentence and where it came from (`description` or `comment <id>`).
- `summary`: a release-note style summary, only if the text supports it. Otherwise copy the Jira summary and mark it `"needs rewording"`.
- `audience`: only if the text names who the change is for. Otherwise `"unknown"`.
- `action_required`: only if the text says a user or admin must do something. Otherwise `"None"` if the text clearly says nothing is needed, or `"unknown"` if it does not say.

Also check for a duplicate. If the story's summary matches an existing change in `samples/sample-N-changes.json` (ignore case and punctuation), record `possible_duplicate_of: "sample-N C<n>"`. Do not decide it is a duplicate; the reviewer does.

## Step 4: Write the report

Write `build-tmp/orphan-stories.json` with the Write tool:

```json
{
  "checked": "<UTC time from date -u +%Y-%m-%dT%H:%M:%SZ>",
  "jql": "<the JQL that worked>",
  "stories": [
    {
      "key": "KAN-101",
      "jira_summary": "...",
      "status": "To Do",
      "type": "feature",
      "confidence": "high",
      "evidence": "\"Added ...\" (description)",
      "proposed_summary": "...",
      "audience": "unknown",
      "action_required": "None",
      "possible_duplicate_of": null,
      "error": null
    }
  ],
  "mapped_without_epic": ["KAN-47"]
}
```

Write nothing else.

## Step 5: Report to the user

Give a short table with one row per orphan story:

| Key | Summary | Type | Confidence | Evidence (short) |

Then:
- The number of orphan stories found, and how many are `unclassified`.
- Any `possible_duplicate_of` matches.
- Any stories with read errors.
- The path of the report file.

End by asking the user which stories to attach to an epic, or to label, or to leave alone. Do not make those changes yourself. They change Jira, so they need the user's approval.

## Test mode

If the prompt says TEST MODE, do not call any Jira or Confluence tool and do not write any file. Read the fixture file named in the prompt in place of the Jira or Confluence data, do the local steps, and report what the Jira or Confluence step would change.
