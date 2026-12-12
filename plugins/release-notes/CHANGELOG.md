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

## 1.1.0 (changes from the Module 5 review)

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

## 1.4.0

- Review dates: every header records the 2026-12-12 scoring pass. The reviewer's header records its tested model (claude-sonnet-5-5) and date.
- CONTRIBUTING.md sets the next quarterly review (2027-03-12).
- The sync stays one run, on purpose. Splitting it per sample would need one state file per sample and a change to how the build merges them. The checkpoint keeps progress if a run stops. Revisit if a run exceeds the context.

## Unreleased (Module 6 review)

- The release-notes-checklist skill lists its check ids. A test compares them with the validator's output, so the two lists cannot drift apart unnoticed.
- The validator server exposes the four reference resources, read from the repo.
- Tests added for the intake server's add_changes (on a temporary samples folder) and for the validator's resources and check ids.
- The validator's package.json has a bin entry. The decisions (Python intake server, publishing not planned, ticket IDs in drafts) are in mcp-server/README.md.
- release-notes-intake is removed from .mcp.json, because it was disabled and the reason was unknown. Its code and tests are kept.

## Unreleased (smefeed-findings)

- Added the smefeed-findings skill, which files SME findings under the Incomplete Sentences, Grammar Checks and Heading Only headings of smefeedback.md, with counts.
- Added --smefeed-confluence <page>, and the /release-notes:smefeed-confluence command. The page is read into smefeed/confluence-<id>.md, then applied like a PDF. The SME update skill accepts the Confluence line layout; the audience stays as in Jira when the page has none.
- SME flow: findings are classified and filed as for a PDF; a ticket moves to Completed only on smenote=true; the SME flow never moves a ticket from SMEFeedback or Completed back to Review (jira-rules.md section 12).
- SME updates: a ticket moves to SMEFeedback when its description or heading changed (not only the description).
- SME updates compare each item with its local record in samples/sample-N-changes.json first. Jira is read only for items that differ, which saves Jira reads.
- Added the smefeed-comments skill: an item with an SME comment moves to SMEFeedback even when its wording did not change. Action: None means the end user makes no change. Five tickets from sme-comments-12december.pdf (KAN-108, 109, 110, 186, 187) were moved.
- Added the smefeed-highlights skill. Highlighted or commented items in a review file move to SMEFeedback. From 12december_variant.pdf: KAN-78, KAN-82 and KAN-97 moved (KAN-76 was already there).
- SME flow: a To Do ticket goes to SMEFeedback in two steps, To Do to Review (51), then Review to SMEFeedback (21). Updated smefeed-highlights, jira-rules section 12 and the glossary.
- The PDF update and comments SME skills use the same To Do route: To Do to Review (51), then to SMEFeedback (21).
- Added the smefeed-confluence-comments skill: reads the footer and inline comments on a review page; an Updated Release Note sets the ticket description and moves it to SMEFeedback.
- Added /release-notes:smefeed-confluence-comment <comment URL>: moves the tickets named in one SME comment on a Confluence review page to SMEFeedback. Used for comment 1933324: KAN-53 moved, KAN-56 already there.
- update-outputs.sh --smefeed and --smefeed-confluence now also read a Confluence page's comments, apply them, move changed tickets to SMEFeedback, and file findings in smefeed/smefeedback.md.
