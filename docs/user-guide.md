# User Guide: Northwind Release Notes Application

This guide explains how to use the application day to day. For setup, the architecture, and the pipeline design, see [README.md](../README.md).

## 1. What the application does

It turns release-note items from Jira into release-note pages for each product module. Jira holds the item status and the writer's decisions. The application reads that state and builds:

- one markdown file and one HTML page per view (Complete, Review, Draft, SME Feedback)
- a live Complete page
- an entry page (`rnitems.html`) with search across all items

Nothing is published automatically. Writers decide the category and approve the wording.

## 2. Who does what

| Role | Main tasks |
|---|---|
| Writer | Reads the Review page, confirms categories, rephrases incomplete sentences, and adds the markers described in section 5 |
| Engineer or content owner | Adds new items (section 4) and runs the update command |
| Reviewer | Checks the Incomplete Sentences section and the Review pages |

## 3. Running the application

Run these commands from the repository root in **Git Bash**. They need Python and the `claude` CLI on the PATH.

| Command | What it does | Jira changes |
|---|---|---|
| `bash src/update-outputs.sh` | Full update: imports inputbase items, syncs every Jira Story, applies fixes, and rebuilds all markdown and HTML | Yes |
| `bash src/update-outputs.sh --existing-only` | Syncs only Stories that changed in Jira since the last sync, then rebuilds. Creates no tickets | Yes (existing Stories only) |
| `bash src/update-outputs.sh --new-only` | Creates Jira Stories for new changes only, then rebuilds | Yes (new Stories) |
| `bash src/update-outputs.sh --pdf-complete` | Full update, then replaces `outputs/consolid_pdf/consolidcomplete.pdf` | Yes |
| `bash src/update-outputs.sh --pdf-review` | Full update, then replaces `outputs/consolid_pdf/consolidreview.pdf` | Yes |
| `bash src/update-outputs.sh --pdf-smefeedback` | Full update, then replaces `outputs/consolid_pdf/consolismefeedback.pdf` | Yes |
| `bash src/generate-pdf.sh complete` | Generates the Complete PDF from current consolidated Markdown | No |
| `bash src/generate-pdf.sh review` | Generates the Review PDF from current consolidated Markdown | No |
| `bash src/generate-pdf.sh smefeedback` | Generates the SME Feedback PDF from current consolidated Markdown | No |
| `bash src/update-html.sh` | Rebuilds the HTML pages from the current markdown and opens them in Chrome. No Jira calls | No |

Notes:

- PDF commands run the normal update, including Jira sync and Markdown/HTML rebuild, then generate the selected PDF. They require Google Chrome or Chromium and create PDFs only for Complete, Review, or SME Feedback; there is no Draft PDF.
- The `src/generate-pdf.sh` commands refresh HTML using the current consolidated Markdown and generate the selected PDF without syncing Jira or changing the Markdown files.
- To generate a PDF without running the Jira update, first rebuild HTML with `bash src/update-html.sh`, then run `python src/render-pdf.py complete`, `python src/render-pdf.py review`, or `python src/render-pdf.py smefeedback`.
- Type the option exactly. For example, `--existing-only` must not have a trailing character such as `~`. An unknown option stops the script with an error.
- After a full run, the Incomplete Sentences section and the grammar findings reflect that run. The `--existing-only` run refreshes only the Jira statuses it checks.
- Chrome is optional. If Chrome is not found, `update-html.sh` still rebuilds the pages and prints a warning.

Details of what each step does are in README.md under "What `update-outputs.sh` does".

## 4. Adding new release-note items

| Source | How to add it |
|---|---|
| `samples/inputbase` (Heading blocks or Markdown sections) | Add the item to the file. The next update imports it. Incomplete items go to Review |
| Confluence release-note items page | Ask Claude to add the Confluence items. The page is written to `samples/rag/confluence-2612rnitems.md`, then `bash src/update-outputs.sh --confluence` creates Stories for the new changes |
| PDF files in `samples/pdf-inputs/` | Ask Claude to add the PDF items. Then run `bash src/update-outputs.sh --pdf <name>` (for example `--pdf ERN2`) |
| Other software (MCP intake server) | Changes are added through `release-notes-intake`. See README.md, "Intake MCP server" |

