# Validation Notes

## What worked
- Deduplication and classification on both samples
- Validator catches banned terms, ticket IDs, and missing breaking-change flags
- Fixer raises the score without adding facts

## What failed or is weak
- Classification relies on the `type` field in input; free-text-only changes are not classified
- Drafter in the script is rule-based, so prose is plainer than an LLM drafter would write

## Risks
- Over-trusting the Quality Score; it measures structure and terminology, not accuracy
- Terminology list is small

## Open questions
- Should Fixer be an LLM sub-agent or stay deterministic?
- Is a second human reviewer needed for breaking changes?
