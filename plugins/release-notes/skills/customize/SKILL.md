---
name: customize
description: Shows and changes the release-notes software settings in config/release-notes.config.json - true/false flags (create missing Jira tickets, apply Jira fixes, strict monitor), the MCP rate limit per server per hour, the Jira flow and due-date rules, and how many PDFs to keep in samples/pdf-inputs. Use when the user asks to show, set, change or reset any of these settings.
---
<!--
Skill: customize
Purpose: One place to view and change the release-notes settings, with every value checked before it is saved.
Author: Release notes capstone
Version: 1.0.0
Last updated: 2026-12-12
Last reviewed: 2026-12-12
Next review due: 2027-03-12
Tested against: tests/test_config.py (temporary folders only)
Scope: Changes only config/release-notes.config.json, through plugins/release-notes/scripts/config.py. Does not edit the rule text in jira-rules.md.
-->

# Customize the release-notes settings

All settings live in one file: `config/release-notes.config.json`. Change them only with the script `plugins/release-notes/scripts/config.py`, which checks each value before saving. Do not edit the JSON by hand.

## Settings

| Setting | Type | Default | What it controls |
|---|---|---|---|
| `flags.create_missing_tickets` | true/false | true | Whether the full Jira sync creates Stories for unmapped changes. Read by `src/update-outputs.sh`. |
| `flags.apply_jira_fixes` | true/false | true | Whether the full sync makes the Jira fixes (summary lines, moves back to Review, labels). Read by `src/update-outputs.sh`. |
| `flags.monitor_strict` | true/false | false | Whether `src/monitor.py` exits 1 on any warning or guardrail flag. |
| `rate_limit.mcp_calls_per_server_per_hour` | whole number, 1 to 100000 | 300 | Calls per MCP server in a rolling hour before the monitor flags it. Read by `src/monitor.py`. |
| `samples.pdf_inputs_keep` | whole number, 0 to 1000 | 5 | How many of the newest PDFs stay in `samples/pdf-inputs/`. Read by `pdf_cleanup.py`. |
| `jira.new_ticket_status` | text | To Do | Starting status of a new Story. Passed to the sync agent. |
| `jira.high_priority_goes_to_review` | true/false | true | High priority tickets move to Review on creation (jira-rules section 8). |
| `jira.draft_to_review_after_days` | whole number, 0 to 365 | 3 | Days after creation before a Draft moves to Review (section 1). |
| `jira.review_before_due_days` | whole number, 0 to 365 | 5 | Days before the due date when a Draft moves to Review (section 1). |
| `jira.due_date.standard` | date YYYY-MM-DD | 2026-12-21 | Due date for standard priority (section 2). |
| `jira.due_date.high` | date YYYY-MM-DD | 2026-12-18 | Due date for high priority (section 2). |
| `jira.due_date.ceiling` | date YYYY-MM-DD | 2026-12-21 | No due date may be later than this (section 3). |
| `jira.flow` | JSON list | see below | Single-step status transitions. Each step is `{"from", "to", "transition_id"}`. |

Default `jira.flow`:

```json
[
  {"from": "To Do", "to": "Review", "transition_id": "51"},
  {"from": "Review", "to": "SMEFeedback", "transition_id": "21"},
  {"from": "Completed", "to": "SMEFeedback", "transition_id": "21"},
  {"from": "SMEFeedback", "to": "Completed", "transition_id": "41"}
]
```

This list is a lookup of transition IDs, not a restriction. Any Jira status can move to any other status. If Jira needs two steps for a move (for example, To Do to SMEFeedback goes through Review), the agent makes both. The `smenote=true` and `rnapproval=true` markers are optional and never block a move.

## Steps

1. **Show the current values.** Run `python plugins/release-notes/scripts/config.py show`. Changed settings are marked `(changed)`.
2. **Confirm what to change.** Name each setting and its new value back to the user. If a request is vague (for example, "make the limit higher"), ask for the number.
3. **Set it.** Run `python plugins/release-notes/scripts/config.py set <key> <value>`. For the flow, pass a JSON list in single quotes. If the script says `Not saved`, report the message and try again with a valid value. The file is not changed by a refused value.
4. **Check the file.** Run `python plugins/release-notes/scripts/config.py check`. It must print `All settings are valid.`
5. **Report what the change affects.** Use the table above. Two notes:
   - The Jira values are read by the sync agent at the next full sync (`bash src/update-outputs.sh`). The literal dates and day counts in `plugins/release-notes/rules/jira-rules.md` are the written rules, and the agent is told to use the config values in their place. If the user wants the rules text itself changed, say so and make that edit separately.
   - `samples.pdf_inputs_keep` only takes effect when `pdf_cleanup.py --apply` runs. A dry run only reports.
6. **Reset on request.** `python plugins/release-notes/scripts/config.py reset <key>` puts one setting back to its default.

## Rules

- **Only the script changes the file.** It checks types and ranges, refuses a due date later than the ceiling, and checks each flow step.
- **Deleting PDFs is a separate step.** Lowering `samples.pdf_inputs_keep` does not delete anything by itself. Run `python plugins/release-notes/scripts/pdf_cleanup.py` (dry run) first, show the list, and run it with `--apply` only after the user confirms. Files tracked in git can be restored with `git checkout -- <file>`. Files not tracked cannot be recovered.
- **Do not guess a flag's meaning.** If the user names a flag not in the table, say it is not a setting and list the available ones. Do not invent a key.
- **Do not change status rules here.** `flow` only holds transition IDs. It does not limit which status a ticket can move to. Other changes to how tickets move belong to `jira-rules.md`, not this skill.

## Examples

- "Turn off creating missing tickets" - `config.py set flags.create_missing_tickets false`
- "Set the rate limit to 150" - `config.py set rate_limit.mcp_calls_per_server_per_hour 150`
- "Keep only 3 PDFs in the sample folder" - `config.py set samples.pdf_inputs_keep 3`, then the dry run of `pdf_cleanup.py`
- "Move the standard due date to 18 December" - `config.py set jira.due_date.standard 2026-12-18`
- "Reset the flow" - `config.py reset jira.flow`
