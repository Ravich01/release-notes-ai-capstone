---
description: Apply SME feedback from a Confluence page: read the page into smefeed/, then update Jira as for a PDF
argument-hint: <page ID or URL>
---

From the repo root, run `bash src/update-outputs.sh --smefeed-confluence $ARGUMENTS` and report the result, including any ticket that was not moved and why. A page already recorded in smefeed/processed-pdfs.json as confluence-<id>.md is skipped before it is read.
