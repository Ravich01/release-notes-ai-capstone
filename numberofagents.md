# Number of agents, MCP servers, hooks, guardrails and RAG sources

Counted from the files in this repo on 2026-12-13.

## Summary

| Item | Count |
|---|---|
| Agents (subagents) | 7 |
| Skills | 23 |
| Slash commands | 6 |
| MCP servers configured | 2 (project) |
| MCP servers in the plugin | 1 |
| Hooks configured | 2 (1 PostToolUse, 1 PreToolUse) |
| Guardrails | 4 (3 monitor checks, 1 blocking hook) |
| RAG sources (`rag/*.md`) | 5 |
| RAG index chunks (`rag/index.json`) | 40 |

## Agents (7)

Located in `plugins/release-notes/agents/`.

1. `category-review-router`: checks each Story's release-notes category and moves conflicts to Review.
2. `drafter`: writes the release-note draft.
3. `due-date-checker`: checks Jira due dates against `jira-rules.md`.
4. `extractor`: removes duplicates and classifies raw changes.
5. `fixer`: applies reviewer fixes without adding facts.
6. `reviewer`: scores drafts against the checklist.
7. `release-notes-updater`: syncs Jira and writes `build-tmp/jira-state.json`.

## Skills (23)

Located in `plugins/release-notes/skills/`, one folder each.

1. `classify-orphan-stories`
2. `customize`
3. `ensure-jira-summary`
4. `excluded-tickets`
5. `inputbase-intake`
6. `jira-ticket-heading`
7. `pdf-cleanup`
8. `rag-search-sme-feedback`
9. `read-confluence-pages`
10. `release-note-categories`
11. `release-notes-checklist`
12. `release-notes-style`
13. `resolve-category-reviews`
14. `review-register`
15. `smefeed-comments`
16. `smefeed-confluence-comments`
17. `smefeed-findings`
18. `smefeed-highlights`
19. `smefeed-jira-comments`
20. `smefeed-pdf-comments`
21. `smefeed-pdf-update`
22. `terminology-guard`
23. `update-release-outputs` (a pointer skill to the one Jira sync)

## Slash commands (6)

Located in `plugins/release-notes/commands/`.

1. `update-outputs`
2. `update-existing`
3. `smefeed`
4. `smefeed-comments`
5. `smefeed-confluence`
6. `smefeed-confluence-comment`

## MCP servers

### Project (`.mcp.json`): 2 servers

1. `atlassian`: remote HTTP server at `https://mcp.atlassian.com/v2/mcp`.
2. `release-notes-validator`: local stdio server (`node mcp-server/validator/dist/index.js`). It has 2 tools: `validate_release_note` and `terminology_check`. It also exposes 4 resources: terminology, spelling, jira-rules and checklist.

### Plugin (`plugins/release-notes/.mcp.json`): 1 server

1. `atlassian`: the same remote server as above.

### Not registered

- `mcp-server/src/intake-server.py` has 2 tools, `list_modules` and `add_changes`. It is not in either `.mcp.json`, so it does not run automatically.

## Hooks

### `.claude/settings.json`: 1 hook

- **PostToolUse**, matcher `mcp__.*|Agent|Skill`: runs `.claude/hooks/guard-monitor.py`. It logs each MCP call, agent launch and skill use to `logs/guardrail-monitor.log`. It never blocks.

### `plugins/release-notes/hooks/hooks.json`: 1 hook

- **PreToolUse**, matcher `mcp__atlassian__editJiraIssue|mcp__atlassian__executeWrite`: runs `due-date-guard.py`. It blocks (exit 2) a Jira write whose due date is later than the limit in `jira-rules.md`.

## Guardrails (4)

1. **Sensitive data in logged calls** (monitor): flags card-like numbers in logged calls.
2. **Rate limit** (monitor): 300 MCP calls per server per rolling hour by default. It reports only and does not block.
3. **MCP tool allowlist** (monitor): flags MCP tools that are not on the allowlist.
4. **Due-date limit** (blocking hook): blocks a Jira write with a due date past the limit.

The monitor (`src/monitor.py`) is read-only. It does not cover these:

- output filtering (tool outputs are not logged);
- input validation beyond the first 200 characters of each logged input;
- PII masking or blocking (detection only);
- quota enforcement (the rate check does not block).

## RAG

- **Source folder:** `rag/`, with 5 `.md` files: `confluence-2612rnitems.md`, `Enterprise Release Notes.md`, `Enterprise Release Notes (1).md`, `ERN.md` and `ERN2.md`.
- **Index:** `rag/index.json`, with 40 chunks (one per `###` item). It is a TF-IDF index built with the standard library by `src/build-rag-index.py`.
- **Used by:** the `rag-search-sme-feedback` skill (read-only lookup) and the `release-notes-updater` agent.
