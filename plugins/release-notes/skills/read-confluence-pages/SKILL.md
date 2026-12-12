---
name: read-confluence-pages
argument-hint: <page URL or ID>
description: Reads Confluence pages from the Ravi Chandran Iyer Atlassian site, such as the release-note items page (space ReleaseNot, page 1310956, "2612rnitems"). Uses the Atlassian MCP tools to read a page by ID or URL in markdown, and returns its module sections and release-note items. Use when a run needs the content of a Confluence page, or when the user gives a /wiki/ URL to read.
---
<!--
Skill: read-confluence-pages
Purpose: Reads Confluence pages from the Ravi Chandran Iyer Atlassian site, such as the release-note items page (space ReleaseNot, page 1310956, "2612rnitems").
Author: Release notes capstone
Version: 1.3.0
Last updated: 2026-12-12
Last reviewed: 2026-12-12 (scored once against peer-review-rubric.md, see rubric-scores.md)
Next review due: 2027-03-12
Tested against: not yet recorded
-->


# Read Confluence Pages

Use this skill to read a Confluence page for the release-notes pipeline. It only reads. It does not edit the page or write to Jira.

## Site and page

- Site: `https://ravi-chandran-iyer.atlassian.net`
- cloudId: `ed5d6f55-7292-4ebf-bd5e-f910d4fefe95`
- Space key: `ReleaseNot` (space ID `1310725`)
- Release-note items page: `https://ravi-chandran-iyer.atlassian.net/wiki/spaces/ReleaseNot/pages/1310956/2612rnitems`, page ID `1310956`, title `2612rnitems`

## How to read a page

1. Get the page ID from the URL: the number after `/pages/`. For the page above it is `1310956`.
2. Call `mcp__atlassian__getConfluenceContent` with:
   - `cloudId`: the cloudId above, or the site hostname
   - `contentId`: the page ID (a string, such as `"1310956"`)
   - `detail`: `"full"`
   - `content_format`: `"markdown"`

   Do not pass the URL as `contentUrl` if you also have the ID. Use only one of `contentId` or `contentUrl`.
3. The body is in `body.value`. Read the title and `metadata.version` too, so the report can say which version was read.
4. For a long page, call with `detail: "outline"` first to see the heading tree, then read the sections you need.
5. If the page is an `/wiki/access-link/` or `/wiki/external/` URL, call `resolveConfluenceAccessLink` first and reuse its `access_link` on every later call.

If the first call fails with a missing-argument error, check that you passed `contentId` or `contentUrl`. Retry once with the corrected input. If it still fails, report the error and stop. Do not guess page IDs.

## Reading the release-note items page

The page is organised as:

- `## <Module>` headings: `Admin Staff`, `Retail`, `Finance`, `Supply Chain Management (SCM)`, `Customer Support`
- `### What's New`, `### Enhancements`, `### Bug Fixes`, `### Known Issues` under each module
- One item per `####` heading (or a bold `**Title:**` line for bug fixes and known issues), followed by the description
- Audience and action in parentheses at the end: `(**Audience:** ... | **Action:** ...)`. `**Action:** None.` means no action is needed.
- A known issue may carry `**Workaround:**` text after the description.

Map each item to the fields the pipeline uses:

| Page field | Pipeline field |
|---|---|
| Module heading | module (see `inputbase-intake` section 1 for the sample mapping) |
| Section heading | category: What's New → New feature, Enhancements → Improvement, Bug Fixes → Fixed issue, Known Issues → Known issue |
| Item heading or bold title | Summary (heading) |
| Description | Summary line (full text, with a final full stop) |
| Audience | `Audience:` line |
| Action | `Action required:` line |

Apply `release-note-categories` if the page's section does not settle the category. Apply `inputbase-intake` before any item becomes a Jira Story. An item with a missing Audience, Action, or summary is incomplete and goes to Review at High priority (`jira-rules.md` section 7).

## Output

Return the page title, version number, and each item as a list with: module, category, heading, summary text, audience, action, and any workaround. Note any item that could not be parsed, with the reason. Do not write files unless the calling task asks for them.

## Related

- `inputbase-intake`: rules for turning page items into inputbase items and Jira Stories
- `release-note-categories`: category rules
- `release-notes-updater` agent: runs the Jira sync that the items feed into

## Test mode

If the prompt says TEST MODE, do not call any Jira or Confluence tool and do not write any file. Read the fixture file named in the prompt in place of the Jira or Confluence data, do the local steps, and report what the Jira or Confluence step would change.
