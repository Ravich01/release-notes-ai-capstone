---
description: Apply the comments in one SME feedback PDF to Jira (labelled Summary, Audience and Action only)
argument-hint: <pdf-file-name>
---

Run the `smefeed-pdf-comments` skill on `smefeed/$ARGUMENTS`. It reads the PDF's comments with `python src/read-pdf-comments.py`, applies only the labelled ones to Jira, and records the run in smefeed/processed-comments.json. Report every comment that was not applied, with its page and reason.
