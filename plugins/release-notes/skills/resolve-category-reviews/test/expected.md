**Resolve category reviews: test input (`test/input.json`)**

The input lists two flagged Stories. It has no descriptions, comments, `rnfinal=` markers, sample names, or change ids, and I could not read Jira. So the states below come from the report alone and need checking against Jira.

| key | sample | change id | state | what was done | open question |
|---|---|---|---|---|---|
| KAN-33 | not in input | not in input | C | Left in Review. Jira type `known_issue` (medium confidence) conflicts with comment category `fix`. No `rnfinal=` marker is in the input. Register entry not checked or added (no writes). | Writer to confirm the category. |
| KAN-125 | not in input | not in input | D | Left in Review. Text-only decision (low confidence, no comment category) with Jira type `fix`. The supporting sentence is not in the input. | Writer to confirm Fixed issue (`fix`) and add `rnfinal=Fixed issue`, or give another category. |

**Writer's question list**

- **KAN-33**: The Jira type is Known issue, but a comment says Fixed issue. Add `rnfinal=Known issue` or `rnfinal=Fixed issue` to decide. If the category is Known issue and the summary or description starts with "Fixed" or "Resolved", reword the opening too, or the Story stays in Review.
- **KAN-125**: The category was inferred from the text only, as Fixed issue (low confidence). Add `rnfinal=Fixed issue` to confirm, or give the category that fits.

**Counts**

- Resolved: 0
- Fixed and re-synced: 0 (no "not applied" items, so no re-sync ran)
- Waiting for the writer: 2 (KAN-33, KAN-125)
- Errors: 0
