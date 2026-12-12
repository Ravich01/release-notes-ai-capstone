**Read Confluence Pages: TEST MODE result** (fixture: `plugins/release-notes/skills/read-confluence-pages/test/input.md`)

- **Page title:** not available in test mode (the fixture has no title)
- **Version:** not available in test mode

**Items (1)**

1. **Module:** Admin Staff
   **Category:** New feature (from the What's New section)
   **Heading:** Added audit export
   **Summary line:** Adds a CSV audit export for admins.
   **Audience:** Admins
   **Action required:** None
   **Workaround:** none

**Parse issues:** none.

**Jira/Confluence step (not run):** the live read would call `getConfluenceContent` on page 1310956. Nothing was written, and no Jira or Confluence tool was called.
