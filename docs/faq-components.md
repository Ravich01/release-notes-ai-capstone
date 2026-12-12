# FAQ: agents, guardrails, MCP servers, plugin, skills and hooks

Where each piece is documented: the run commands are in [handycommands](../handycommands), the overview and setup are in [README.md](../README.md), the purpose and rules are in [charter.md](../charter.md), and the day-to-day use is in [docs/user-guide.md](user-guide.md).

## Agents

**What is an agent here?**
An agent is a worker with its own instructions, tools and model, defined in `plugins/release-notes/agents/`. It runs a task that needs several steps, and reports back.

**Which agents are there?**
- `release-notes-updater`: runs the Jira sync. It is the one the scripts call (`update-outputs.sh` and `run-hourly.sh`).
- `due-date-checker`: checks ticket due dates against the limits. The sync reads its steps and does them itself, because an agent cannot start another agent.
- `reviewer`: scores a draft with the validator's tools.
- `drafter`, `extractor` and `fixer`: the draft, extract and fix steps. `src/run-pipeline.py` names them as the LLM steps it stands in for.
- `category-review-router`: moves Stories with a category conflict to Review for a writer's decision. Defined, but no script calls it yet.

**How is an agent started?**
The scripts start it with `claude -p --agent release-notes:release-notes-updater`, so the plugin must be enabled in this project. You can also run an agent by hand in Claude Code.

**Where is its tool list set?**
In the agent's `tools:` line. The sync and the hourly run read that line, so there is one list to edit.

**Which model does it use?**
The model is set in the agent's frontmatter: `claude-sonnet-5-5` for `drafter` and `reviewer`, and `claude-haiku-5-5` for `extractor` and `fixer`.

## Skills

**What is a skill?**
A skill is a folder with a `SKILL.md` file. It gives Claude instructions for one task, and the description tells Claude when to use it. Skills live in `plugins/release-notes/skills/`.

**Which skills are there?**
- Release-note rules: `release-note-categories`, `release-notes-style`, `terminology-guard`, `release-notes-checklist`, `jira-ticket-heading`, `inputbase-intake`.
- Jira and review: `ensure-jira-summary`, `classify-orphan-stories`, `review-register`, `resolve-category-reviews`.
- Input and search: `read-confluence-pages`, `rag-search-sme-feedback`.
- SME feedback: `smefeed-pdf-update`, `smefeed-pdf-comments`, `smefeed-comments`, `smefeed-confluence-comments`, `smefeed-highlights`, `smefeed-findings`, `smefeed-jira-comments`.
- `update-release-outputs`: the release-note output skill.

**What is test mode?**
Several skills (for example `smefeed-pdf-update` and `review-register`) have a Test mode section in their `SKILL.md`, which says how to run them without changing Jira. Some skills also have a `test/` folder with an input and an `expected.md`.

**Where do the rules live?**
The Jira rules are in `plugins/release-notes/rules/jira-rules.md`. Skills refer to that file instead of copying it.

## Slash commands

**What are the commands?**
- `/release-notes:update-outputs`: full sync, rebuild of the outputs and the HTML pages.
- `/release-notes:update-existing`: updates existing Jira tickets only (no new tickets), then rebuilds.
- `/release-notes:smefeed <pdf>` and `/release-notes:smefeed-confluence <page>`: apply an SME feedback file or page.
- `/release-notes:smefeed-confluence-comment <comment URL>`: move the tickets named in one SME comment on a Confluence review page to SMEFeedback.
- `/release-notes:smefeed-comments <pdf-name>`: apply the comments in one SME PDF to Jira (Summary, Audience and Action only).

The same runs are in [handycommands](../handycommands) as shell commands.

## Hooks

**What is a hook?**
A hook is a command that Claude Code runs on an event, every time, without a decision by the model. It can log an event, or block an action.

**Which hooks are there?**
- `due-date-guard` (PreToolUse, in the plugin): blocks a Jira write whose due date is later than the ceiling, or later than the High-priority limit when the priority is in the same call. The limits are read from `rules/jira-rules.md`.
- `guard-monitor` (PostToolUse, in `.claude/settings.json`): logs each MCP call, agent start and skill use. It does not block anything.

**Which one stops a bad due date?**
`due-date-guard`. It runs before the write, so a due date over the limit never reaches Jira.

## Guardrails

**What are the guardrails?**
The guardrails are the rules and checks that keep a run safe, plus the log that records what happened.
- **Rules:** the Jira rules in `jira-rules.md`, the due-date limits, and the rule that the SME flow never moves a ticket from SMEFeedback or Completed back to Review. Section 12 of `jira-rules.md` records these decisions.
- **Blocking check:** the due-date guard hook.
- **Log:** `logs/guardrail-monitor.log`, written by `guard-monitor`. Each line records an MCP call, an agent start or a skill use. It is for review, not for blocking.

**Where do I see what a run did?**
Look at `logs/guardrail-monitor.log` (what was called), `logs/manual-update-outputs.log` (what the build changed), and `logs/hourly-update.log` (the scheduled runs).

## MCP servers

**What is an MCP server?**
An MCP server gives Claude tools and resources. The project uses two.
- `atlassian` (remote): reads and writes Jira and Confluence.
- `release-notes-validator` (local, Node): tools `validate_release_note` and `terminology_check`, and four read-only resources (the terminology list, the spelling list, the Jira rules and the checklist).

The intake server was removed from `.mcp.json`. Its code is kept in `mcp-server/src/`.

**How are they configured?**
In `.mcp.json` at the repo root. A new server needs your approval in Claude Code before it runs. Check the state with `claude mcp list`.

**What if Jira can't be reached?**
Check the connection with `claude mcp list`, then run the sync again. Sync failures are recorded in the log files listed above.

## Plugin and marketplace

**What is the plugin?**
`release-notes` is one plugin. It packages the agents, skills, commands and the due-date hook, in `plugins/release-notes/`. Its manifest is `plugins/release-notes/.claude-plugin/plugin.json`.

**What is the marketplace?**
A marketplace is the catalog that lists plugins. This repo has one, `.claude-plugin/marketplace.json`, listing the `release-notes` plugin. A standalone copy is in `release-notes-marketplace`, beside the repo.

**How do I install it?**
See `plugins/release-notes/README.md` for the install steps. Inside this repo, `.claude/settings.json` already points at the marketplace and enables the plugin.

**What is not in the plugin?**
The MCP servers. They are configured in `.mcp.json` at the repo root, not in the plugin folder.

## Where to look next

- [handycommands](../handycommands): every run command, with a comment on each.
- [README.md](../README.md): architecture, setup, the components table and the known limitations.
- [charter.md](../charter.md): the problem, the users, the inputs, the outputs and the success criteria.
- [docs/user-guide.md](user-guide.md): day-to-day use for writers and SMEs.
- [docs/faq.md](faq.md): inputs, samples, outputs and working with SMEs through SMEFeedback.
