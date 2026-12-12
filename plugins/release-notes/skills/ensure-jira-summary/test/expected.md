**ensure-jira-summary (TEST MODE): KAN-9 cannot be resolved from this fixture**

| Key | Sample | Change id | Result |
|---|---|---|---|
| KAN-9 | sample-1 | C3 | failed |

- **Why it failed:** The description has no `Summary:` line, so step 3b needs the Jira heading as the summary. The fixture has no heading field, so there is no source for the summary line.
- **Type:** Already present (`Type: Improvement`), so no Type line would be added.
- **Candidate text:** The fixture's `change_summary` is "Faster sign in on slow networks." The skill does not use that as the source, so I did not treat it as the summary. If the Jira heading matches it, the Jira step would prepend `Summary: Faster sign in on slow networks.` and a blank line before the existing description. The sample-1 `summary` for C3 would then be checked against that line.
- **Totals (test mode):** 0 fixed, 0 already ok, 0 skipped, 1 failed. No Jira or Confluence tool was called and no file was written.
