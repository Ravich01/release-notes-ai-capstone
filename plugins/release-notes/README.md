# release-notes plugin

The release-notes pipeline for the Northwind 26.12 capstone. It keeps Jira release-notes Stories in step with the sample changes files and rebuilds the release-note outputs.

## What it contains

- **Agents** (`agents/`): `release-notes-updater` runs the Jira sync; `due-date-checker`, `reviewer`, `drafter`, `extractor`, `fixer` and `category-review-router` do single jobs in it.
- **Skills** (`skills/`): the house style, terminology, categories, intake rules, and the SME feedback PDF update.
- **Commands** (`commands/`): `/release-notes:update-outputs`, `/release-notes:update-existing`, `/release-notes:smefeed <pdf-name>`.
- **Hook** (`hooks/`): blocks a Jira write whose due date is later than the rules allow.
- **Review and contribution**: `peer-review-rubric.md` (peer-review scoring) and `CONTRIBUTING.md`.
- **Rules** (`rules/jira-rules.md`): the one copy of the Jira rules, including the due-date limits.

## Requirements beyond the plugin

The plugin is not self-contained. Its commands and scripts read the repo's own files: `src/update-outputs.sh`, `samples/`, `build-tmp/` and `outputs/`. Install it only in a clone of this repo, where those files exist.

The plugin's `.mcp.json` connects the Atlassian server. The `release-notes-validator` server is registered only in the repo-root `.mcp.json`, because its build lives in `mcp-server/validator/`. Start Claude Code from the repo root so that server connects.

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

## If Jira is unreachable

- If the connection fails before the sync starts, nothing is written to Jira. If it fails partway through, changes already made stay in Jira, so check those tickets. The sync agent is expected to write no state file in this case, but the script does not enforce it.
- The build still runs. `src/update-outputs.sh` rebuilds the outputs from the statuses stored in `samples/jira-map.json` (the last successful sync), and reports that the sync failed.
- The hourly run (`src/run-hourly.sh`) uses the same rule and writes to its log.
- Run `/release-notes:update-existing` or `/release-notes:update-outputs` again when the connection is back.

## Setup

Run the commands from the repo root, the folder that holds `src/`, `plugins/` and `samples/`. The Jira steps need the Atlassian MCP server to be connected. The Python scripts need Python 3 on the PATH. The `.sh` scripts (`src/update-outputs.sh`, `src/run-hourly.sh`) need Git Bash on Windows; they are not ported to PowerShell, so the logic is in one place.
