# Release Notes AI Capstone (Northwind App)

**Track:** Documentation Process Improvements > Release Notes

**Problem:** Writing release notes from messy, duplicated change logs is slow and inconsistent. Engineers paste raw changes; reviewers catch vague language, missing versions, and internal jargon late.

**What it does:** Takes a synthetic change file (JSON), extracts and classifies changes, drafts a release note, reviews it with a deterministic validator and a Quality Score, and applies fixes that add no new facts. A human approves the final note.

## Architecture

Orchestrator (Claude Code) coordinates sub-agents (Extractor, Drafter, Reviewer, Fixer), which use Skills for style and terminology and an MCP validator for deterministic checks.

Pattern: Prompt chaining + Orchestrator-Workers + Evaluator-Optimizer. Human is the final approver.

Pipeline: extract → draft → review → fix → review → **awaiting human approval**.

## Setup

```bash
python --version   # 3.9+
git clone https://github.com/Ravich01/release-notes-ai-capstone.git
cd release-notes-ai-capstone
```

No external Python packages are required.

Validator (optional): build the MCP server with `cd mcp-server/validator && npm install && npm run build`. It runs from `mcp-server/validator/dist/index.js` and is registered in `.mcp.json`.

## How to run

```bash
python src/run-pipeline.py --input samples/sample-1-changes.json
python src/run-pipeline.py --input samples/sample-2-changes.json
```

Outputs go to `outputs/sample-md/sample-N/`: for each sample, `sample-N-complete.md`, `-draft.md`, `-review.md`, and `-smefeedback.md`. The consolidated files stay in `outputs/`.

### Update all outputs

One command refreshes everything: it runs the pipeline for every `samples/*-changes.json`, runs the `release-notes-updater` agent (which checks Jira status, updates `samples/jira-map.json`, and rebuilds the output markdown files), then rebuilds all HTML.

```bash
bash src/update-outputs.sh
bash src/update-outputs.sh --pdf-complete
bash src/update-outputs.sh --pdf-review
bash src/update-outputs.sh --pdf-smefeedback
bash src/generate-pdf.sh complete
bash src/generate-pdf.sh review
bash src/generate-pdf.sh smefeedback
bash src/update-html.sh
```

Each `--pdf-complete`, `--pdf-review`, and `--pdf-smefeedback` command runs the normal update, including its Jira sync and Markdown/HTML rebuild, then replaces only the selected PDF in `outputs/consolid_pdf/`. No Draft PDF is generated. These commands require Google Chrome or Chromium.

The `bash src/generate-pdf.sh <type>` commands generate a PDF from the existing consolidated Markdown. They refresh HTML but do not call `update-outputs.sh`, sync Jira, or rebuild/modify the Markdown files. Supported types are `complete`, `review`, and `smefeedback`.

Before syncing Jira, `update-outputs.sh` imports `samples/inputbase` into the matching `samples/sample-N-changes.json` file. The importer accepts both `Heading:` records and Markdown sections, inheriting category and module context from section headings. Incomplete items are marked for Review; unmatched modules, unsupported categories, and changed duplicate text are reported rather than guessed. The Jira sync can create or update tickets, so the full command has Jira side effects.

### What `update-outputs.sh` does

`bash src/update-outputs.sh` uses the `release-notes-updater` agent for the Jira steps, then runs two Python scripts. When it runs:

1. The `release-notes-updater` agent runs in headless mode. The agent reads Jira and, for every change that has no ticket, creates a Story under the sample's epic. It writes `build-tmp/jira-state.json` and nothing else.
2. `src/build-outputs.py` runs and does the file work:
   1. Reads `build-tmp/jira-state.json`, if present, and deletes it after use.
   2. Handles each ticket under an epic that is not yet mapped. If the ticket's summary matches an unmapped change, the ticket maps to that change. Otherwise the change JSON in the ticket's description becomes a new change with the next free ID (for example C26) and the Jira key. A ticket with no usable JSON, or whose summary duplicates an existing change, stays under `unmapped` with the reason.
   3. Updates `samples/jira-map.json`: statuses, `missing`, `unmapped`, and `lastChecked`.
   4. Rewrites the changes files, adding the `jira` key for any new ticket.
   5. Rebuilds `outputs/sample-md/sample-N/sample-N-complete.md`, `-draft.md`, `-review.md`, and `-smefeedback.md` for every sample.
   6. Rebuilds the four consolidated markdown files in `outputs/consoli_md/`: `consolidcomplete.md`, `consolidreview.md`, `consoliddraft.md`, and `consolismefeedback.md`.
