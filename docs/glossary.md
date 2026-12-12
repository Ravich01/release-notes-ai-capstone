# Glossary: team terms, Jira statuses and file names

Use this list when a term in a request, a file or a Jira field could mean more than one thing. The left column is what people say; the right column is the exact value the pipeline uses.

## Jira statuses (project KAN)

| Team term | Exact Jira status | Notes |
|---|---|---|
| SME feedback (feedback the SME has given: changed text, a highlight or a comment), SME note, SMENote | `SMEFeedback` (status id 3) | The status for a ticket that carries SME feedback. There is no status named "SMENote". Requests that say SMENote mean SMEFeedback. |
| Review | `Review` | A writer decides the category or completes the item here. |
| Completed | `Completed` | Shown in the complete output. |
| To Do | `To Do` | Starting status for new Stories. |

Any status can move to any other status. Common paths: Review or Completed → SMEFeedback is one step (transition id 21). To Do → SMEFeedback goes through Review: transition 51 (Review), then transition 21 (SMEFeedback). SMEFeedback → Completed is transition id 41, used when the writer or the user asks.

## Markers written by people, not agents

| Marker | Where | Meaning |
|---|---|---|
| `rnfinal=<category>` | Jira comment or description | The writer's final release-notes category. |
| `smenote=true` (any case, for example `SMENote=True`) | Jira comment or description | Optional. The SME note for this ticket is recorded. No status move requires it. |

## Files and folders

| Name | What it is |
|---|---|
| `outputs/consoli_md/consolismefeedback.md` | The consolidated SME feedback page. Generated; do not edit by hand. |
| `outputs/consolid_html/consolismefeedback.html` | HTML of the same page. |
| `smefeed/` | SME feedback PDFs and the findings report (`smefeedback.md`). |
| `smefeed/processed-pdfs.json` | PDF file names already applied to Jira. A name listed here is not checked again. |
| `smenote/` | SME note marker notes (see `smenote/README.md`). |
| `rag/` | Text from PDF and Confluence release-note items. Ingested into the changes files; do not put SME feedback PDFs here. |
| `handycommands` | Plain list of run commands. The same commands are also available as slash commands in `plugins/release-notes/commands/`. |

## Commands

| Slash command | Runs |
|---|---|
| `/release-notes:update-outputs` | `bash src/update-outputs.sh` |
| `/release-notes:update-existing` | `bash src/update-outputs.sh --existing-only` |
| `/release-notes:smefeed <pdf-name>` | `bash src/update-outputs.sh --smefeed <pdf-name>` |
