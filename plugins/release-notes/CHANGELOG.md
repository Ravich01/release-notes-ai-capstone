# Changelog: release-notes plugin

## 1.0.0

- Packaged the agents, skills and commands in `plugins/release-notes/`, with a plugin manifest and a marketplace file at the repo root.
- Moved the Jira rules from `skills/skills.md` to `rules/jira-rules.md`. It is the only copy of the due-date rules; other files refer to it.
- The sync agent's tool list is in one place: its frontmatter. `src/update-outputs.sh` reads it from there.
- `update-release-outputs` is now a pointer to `/release-notes:update-outputs`, not a second sync.
- Added slash commands: `/release-notes:update-outputs`, `/release-notes:update-existing`, `/release-notes:smefeed`.
- Added the `smefeed-pdf-update` and `rag-search-sme-feedback` skills.
- Added a PreToolUse hook (`hooks/due-date-guard.py`) that blocks a Jira write with a due date later than the ceiling, or later than the High-priority limit when the priority is in the same call. The limits are read from `rules/jira-rules.md`.
- Repo paths in the plugin files are described, not hard-coded.

## 1.1.0 (planned changes from the Module 5 review)

- Added a header comment (purpose, author, version, last updated, last reviewed, tested against) to every skill and agent.
- Added `rubric.md` (peer-review scoring) and `CONTRIBUTING.md`.
- Added the Atlassian check step to the README.
- The reviewer, drafter, extractor and fixer no longer call missing MCP tools. Their steps run through the existing `src/run-pipeline.py`.
- The sync agent writes a checkpoint after it reads the Jira statuses (a partial state file the build already merges).
- `smefeed-pdf-update` and `rag-search-sme-feedback` take an argument (`argument-hint`).
- Each skill and agent was scored once against `rubric.md`; see `rubric-scores.md` (average 13.1 of 21).
