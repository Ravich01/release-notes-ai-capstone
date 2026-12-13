# Day 8 Deck Outline: Release Notes AI Capstone

Deck file: `deck/capstone-3-slides.pdf` (pending). Guidelines Section 3: exactly three slides, no appendix slides during the live run. All data is synthetic ("Northwind ERP App").

---

## Slide 1: Problem and project

**Content (per guidelines):** the problem statement, who it affects, what the project is, the input, the output, and what "good" looks like.

**On the slide:**
- **Problem:** Release notes are written by hand from messy, duplicated change logs. They vary in tone and often include ticket IDs, internal links, or jargon that reviewers catch late.
- **Who it affects:** Product engineers who ship releases; technical writers who review them.
- **Input:** A structured change file (JSON) with product, version, date, and a list of changes.
- **Output:** A release note draft plus a review report with a Quality Score (0–100).
- **Good means:** Both samples run end to end, the score improves from draft to final, breaking changes are flagged at the top, no ticket IDs or internal URLs remain, and a human approves the note.

**Visual:** A single plain line: `change file (JSON) → release note draft → review report`. No architecture diagram.

**Speaker notes:** Say that the pipeline restructures and rewords input and does not invent facts. Say that a human approves every note. Keep to about 1 minute.

---

## Slide 2: Demo video

**Content (per guidelines):** a recorded demo of the working proof-of-concept, 2 minutes or less.

**On the slide:**
- The embedded video or a link to it (`demo/demo-video-link.md`).
- A short caption: "Sample 1 (v2.4): Quality Score 62 → 100."

**Recording requirements (Section 4):**
- Recorded and tested in advance. A live run is not a substitute.
- Shows input going in and output coming out, with a visible before and after.
- Has narration or on-screen captions.
- Public-facing: clear browser tabs, notifications, and desktop before recording. No internal screens, names, URLs, or tool names.

**Speaker notes:** Narrate only what is on screen. Point out the banned term, ticket IDs, and internal URL in the draft, then show them removed in the final note.

---

## Slide 3: Workshop learnings and repo

**Content (per guidelines):** how the workshop learnings were applied, naming the specific techniques and where in the project each was used, plus the GitHub repository link.

**On the slide:**

| Technique | Where it is used |
|---|---|
| Prompt chaining | `src/run-pipeline.py`: extract → draft → review → fix → review |
| Orchestrator-workers | Orchestrator in `src/run-pipeline.py` coordinates the Extractor, Drafter, Reviewer, and Fixer sub-agents in `plugins/release-notes/agents/` |
| Evaluator-optimizer | Reviewer scores the draft; Fixer applies the fixes; reviewer re-scores |
| Skills | `plugins/release-notes/skills/release-notes-style`, `terminology-guard` (with `terms.csv`), `release-notes-checklist` |
| MCP server | `mcp-server/validator/src/validate.ts`, the deterministic validator exposed as a tool |
| Deterministic checks beside LLM judgment | Validator checks structure and terminology; the design choice is recorded in `docs/decisions.md` |

**Repo link:** `https://github.com/Ravich01/release-notes-ai-capstone` (must be reachable by reviewers without access requests; see Section 3).

**Speaker notes (limitations and next steps, from Section 6 narrative):**
- Limitations: rule-based drafter in the script; classification depends on the input `type` field; small terminology list; the score measures structure and terminology, not accuracy.
- Recommendation: **continue** (see `docs/recommendation.md`). Next: add the LLM drafter, expand `terms.csv`, test on five or more additional synthetic releases.
- Open question: should the Fixer stay deterministic?

---

## Pre-submission checklist

- [ ] Deck is exactly three slides, saved as `deck/capstone-3-slides.pdf` and committed.
- [ ] Demo video is 2 minutes or less, recorded and tested, and its file or stable link is committed.
- [ ] Repo is pushed to GitHub and reachable without access requests.
- [ ] Every input and output shown is synthetic.
- [ ] No internal names, URLs, logos, or credentials are visible in any frame.
- [ ] No copyrighted or organization-branded media in the deck or video.