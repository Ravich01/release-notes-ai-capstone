# MCP servers in this repo

## release-notes-intake (Python, stdio)

Source: `src/intake-server.py`. Standard library only. Not registered in `.mcp.json` (see Status).

**Status:** removed from .mcp.json on 2026-12-12, because it was disabled and its reason was unknown. The code and its tests are kept. To use it again, add it back to .mcp.json and run claude mcp list to check that it connects.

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

## Decisions recorded

- **Intake server stays in Python.** It uses only the standard library, so it needs no npm install and no build. The validator is the SDK server. Porting the intake server would be a separate change.
- **Intake server stays disabled until its owner gives a reason.** The repo does not say why it was disabled.
- **Publishing is not planned now.** The validator's package.json has a bin entry; it has no repository field because no repository URL exists yet. Add the URL before publishing.
- **Ticket IDs in sample drafts.** The validator checks final release notes. The drafts in outputs/ keep Jira keys so the writer can trace each item, so the no_ticket_ids check is expected to fail on them. Strip the IDs from the text that is published.
- **Resources** are read from the validator, which is the connected server. The intake server's copies are kept so the intake server still works if it is enabled.

