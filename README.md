# Release Notes AI Capstone (Northwind App)

**Track:** Documentation Process Improvements > Release Notes

**Problem:** Writing release notes from messy, duplicated change logs is slow and inconsistent. Engineers paste raw changes; reviewers catch vague language, missing versions, and internal jargon late.

**What it does:** Takes a synthetic change file (JSON), extracts and classifies changes, drafts a release note, reviews it with a deterministic validator and a Quality Score, and applies fixes that add no new facts. A human approves the final note.

## Architecture

Orchestrator (Claude Code) coordinates sub-agents (Extractor, Drafter, Reviewer, Fixer), which use Skills for style and terminology and an MCP validator for deterministic checks.

Pattern: Prompt chaining + Orchestrator-Workers + Evaluator-Optimizer. Human is the final approver.

## Setup

```bash
python3 --version   # 3.9+
git clone <this-repo>
cd release-notes-ai-capstone
```

No external Python packages are required.

## How to run

```bash
python3 src/run-pipeline.py --input samples/sample-1-changes.json
python3 src/run-pipeline.py --input samples/sample-2-changes.json
```

Outputs go to `outputs/`: a draft and a review report for each sample.

## Demo flow (2 minutes)

1. Show `samples/sample-1-changes.json` (8 messy changes, one duplicate, ticket IDs, banned term).
2. Run the pipeline.
3. Show the before/after: raw draft with a low score, fixed draft with the final score and checklist.
4. Run sample 2 and show the breaking change flagged at the top.
5. Show the "Human Approved" step.

## Repo map

- `charter.md`: problem, users, inputs, outputs, exclusions, success criteria
- `docs/`: decisions, validation notes, recommendation
- `samples/`: synthetic inputs only
- `expected-outputs/`: reference outputs
- `.claude/skills/`: style, terminology, checklist skills
- `.claude/agents/`: sub-agent definitions
- `mcp-server/src/validate.ts`: validator tool exposed over MCP
- `src/run-pipeline.py`: orchestrator script (extract, draft, review, fix)

## Learnings applied

- Charter written before code.
- Deterministic checks sit beside LLM judgment.
- Synthetic data only: no real names, tickets, or URLs.
