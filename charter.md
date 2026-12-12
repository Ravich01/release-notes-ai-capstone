# Charter: Release Notes Draft Generator + Reviewer

**Date:** 2026-12-06 (first committed to the repo, in the starter-pack commit with the first pipeline files)

**Problem:** Release notes are slow to write and inconsistent in tone, terminology, and completeness.

**Project goal:** Make cross-functional collaboration with SMEs smooth. SMEs should be able to give feedback on release notes without learning the pipeline, and the team should always know which tickets are waiting on SME feedback.

**Users:** Product engineers who ship releases; technical writers who review them.

**Inputs:** Synthetic change data in JSON (product, version, date, list of changes with type, summary, audience, action required).

**Outputs:**
- `outputs/sample-md/<sample>/<sample>-draft.md`: release note draft
- `outputs/sample-md/<sample>/<sample>-review.md`: checklist and Quality Score (0-100)

**Exclusions:**
- No real internal documents, tickets, URLs, or names
- No automatic publishing; no changes to source systems
- The pipeline does not invent facts; it only restructures and rewords input

**Success criteria:**
1. Both samples run end to end with one command
2. Quality Score improves from draft to fixed version
3. Breaking changes are always flagged at the top
4. Zero ticket IDs or internal URLs in final output
5. A human approves each note before release

**Human role:** Final approver. The agent proposes; the human approves.
