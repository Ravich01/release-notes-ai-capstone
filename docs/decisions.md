# Decisions

| Proposal | Decision | Next action |
|---|---|---|
| Use an LLM alone to write and score notes | Rejected: scores are not reproducible | Add deterministic validator |
| Single big prompt | Rejected: hard to debug | Chain extract, draft, review, fix |
| Real product data for demo | Rejected: privacy and rules | Use synthetic "Northwind ERP App" |
| Terminology rules in prompt only | Rejected: not enforceable | Keep terms.csv and check it in code |
