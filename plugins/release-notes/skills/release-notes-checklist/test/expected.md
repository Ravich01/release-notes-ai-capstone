# Release Notes Checklist: Northwind 26.12

**Quality Score: 70% (7 of 10 pass)**

| # | Check | Result | Evidence |
|---|-------|--------|----------|
| 1 | Version present in the title | Pass | "Northwind 26.12 Release Notes" (line 1) |
| 2 | Date present in the title | Fail | The title has no date. |
| 3 | Breaking changes flagged at the top when any exist | Pass | No breaking changes are listed. |
| 4 | No banned terms | Pass | No `terms.csv` terms (login, log in, control panel) appear. |
| 5 | No ticket IDs | Fail | "NW-1042" appears on line 4. |
| 6 | No internal or wiki URLs | Pass | No URLs. |
| 7 | No placeholder text | Pass | No TODO, TBD, or XXX. |
| 8 | At least one section heading | Pass | "## What's New" (line 3). |
| 9 | Every bullet names who it affects in parentheses | Fail | Neither bullet (lines 4–5) has a parenthetical audience. |
| 10 | Every bullet ends with an action line | Pass | Both bullets end with "Action: None." |

Every claim above is traceable to the input file or to `terminology-guard/terms.csv`. The input does not state a ticket status, so the Draft/Review/SMEFeedback exception was not applied and the checklist was scored in full.
