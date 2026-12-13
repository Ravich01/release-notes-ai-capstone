# Validation Notes

## Scope

These notes cover the starter pack's pipeline and validator on the two synthetic samples (Northwind ERP App v2.4 and v2.5). They describe what was tested, what was observed, and what the scores do and do not mean. They do not claim that the release notes are factually correct.

## Method

- Ran `src/run-pipeline.py` on `samples/sample-1-changes.json` and `samples/sample-2-changes.json`.
- Compared the output files against the committed copies in `outputs/` and `expected-outputs/`.
- Ran the validator in `mcp-server/validator/src/validate.ts` against each final draft. The breaking-change flag is set per sample: `false` for v2.4 (no breaking change) and `true` for v2.5.
- Confirmed the validator runs under Node.js using `tsx`.

## Results

| Sample | Draft score | Final score | Checks failing in draft | Checks failing in final |
|---|---|---|---|---|
| sample-1 (v2.4) | 62 | 100 | no_banned_terms, no_ticket_ids, no_internal_urls | none |
| sample-2 (v2.5) | 88 | 100 | no_ticket_ids | none |

Sample 1 went from 8 input changes to 7 bullets after the duplicate dark-mode change was merged.

## What the Quality Score measures

The score is the percentage of eight structural and terminology checks that pass:

- version_present, date_present, breaking_change_flagged
- no_banned_terms, no_ticket_ids, no_internal_urls
- no_placeholders, has_sections

It does **not** measure:

- whether the change summaries match the source facts
- whether the audience and action-required wording is correct
- whether the prose is clear to a customer

A 100 means the note passes the checks. It does not mean the note is accurate or ready to publish. A human reviewer must approve each note.

## What worked

- Deduplication and classification on both samples.
- The validator catches banned terms, ticket IDs, internal URLs, and missing breaking-change flags.
- The Fixer raises the score without adding facts.
- The pipeline reproduces the committed outputs on re-run.

## What failed or is weak

- Classification relies on the `type` field in the input. Free-text-only changes are not classified.
- The rule-based drafter produces plainer prose than an LLM drafter would.
- The `breaking_change_flagged` check depends on the caller passing the correct `hasBreaking` value. Passing `true` for sample 1 drops its score to 88, so the value must be set per sample.
- `validate.ts` has not been type-checked with `tsc --strict`. A strict compile failed in my environment only because the Node type definitions were not installed. Install `@types/node` and re-run before relying on it.

## Risks

- **Over-trusting the Quality Score.** It measures structure and terminology, not accuracy. Reviewers should be told this directly.
- **Small terminology list.** `terms.csv` covers only a few banned terms, so other jargon will pass.
- **Synthetic data only.** Results on five or more other releases are not yet known (see `docs/recommendation.md`).

## Human approval

Each review ends with "Status: Awaiting human approval." No note has been approved or published. Approval is a manual step that the pipeline does not perform.

### Validator sign-off

- Approved for use on 2026-12-12 by the project owner, as the release validator (`release-notes-validator` MCP server).
- The approval covers the structural and terminology checks only. It does not certify that note content is accurate.
- Known gaps at approval: `validate.ts` is not yet type-checked with `tsc --strict`, and the validator has not been tested on five or more additional synthetic releases. Both stay open.

## Open questions

- Should the Fixer be an LLM sub-agent or stay deterministic?
- Is a second human reviewer needed for breaking changes?
- What is the minimum number of synthetic releases needed before the validator is trusted?

## Status

- [x] Pipeline runs end to end on both samples
- [x] Validator returns 100 on both final drafts
- [ ] `validate.ts` type-checked with `tsc --strict`
- [ ] Tested on five or more additional synthetic releases

## Public-safety check

Checked against guidelines Section 5 before submission:

- All samples are synthetic. Ticket IDs (e.g. NW-1042) are fictional.
- Sample URLs use the reserved `.example` domain. The string "internal" appears in a sample URL on purpose, so the validator can be tested on it.
- The repo has no tokens, passwords, API keys, or `.env` files in the working tree or git history.
- Git author names are placeholders (`dev`, `Capstone`). Replace them with the owner's name before pushing.
- No copyrighted or branded media is included.

Still to check: the demo video and deck before recording or publishing (guidelines Section 5, items 6–10).