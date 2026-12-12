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

## 1.2.0

- Added a role line to each skill that judges text (8 skills).
- Moved the word count in jira-ticket-heading into `plugins/release-notes/scripts/heading_count.py`. The skill now calls it, and its examples were corrected to match the rules.
- Each offline skill has a test input and an `expected.md` next to it (the output of one run, reviewed by eye). Five skills need Jira or Confluence and are marked NOT-RUN.

## 1.3.0

- The deadline guard now blocks a due date later than the High-priority limit when the priority is not in the same call, and asks for the priority.
- The hourly run takes its read-only tool list from the sync agent's frontmatter, so there is one list.
- The due-date limits and the inputbase status rule are written once; the agents refer to them.
- The README documents what happens when Jira is unreachable, and that the `.sh` scripts need Git Bash.
- Version headers in all agents and skills set to 1.3.0.
- Renamed `rubric.md` to `peer-review-rubric.md` and updated every reference.
- Added `.mcp.json` at the plugin root with the Atlassian server.
- README states the plugin's repo-data requirement and where the validator server is registered.

