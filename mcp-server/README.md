# MCP servers in this repo

## release-notes-intake (Python, stdio)

Source: `src/intake-server.py`. Standard library only. Registered in `.mcp.json`.

**Status:** disabled, recorded 2026-12-12. The reason is unknown: the repo does not say why it was disabled. The owner should confirm before enabling. It is listed under `disabledMcpjsonServers` in `.claude/settings.local.json`. To enable it, move the name to `enabledMcpjsonServers` and run `claude mcp list` to check that it shows as connected.

### Tools

| Tool | What it does |
|---|---|
| `list_modules` | Lists the modules and their Jira epic keys. |
| `add_changes` | Adds changes to `samples/<sample>-changes.json`. Each change needs a `summary`. |

### Resources (read-only)

| URI | File |
|---|---|
| `release-notes://terminology` | `plugins/release-notes/skills/terminology-guard/terms.csv` |
| `release-notes://spelling` | `plugins/release-notes/skills/release-notes-style/spelling.csv` |
| `release-notes://jira-rules` | `plugins/release-notes/rules/jira-rules.md` |
| `release-notes://checklist` | `plugins/release-notes/skills/release-notes-checklist/SKILL.md` |

### Run the tests

From the repo root:

```
python -I -m unittest discover -s tests -p "test_intake_server.py" -v
```

### Check the server by hand

From the repo root, send one line per message on stdin:

```
{"jsonrpc":"2.0","id":1,"method":"resources/list"}
```

## release-notes-validator (TypeScript, stdio)

Source: `validator/src/`. Built with the MCP SDK. Registered in `.mcp.json`.

Build: `cd mcp-server/validator && npm install && npm run build`. Start: `node mcp-server/validator/dist/index.js` (Claude starts it from `.mcp.json`).

### Tools

| Tool | Input | What it does |
|---|---|---|
| `validate_release_note` | `draftPath`, `termsPath`, `hasBreaking` | Runs the deterministic checklist and returns a score out of 100 and each check. |
| `terminology_check` | `draftPath`, `termsPath` | Lists the banned terms found in the draft and the approved replacement for each. |

The reviewer agent uses both tools. The checks mirror `release-notes-checklist`; if you change one, change the other.

## Check a server by hand

```
claude mcp list
claude mcp get release-notes-validator
```

## Paths

`.mcp.json` gives the server paths relative to the repo root, so `claude` must start from the repo root.