3. `src/render-html.py` runs and writes the four consolidated HTML pages. It does not open them.
4. If the agent failed, it prints a warning. Steps 2 and 3 still run, using the statuses already stored in `jira-map.json`, and the script exits with the agent's exit status.

The `--pdf-complete`, `--pdf-review`, and `--pdf-smefeedback` options add PDF generation to the normal update: after the Jira sync and Markdown/HTML rebuild, the command replaces only the requested PDF.

### Update HTML only

`bash src/update-html.sh` uses no agent and makes no Jira calls. It does not rebuild any markdown. When it runs:

1. The script changes to the repo root.
2. `src/render-html.py` runs and reads the four consolidated markdown files: `outputs/consoli_md/consolidcomplete.md`, `consolidreview.md`, `consoliddraft.md`, and `consolismefeedback.md`.
3. The renderer splits each file into one section per product, converts the markdown to HTML, and writes `outputs/consolid_html/<name>.html`.
4. The renderer deletes any leftover `outputs/consolid_html/sample-*-complete.html` files.
5. The script looks for Google Chrome. If Chrome is not found, it prints a warning, keeps the pages it wrote, and exits.
6. The script opens the four HTML pages as tabs in Chrome.

To refresh the markdown first, run `bash src/update-outputs.sh`.

Requires Git Bash, Python, and the `claude` CLI. To update only some samples, pass their change files, for example `bash src/update-outputs.sh samples/sample-1-changes.json`.

`src/run-hourly.sh` runs only the agent step (no pipeline or HTML rebuild) and appends its output to `logs/hourly-update.log`. It is used by the hourly scheduled task.

## Intake MCP server (adding changes from other software)

`mcp-server/src/intake-server.py` is an MCP server (stdio, Python standard library only) registered as `release-notes-intake` in `.mcp.json`. External tools can call it to add changes to the same `samples/*-changes.json` files.

- `list_modules`: returns each module's name, Jira epic key, version and change count.
- `add_changes`: takes `changes` (an array, up to 100) plus `module` (name) or `epic` (Jira key). Each change needs only `summary`. `type` is inferred from the summary if omitted (flagged `type_inferred: true` for a writer to confirm); `audience` defaults to `All users` and `action_required` to `None`. Duplicate summaries within a module are skipped.

Added changes have no Jira key yet. Run the release-notes updater with "Create missing tickets: yes", then `bash src/update-outputs.sh`. Test against a copy of the samples with `python mcp-server/src/intake-server.py --samples-dir <copy>`.

## Guardrail monitor (log only)

`.claude/hooks/guard-monitor.py` records MCP calls, agent launches, and skill invocations. Claude Code runs it after each matching call, as set up in `.claude/settings.json`. It never blocks a call.

1. It reads the call from Claude Code as JSON on stdin.
2. It ignores every tool except `mcp__*`, `Agent`, and `Skill`.
3. It summarizes the call: the agent type and description, the skill name and arguments, or the MCP input. The summary is one line, capped at 200 characters.
4. It appends one line to `logs/guardrail-monitor.log`: UTC time, first 8 characters of the session ID, kind (`mcp`, `agent`, or `skill`), tool name, and summary.
5. It always exits 0. Any error is ignored, so the monitor cannot break a tool call.

Example line:

```
2026-12-10T02:22:30Z	abcdef12	mcp	mcp__atlassian__getJiraIssue	{"issueIdOrKey": "KAN-7"}
```

Only completed calls are logged. The log file is not in `.gitignore`.

## Results

| Sample | Release | Quality Score (draft) | Quality Score (after fix) | Notes |
|---|---|---|---|---|
| sample-1 | v2.4 | 62 | 100 | Banned term, two ticket IDs, and an internal URL removed. Duplicate dark-mode change merged: 8 inputs became 7 bullets. |
| sample-2 | v2.5 | 88 | 100 | Ticket ID removed. Breaking change flagged under "Breaking Changes" at the top. |

The Quality Score measures **structure and terminology only**. It does not check factual accuracy. A score of 100 means the note passes the checklist, not that a human has verified it.

## Recommendation

**Continue.** The deterministic core works on both samples. Next steps and the reasoning are in [docs/recommendation.md](docs/recommendation.md).

## Demo flow (2 minutes)

1. Show `samples/sample-1-changes.json` (8 messy changes, one duplicate, ticket IDs, banned term).
2. Run the pipeline.
3. Show the before/after: raw draft with a low score, fixed draft with the final score and checklist.
4. Run sample 2 and show the breaking change flagged at the top.
5. Show the "Awaiting human approval" step.

## Repo map

