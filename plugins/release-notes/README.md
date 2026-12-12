# release-notes plugin

The release-notes pipeline for the Northwind 26.12 capstone. It keeps Jira release-notes Stories in step with the sample changes files and rebuilds the release-note outputs.

## What it contains

- **Agents** (`agents/`): `release-notes-updater` runs the Jira sync; `due-date-checker`, `reviewer`, `drafter`, `extractor`, `fixer` and `category-review-router` do single jobs in it.
- **Skills** (`skills/`): the house style, terminology, categories, intake rules, and the SME feedback PDF update.
- **Commands** (`commands/`): `/release-notes:update-outputs`, `/release-notes:update-existing`, `/release-notes:smefeed <pdf-name>`.
- **Hook** (`hooks/`): blocks a Jira write whose due date is later than the rules allow.
- **Review and contribution**: `rubric.md` (peer-review scoring) and `CONTRIBUTING.md`.
- **Rules** (`rules/jira-rules.md`): the one copy of the Jira rules, including the due-date limits.

## Install from a local copy

In Claude Code, add the marketplace from the folder that holds `.claude-plugin/marketplace.json`, then install the plugin:

```
/plugin marketplace add <path-to-the-repo-root>
/plugin install release-notes@release-notes
```

## Check the Atlassian server first

```
claude mcp list
claude mcp get atlassian
```

If `atlassian` does not show as connected, the Jira steps will stop. Check the URL in `.mcp.json` against the current Atlassian documentation, then retry.

**Retry steps for the Atlassian connection**

1. Run `claude mcp list`. Wait for `atlassian: ... ✔ Connected`.
2. If it does not connect, wait a minute and run it again. The connection failed once because the host did not resolve, and a later check connected.
3. If it still fails, run `claude mcp get atlassian` and compare the URL with the current Atlassian documentation. Update `.mcp.json` only if the URL has moved.
4. Do not run `/release-notes:update-outputs` until it is connected. An unconnected run stops and writes no state, so the outputs keep the statuses from the last successful sync.

## Setup

Run the commands from the repo root, the folder that holds `src/`, `plugins/` and `samples/`. The Jira steps need the Atlassian MCP server to be connected. The Python scripts need Python 3 on the PATH.