After any addition, run a full update so Jira Stories are created and the outputs are rebuilt.

## 5. Writer actions

Writers add markers in the Jira description or in a comment. The application reads them. Only writers add these markers; the updater never writes them.

| Marker or action | Where | Effect |
|---|---|---|
| `rnfinal=<category>` | Description or comment | Sets the final category. The newest marker wins over the `Type:` line. Accepted categories: New feature, Dropped feature, Improvement, Known issue, Fixed issue (variants such as "known issues" are also accepted) |
| `rephrase=true` | Description | Confirms that a rephrased sentence is correct. The item is removed from the Incomplete Sentences section |
| `<b>text</b>` in the `Summary:` line | Description | The text between the tags is bold in the outputs. Nothing else is bold |

Categories and their meaning:

| Category | Use it for |
|---|---|
| New feature | A new capability |
| Dropped feature | A capability removed |
| Improvement | An enhancement to existing behaviour |
| Known issue | A problem that is not yet fixed |
| Fixed issue | A problem that has been fixed |

## 6. Reading the outputs

Open `outputs/consolid_html/rnitems.html` first. It is the entry page.

- **Search box:** searches every item across all views. Click a result to open its page at that product section.
- **Cards:** Complete, In Review, In Draft, and SME Feedback Waiting.
- **Live complete page:** `livecomplete.html`, with Jira links on the Fixed and Known Issues sections.

Each page has:

- a **search box** that filters the items on that page
- **Expand all** and **Collapse all** buttons
- one collapsible section per product module

The **Review** page (`consolidreview.html`) also has an **Incomplete Sentences and Grammar Checks** section, after the product sections. It lists each Review item that:

- ends in a word that cannot finish a sentence (for example "...while." or "...during.")
- has no main verb
- fails the grammar or spelling check (capital letter, final full stop, text after "Action:", or a word in `spelling.csv`)
- was reported by the updater's grammar check (saved to `build-tmp/grammar-check.json` on full runs)

Items with `rephrase=true` are left out. The same list is saved to `outputs/incomplete-sentences.json`, grouped by module, for reference.

Markdown copies are in `outputs/consoli_md/` (the consolidated files) and `outputs/sample-md/sample-N/` (one set per sample).

## 7. Jira rules the application enforces

These are set in `.claude/skills/skills.md`. The updater applies them on each full run.

- **Status:** Incomplete items go to Review. High-priority Stories go to Review when created.
- **Due dates:** No due date may be later than 21 December 2026. High-priority Stories must be due by 18 December 2026.
- **Headings:** Each Story's heading must be unique in the KAN project.
- **Summary line:** Each Story's description must have a `Summary:` line. A missing final full stop is added automatically.

## 8. Troubleshooting

| Symptom | Cause and fix |
|---|---|
| `Unknown option: ...` | The option is mistyped. Use `--existing-only`, `--new-only`, `--confluence`, `--pdf <name>`, `--pdf-complete`, `--pdf-review`, or `--pdf-smefeedback` exactly |
| `Google Chrome or Chromium is required to generate PDFs.` | Install Chrome or Chromium, then rerun the selected `--pdf-*` command |
| `Missing samples/rag/<name>.md` | The PDF or Confluence text has not been written yet. Ask Claude to write it first |
| `WARNING: release-notes-updater exited with status ...` | The Jira step failed. The outputs were still rebuilt from the last known Jira state. Run the update again |
| A rephrased item still appears in the section | The Jira description does not contain `rephrase=true`, or the cache was not refreshed. Add the marker, then run a full update |
| A new Jira change does not show in the outputs | Run a full update, not `--existing-only`, so new tickets are created |
| Chrome does not open | Chrome is not installed in the default location. The pages are still built; open `outputs/consolid_html/rnitems.html` directly |

## 9. Where to look for more

- [README.md](../README.md): setup, architecture, the update steps in detail, the intake server, and the guardrail monitor
- `.claude/skills/skills.md`: the Jira rules
- `.claude/skills/release-note-categories/SKILL.md`: how categories are chosen
- `.claude/skills/release-notes-style/`: house style and `spelling.csv`
- `handycommands`: the commands used most often