- `charter.md`: problem, users, inputs, outputs, exclusions, success criteria
- `docs/`: decisions, validation notes, recommendation
- `samples/`: synthetic inputs only
- `expected-outputs/`: reference outputs
- `outputs/`: drafts and review reports from the latest run
- `plugins/release-notes/skills/`: style, terminology, checklist skills
- `plugins/release-notes/agents/`: sub-agent definitions (extractor and fixer use claude-haiku-5-5; drafter and reviewer use claude-sonnet-5-5)
- `.claude/hooks/guard-monitor.py` and `.claude/settings.json`: log-only guardrail monitor (see above)
- `mcp-server/validator/src/validate.ts`: validator tool exposed over MCP
- `src/run-pipeline.py`: orchestrator script (extract, draft, review, fix)
- `deck/`: Day 8 slide outline (`slide-outline.md`) and the 3-slide deck (`capstone-3-slides.pdf`, pending)
- `demo/`: demo video link (pending)

## Scope

**In scope:** Extracting and classifying changes from a structured change file, drafting a release note, checking it for structure and terminology, and applying fixes that add no new facts.

**Out of scope:** Publishing notes, changing source systems, and inventing facts. Other documentation output types are not covered.

## What is automated and what needs human review

| Step | Automated | Human review required |
|---|---|---|
| Deduplicate and classify changes | Yes, from the `type` field | Yes, for free-text-only changes the pipeline does not classify |
| Draft the note | Yes (rule-based in the script) | Yes, for tone and accuracy |
| Check structure and terminology | Yes (validator, 8 checks) | Yes, the score does not measure factual accuracy |
| Apply fixes | Yes, with no new facts | Yes |
| Approve the note for release | No | **Always.** Every review ends with "Awaiting human approval." |

## Where it can fail

- A change without a usable `type` field is not classified.
- The Quality Score passes a note that is structurally correct but factually wrong.
- The terminology list is small, so other jargon will pass.
- The rule-based drafter writes plainer prose than an LLM drafter would.
- The `breaking_change_flagged` check depends on the caller passing the correct `hasBreaking` value for each sample.

## Known limitations

- **Synthetic data only.** Every result comes from the five sample modules in `samples/`. No real release has been run through the pipeline.
- **Scores measure structure and terminology, not accuracy.** The validator runs eight fixed checks. It does not check whether a statement is true, and it does not judge clarity or tone.
- **The checks are fixed.** A new check needs a change to `mcp-server/validator/src/validate.ts` and to the checklist skill together. A test fails if the two lists differ.
- **Ticket IDs in drafts.** The sample drafts keep their Jira keys, so `no_ticket_ids` fails on them. The check is meant for the published text.
- **Jira needs a connection.** If the Atlassian server is not connected, the sync writes nothing to Jira, and the outputs are rebuilt from the last known statuses.
- **The `.sh` scripts need Git Bash on Windows.** The Python scripts need Python 3.9 or later. Nothing else needs installing, but the validator needs `npm install` and `npm run build` in `mcp-server/validator/`.
- **The intake server is not registered.** It was removed from `.mcp.json` because it was disabled and the reason was unknown. Its `add_changes` tool is not available.
- **The hourly run is not scheduled by the repo.** `src/run-hourly.sh` only runs when something calls it.
- **Breaking changes depend on the caller.** The `breaking_change_flagged` check trusts the `hasBreaking` value it is given.
- **Human approval is required.** No output is approved by the pipeline. Every review ends with "Awaiting human approval."

## Workshop learnings applied

| Technique | Where it is used |
|---|---|
| Prompt chaining | `src/run-pipeline.py`: extract → draft → review → fix → review. Chosen over a single prompt because it is easier to debug (`docs/decisions.md`). |
| Orchestrator-workers | The orchestrator in `src/run-pipeline.py` coordinates the sub-agents defined in `plugins/release-notes/agents/`. |
| Evaluator-optimizer | The reviewer scores each draft, the fixer applies the requested changes, and the reviewer re-scores. |
| Skills | `plugins/release-notes/skills/release-notes-style`, `terminology-guard` (with `terms.csv`), and `release-notes-checklist`. |
| MCP server | `mcp-server/validator/src/validate.ts` exposes the deterministic validator as a tool. |
| Deterministic checks beside LLM judgment | Structure and terminology are checked in code so scores are reproducible (`docs/decisions.md`). |

Other decisions and their rationale are in `docs/decisions.md`. Charter written before code.

## Public-safe data

All samples are synthetic ("Northwind App"). Ticket IDs and URLs in the samples are fictional, and the URL domain is a reserved `.example` name. No real names, tickets, or customer data are used.

See `docs/validation-notes.md` for details on the limits above.