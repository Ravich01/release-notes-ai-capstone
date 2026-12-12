---
description: Apply one SME feedback PDF in smefeed/ to Jira, then rebuild the outputs
argument-hint: <pdf-file-name>
---

From the repo root, run `bash src/update-outputs.sh --smefeed $ARGUMENTS` and report the result, including any ticket that was not moved and why. A PDF already listed in smefeed/processed-pdfs.json is skipped.
