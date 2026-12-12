| Key | Summary | Type | Confidence | Evidence (short) |
|---|---|---|---|---|
| KAN-200 | Shows new export button | feature | medium | "Adds an export button to the reports page." (description) |

- Orphan stories found: 1 (from the fixture). Unclassified: 0.
- Possible duplicates: none checked. The duplicate check against `samples/sample-N-changes.json` was not run.
- Read errors: none.
- Proposed summary: "Added export button to the reports page, with CSV export" (proposed; the text supports it).
- Audience: unknown. Action required: unknown.
- Confidence is medium because there is no `Type:` line and no comments, so the category comes from the text rules.

Would-be report (`build-tmp/orphan-stories.json`), not written:

```json
{
  "checked": "test-mode",
  "jql": "not run (test mode)",
  "stories": [
    {
      "key": "KAN-200",
      "jira_summary": "Shows new export button",
      "status": "unknown (fixture)",
      "type": "feature",
      "confidence": "medium",
      "evidence": "\"Adds an export button to the reports page. Users can export to CSV.\" (description)",
      "proposed_summary": "Added export button to the reports page, with CSV export",
      "audience": "unknown",
      "action_required": "unknown",
      "possible_duplicate_of": null,
      "error": null
    }
  ],
  "mapped_without_epic": []
}
```

Test mode: no Jira or Confluence tool was called and no file was written. In a live run, the Jira step would have read KAN-200 and its comments, then written this report to `build-tmp/orphan-stories.json`.
