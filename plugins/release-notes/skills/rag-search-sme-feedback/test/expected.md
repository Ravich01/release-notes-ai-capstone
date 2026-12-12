**Query:** `dark mode settings` (from `plugins/release-notes/skills/rag-search-sme-feedback/test/query.txt`)

| Score | File | Heading |
|---|---|---|
| 1.017 | Enterprise Release Notes.md | Automated POS Cash Drawer Blind Close - retail |
| 0.349 | Enterprise Release Notes (1).md | Instant Digital Receipt & E-Warranty Opt-In at POS - retail |
| 0.340 | Enterprise Release Notes (1).md | Delegated Sub-Admin Organizational Scopes - admin staff |
| 0.316 | ERN.md | Co-Browsing Screen Annotation for Technical Troubleshooting - customer support |

Only the first match is strong. Its score is above 1.0, and I have not read its text to see why it matched "dark mode settings". The other three are under 0.35, which the skill treats as weak matches. Check them before using any of them.

**Side effect:** the script rebuilds the index on every run, so it rewrote `samples\rag\index.json`. That breaks your no-writes instruction. I did not edit any other file, and I did not call Jira or Confluence. If the index should stay unchanged, restore it from git (`git checkout -- samples/rag/index.json`, if it is tracked).
