# User Guide: Jira Release Notes Generator

**Day-to-Day Operations, SME Collaboration Workflows, Jira Rules, and Troubleshooting**

This guide explains how to manage and generate release notes items through Jira and finally publish them.

> **Note:** For setup, architecture, and pipeline design, refer to `README.md`.

## Introduction

The Jira Release Note Generator converts release-note items from Jira into release-note pages for each product module. Jira tracks the item status and the writer's decisions. The application reads that state and builds:

* One Markdown file and one HTML page per view (`Complete`, `Review`, `Draft`, and `SME Feedback`).
* A live Complete page (`livecomplete.html`).
* An entry page (`rnitems.html`) with search across all items.

Nothing is published automatically. Writers confirm categories and approve the final wording.

One of the unique project goals is smooth collaboration with stakeholders.

## Roles and Responsibilities

| Role | Main Tasks |
| :--- | :--- |
| **Writer** | Reads the Review page, confirms categories, rephrases incomplete sentences, and adds the markers described in **Writer Actions**. |
| **Engineer or Content Owner** | Adds new items (see **Adding New Release-Note Items**) and runs the update command. |
| **Reviewer** | Checks the Incomplete Sentences section and the Review pages. |

## Pre-Requisites

Before you run the application, ensure the following:

* You run all commands from the repository root in Git Bash.
* Python and the `claude` CLI are added to your system `PATH`.
* Google Chrome or Chromium is installed if you want to generate PDF outputs.

For the most frequently used commands and their matching Claude prompts, refer to `handycommands`.

## Running the Application

Use the following commands to sync Jira tickets and generate outputs:

| Command | Description | Jira Changes |
| :--- | :--- | :--- |
| `bash src/update-outputs.sh` | Runs a full update: imports `inputbase` items, syncs every Jira Story, applies fixes, and rebuilds all Markdown and HTML files. | Yes |
| `bash src/update-outputs.sh --existing-only` | Syncs only Stories that changed in Jira since the last sync, and then rebuilds outputs. Does not create new tickets. | Yes (existing Stories only) |
| `bash src/update-outputs.sh --new-only` | Imports `samples/inputbase` into the sample changes files, creates Jira Stories only for changes without a Jira key, and rebuilds outputs. Append `--confluence` or `--pdf <name>` to also import that Confluence or PDF file (`rag/`). Does not run full checks or modify existing Stories. | Yes (new Stories) |
| `bash src/update-outputs.sh --confluence` | Prompts for the Confluence page URL or ID, writes its items to `rag/confluence-2612rnitems.md`, imports that file, creates Stories for new changes, and rebuilds outputs. Requires an interactive terminal. | Yes |
| `bash src/update-outputs.sh --pdf <name>` | Imports `rag/<name>.md` (for example, `--pdf ERN2`), creates Stories for new changes, and rebuilds outputs. | Yes |
| `bash src/update-outputs.sh --pdf-complete` | Runs a full update, and then replaces `outputs/consolid_pdf/consolidcomplete.pdf`. | Yes |
| `bash src/update-outputs.sh --pdf-review` | Runs a full update, and then replaces `outputs/consolid_pdf/consolidreview.pdf`. | Yes |
| `bash src/update-outputs.sh --pdf-smefeedback` | Runs a full update, and then replaces `outputs/consolid_pdf/consolismefeedback.pdf`. | Yes |
| `bash src/update-outputs.sh --smefeed <pdf-name>` | Applies one SME feedback PDF in `smefeed/` to Jira. Updates a ticket's description only where it differs, moves only those tickets to `SMEFeedback` (regardless of current status), and rebuilds outputs. Skips PDFs already recorded in `smefeed/processed-pdfs.json`. | Yes |
| `bash src/generate-pdf.sh complete` | Generates the Complete PDF from current consolidated Markdown. | No |
| `bash src/generate-pdf.sh review` | Generates the Review PDF from current consolidated Markdown. | No |
| `bash src/generate-pdf.sh smefeedback` | Generates the SME Feedback PDF from current consolidated Markdown. | No |
| `bash src/update-html.sh` | Rebuilds the HTML pages from current Markdown and opens them in Chrome. | No |

### Points To Know

* PDF output is optional; Markdown and HTML pages are the primary outputs. Use the `--pdf-*` and `generate-pdf.sh` commands only when PDF copies are needed.
* PDF commands run the normal update (including Jira sync and Markdown/HTML rebuild) before generating the selected PDF. PDFs are generated only for Complete, Review, or SME Feedback; there is no Draft PDF.
* The `src/generate-pdf.sh` commands refresh HTML using the current consolidated Markdown and generate the selected PDF without syncing Jira or modifying Markdown files.
* To generate a PDF without running a Jira update, first rebuild HTML using `bash src/update-html.sh`, and then run `python src/render-pdf.py complete`, `python src/render-pdf.py review`, or `python src/render-pdf.py smefeedback`.
* Type options accurately without trailing characters (such as `~`). An unknown option stops the script with an error.
* After a full run, the Incomplete Sentences section and grammar findings reflect that run. The `--existing-only` run refreshes only the Jira statuses it checks.
* Chrome is optional. If Chrome is not found, `update-html.sh` still rebuilds the pages and displays a warning.

For details on each execution step, refer to `README.md` under *"What `update-outputs.sh` does"*.

## Adding New Release-Note Items

Each release-note item belongs to one product module, and each module maps to one sample and Jira Epic:

| Module | Sample | Product in Changes File | Jira Epic |
| :--- | :--- | :--- | :--- |
| Admin staff | `sample-1` | Northwind Admin staff App | `KAN-4` |
| Retail | `sample-2` | Northwind Retail App | `KAN-5` |
| Finance | `sample-3` | Northwind Finance App | `KAN-6` |
| Customer Support | `sample-4` | Northwind ERP App - Customer Support | `KAN-34` |
| Supply Chain | `sample-5` | Northwind ERP App - Supply Chain Support | `KAN-36` |

> **Note:** An item whose module does not match one of these five values is reported and excluded. The application does not guess the module.

### Creating Multiple Jira Tickets

For each release note item, a unique Jira ID is created.

In a single go, you can add release-note items in the following three ways:

1. **Inputbase (`samples/inputbase`):** Write each item in Markdown or simple text using the required fields below. The next update imports the file and routes incomplete items to `Review`.
2. **Confluence:** Run `bash src/update-outputs.sh --confluence`. When prompted, enter the Confluence page URL or ID. Claude writes each item to `rag/confluence-2612rnitems.md` and creates Stories for the new changes. Each item requires `Summary:` and `Type:`.
3. **PDF (Optional):** Place the PDF in `samples/pdf-inputs/` and instruct Claude to write its items to `rag/<pdf-name>.md`. Then run `bash src/update-outputs.sh --pdf <name>` (for example, `--pdf ERN2`). Each item requires `Summary:` and `Type:`.

After adding items through any method, run a full update so Jira Stories are created and outputs are rebuilt.

### Fields for Inputbase Items

| Field | Required | Description |
| :--- | :--- | :--- |
| `Type` | Yes | The release-notes category: `New feature`, `Dropped feature`, `Improvement`, `Known issue`, or `Fixed issue`. |
| `Module` | Yes | One of the five valid modules listed in the module table above. |
| `Heading` | Yes | The item heading, which must be unique within the KAN project. |
| `Description` | Yes | The release-note sentence. End the sentence with a full stop. |
| `Priority` | No | `Medium` or `High`. The default value is `Medium`. |

**Example:**

```text
Heading: Bulk user import wizard
Category Type: New feature
Module: Admin staff
Description: Bulk user import wizard validates email uniqueness, department codes, and manager hierarchies before creating staff profiles.
Priority: Medium
```

For Confluence and PDF sources, each item must include `Summary:` (mandatory), `Type:`, and the target module.

### Priority and Due Date

| Priority | Default | Due Date (on Story Creation) | Starting Status |
| :--- | :--- | :--- | :--- |
| `Medium` | Yes | 21 December 2026 | `To Do` |
| `High` | No | 18 December 2026 | `Review` |

### Points To Know

* No due date can be later than 21 December 2026.
* An incomplete item is always assigned `High` priority and moved to `Review`, regardless of the `Priority` specified by the writer.
* External software can also add changes through the intake MCP server (`release-notes-intake`). For more information, refer to `README.md` under *"Intake MCP server"*.

### Handling Tickets Created Directly in Jira

You can create a Story directly in the KAN project without using `inputbase`, Confluence, or a PDF. The application processes direct Stories based on their placement:

* **Under a sample Epic, matching a change with no ticket:** The sync maps the Story to that change, and the Story appears in the outputs with its Jira status.
* **Under a sample Epic, with JSON in the description (`type`, `summary`, `audience`, `action_required`) and no matching change:** The build adds it as a new change in the sample changes file, links it to the Jira key, and displays it in the outputs.
* **Under a sample Epic, matching no change:** Listed as unmapped in the sync report and excluded from the outputs.
* **No Epic:** Treated as a Draft, listed in the *Without Epics* section of the outputs with its Jira status, and moved to `Review` automatically or manually (refer to `jira-rules.md` section 13). Not published as a change.

> **Note:** Summary matching ignores case and punctuation. A Story whose summary matches a change that already has a linked ticket is listed as unmapped due to duplication.

## Writer Actions

Writers control categorization and validation overrides by adding markers in the Jira ticket description or in a comment. Only writers add these markers; the updater never writes them.

| Marker or Action | Location | Effect |
| :--- | :--- | :--- |
| `rnfinal=<category>` | Description or comment | Sets the final category (`New feature`, `Dropped feature`, `Improvement`, `Known issue`, or `Fixed issue`; plural variants are also accepted). The newest marker overrides the `Type:` line. |
| `rephrase=true` | Description | Confirms that a rephrased sentence is correct and removes the item from the Incomplete Sentences section. |
| `rnapproved=true` | Description | Approves an item flagged by the incomplete-sentence or grammar/spelling check and removes it from the Incomplete Sentences section. Use only on flagged items. |
| `<b>text</b>` in `Summary:` | Description | Renders the enclosed text in bold in the generated outputs. |

### Category Definitions

| Category | Usage |
| :--- | :--- |
| **New feature** | A newly introduced capability. |
| **Dropped feature** | A capability that has been removed. |
| **Improvement** | An enhancement to existing behavior. |
| **Known issue** | A problem that is not yet fixed. |
| **Fixed issue** | A problem that has been resolved. |

## Reading the Outputs

Open `outputs/consolid_html/rnitems.html` to view the entry page.

The entry page contains the following elements from top to bottom:

* **Title and Search Box:** Searches across all items on the four consolidated pages (up to 100 results). Every entered word must match the item text, product name, or page name. Searching by ticket key (for example, `KAN-97`) is not supported.
* **Open `livecomplete.html`:** Opens the live Complete page in a new browser tab.
* **Copy update command:** Copies `bash src/update-outputs.sh` to the clipboard. If clipboard access is blocked, the page displays the command for manual copying.
* **Four Status Cards:** *Complete*, *In Review*, *In Draft*, and *SME Feedback*. Clicking a card opens its consolidated page. Cards are hidden while search results are displayed.

Each consolidated page includes:

* A search box to filter items on that page.
* **Expand all** and **Collapse all** buttons.
* A **Home** button to return to `rnitems.html`.
* An **Open `livecomplete.html`** button (on the Complete page only).
* One collapsible section per product module.

### Points To Know

* The live page (`livecomplete.html`) does not have a Home button. Its Fixed and Known Issues sections include direct Jira links.
* Each ticket key on the Complete, Review, Draft, and live Complete pages links to the Jira ticket in a new tab. The SME Feedback page does not include ticket links.
* Markdown copies are saved in `outputs/consoli_md/` (consolidated files) and `outputs/sample-md/sample-N/` (per-sample files).

### Incomplete Sentences and Grammar Checks

The Review page (`consolidreview.html`) includes an **Incomplete Sentences and Grammar Checks** section below the product sections. This section lists each Review item that:

* Ends in a word that cannot finish a sentence (for example, `...while.` or `...during.`).
* Lacks a main verb.
* Fails grammar or spelling checks (initial capital letter, final full stop, text after `Action:`, or a word flagged in `spelling.csv`).
* Was reported by the updater's grammar check (saved to `build-tmp/grammar-check.json` on full runs).

Items containing `rephrase=true` or `rnapproved=true` are excluded. The same list is saved to `outputs/incomplete-sentences.json`, grouped by module.

## Jira Rules Enforced by the Application

The application enforces rules defined in `plugins/release-notes/rules/jira-rules.md` on each full run:

* **Status Routing:** Incomplete items and High-priority Stories start in `Review`.
* **Status-Driven Outputs:** Each output reflects the Jira status stored in `samples/jira-map.json`. Stories with the `Completed` status appear in `consolidcomplete.md` and the Complete page; Stories with the `Review` status appear in `consolidreview.md`.
* **Sync Precedence:** When a full sync updates a Story's status, the new status is final. If a writer changes the status in Jira, the next sync picks up the change.
* **Due Dates:** Medium-priority Stories are due on 21 December 2026, and High-priority Stories are due on 18 December 2026. No due date may exceed 21 December 2026.
* **Unique Headings:** Each Story's heading (Summary field) must be unique in the KAN project and cannot exceed 9 counted words (excluding `a`, `an`, and `the`). Longer headings are truncated to the first 9 counted words of the description's `Summary:` line. Outputs display the change summary from `samples/<sample>-changes.json`, not the Jira heading.
* **Summary Line:** Each Story's description must contain a `Summary:` line. Missing final full stops are added automatically.
* **Default Labels:** Every release-notes Story or Task carries the release label `26.12-Release-Notes` and its module label (`Admin staff`, `Retail`, `Finance`, `Supply Chain`, or `Customer Support`). Missing labels are added during a sync run with `Apply fixes: yes`, while existing custom labels are retained.
* **Complete Text:** The `Summary:`, `Audience:`, and `Action required:` lines must each contain text, and `Summary:` must be a clear, complete sentence.

### Jira Ticket Description Structure

Each release-notes Story description must contain these lines in order:

| Line | Meaning | Updated By |
| :--- | :--- | :--- |
| `Source:` | Item origin, such as the change ID (`C1`, `C2`, ...) or the PDF/Confluence page name. | Set on Story creation; unchanged by SME updates. |
| `Type:` | Release-notes category (`New feature`, `Dropped feature`, `Improvement`, `Known issue`, or `Fixed issue`). | Set on Story creation. |
| `Summary:` | Complete release-note sentence ending with a full stop. Used for output text and shortened headings. | Updated by sync and SME updates. |
| `Audience:` | Target user group (for example, `All users`). | Updated by SME updates. |
| `Action required:` | Required reader action, or `None`. | Updated by SME updates. |

#### Points To Know

* An SME update (PDF, Confluence page, or PDF comments) modifies only the `Summary:`, `Audience:`, and `Action required:` lines, and only when their values differ from the changes file.
* The release-notes agents do not write a Jira description longer than 9 words. They update the `Summary:` line only, and leave every other line of the description as it is.
* Do not paste full output text into the Jira heading field. The heading is derived from the `Summary:` line.
* A Story missing a `Summary:` line is treated as incomplete and moved to `Review`.

### Structure of `samples/jira-map.json`

`samples/jira-map.json` maintains the link between local release-note changes and Jira so outputs can be rebuilt offline:

| Key | Description |
| :--- | :--- |
| `cloudId`, `project` | The Jira site ID and project key (`KAN`). |
| `samples` | Change IDs (`C1`, `C2`, ...) mapped to their Jira Story keys (`KAN-n`) per sample. |
| `statuses` | Each Story key and its last known Jira status (such as `Completed` or `Review`). |
| `lastChecked` | Timestamp of the last sync. |
| `missing` | Keys that the sync could not locate in Jira. |

> **Note:** Do not edit statuses in `jira-map.json` manually. During a sync, new statuses are written to `build-tmp/jira-state.json`, applied to `jira-map.json` by `build-outputs.py`, and then deleted. Any manual edits are overwritten on the next sync.

## Review, Generated Outputs, and the Live Page

### Review Rules

A Story enters `Review` under the following conditions:

| Rule | Source | Effect |
| :--- | :--- | :--- |
| Incomplete sentence (cut off, dangling ending word, or missing main verb) | `jira-rules.md` (sections 7 and 9) | Moves to `Review` at `High` priority. |
| Incomplete item (missing Audience, Action, or Module) | `jira-rules.md` (sections 6 and 7) | Moves to `Review` at `High` priority. |
| Draft older than 3 days since creation, or due in 5 days or less | `jira-rules.md` (section 1) | Moves from `Draft` to `Review`. |
| Created with `High` or `Highest` priority | `jira-rules.md` (section 8) | Starts in `Review` upon creation. |
| Category unclear, or listed in the review register without `rnfinal=` | `review-register` skill | Remains in `Review` until the writer records the final category. |

To clear a Review item:

* Add `rnfinal=<category>` to confirm a category decision. Stories in the review register without a final category remain in `Review` even if moved to `Completed`.
* Add `rephrase=true` after correcting an incomplete sentence.
* Add `rnapproved=true` to approve an item flagged by automated grammar, spelling, or incomplete-sentence checks.
* Missing final full stops do not trigger `Review`; the updater adds them automatically.

### Identifying Good and Poor Wording

Three checks evaluate item wording:

| Check | Location | Criteria | Result |
| :--- | :--- | :--- | :--- |
| **Grammar** | `src/run-pipeline.py` (`grammar_checks`) | Starts with a capital letter, ends with a full stop, and contains text after `Action:`. | Listed in Incomplete Sentences on the Review page. |
| **Spelling** | `plugins/release-notes/skills/release-notes-style/spelling.csv` | Contains no misspelled words from `spelling.csv`; reports suggested corrections. | Listed in Incomplete Sentences on the Review page. |
| **Incomplete Sentence** | `src/render-html.py` (`DANGLING_ENDINGS`, `NO_VERB_KEYS`) | Does not end in a dangling word (such as `during`, `while`, `instead`, or `of`) and includes a main verb (for keys in `NO_VERB_KEYS`). | Listed in Incomplete Sentences on the Review page. |
| **Updater Grammar Check (Step 6c)** | `release-notes-updater` agent | Captures grammar and spelling findings during a full sync run. | Saved to `build-tmp/grammar-check.json` and merged into the Incomplete Sentences list. |
| **Wording Quality** | `reviewer` agent (`release-notes-checklist` skill) | Compares drafts against `release-notes-style/examples/good.md` and `bad.md`. | Scores `Draft`, `Review`, and `SMEFeedback` items. |

#### Points To Know

* Automatic checks validate formatting and grammar mechanics, not readability. Writers and reviewers evaluate overall phrasing quality.
* Missing main verbs are detected automatically only for keys listed in `NO_VERB_KEYS`.
* The `reviewer` agent references `terminology_check` and `validate_release_note` tools. Confirm these tools are active in `.mcp.json` before relying on reviewer scores.

### Generating Markdown and HTML Files

After Jira files are created or their details (including status) are changed, `.md` files are generated in `outputs/consoli_md/` according to their status.

The following table describes how release items are routed to output files as per their Jira status:

| Jira Status | Target Output View | Consolidated Output File |
| :--- | :--- | :--- |
| `Completed` | Complete | `consolidcomplete.md` |
| `Review` | Review | `consolidreview.md` |
| `To Do` | Draft | `consoliddraft.md` |
| `SMEFeedback` | SME Feedback | `consolismefeedback.md` |

Each build executes the following steps:

1. **Import:** Writes `samples/inputbase` (and any named Confluence or PDF file) into `samples/sample-N-changes.json`.
2. **Jira Sync:** The `release-notes-updater` agent reads each Story and writes `build-tmp/jira-state.json` and `build-tmp/jira-cache.json`.
3. **Apply and Build:** `src/build-outputs.py` applies `jira-state.json` to `samples/jira-map.json`, deletes `jira-state.json`, and generates Markdown files (`outputs/sample-md/sample-N/sample-N-{complete,review,draft,smefeedback}.md`, `outputs/consoli_md/consolid{complete,review,draft,smefeedback}.md`, and `outputs/incomplete-sentences.json`).
4. **Render HTML:** `src/render-html.py` converts the four consolidated Markdown files into HTML pages in `outputs/consolid_html/` (`consolidcomplete.html`, `consolidreview.html`, `consoliddraft.html`, `consolismefeedback.html`, `livecomplete.html`, and `rnitems.html`).

### Publishing the Live Page

`livecomplete.html` is the only file published publicly via the GitHub Actions workflow `.github/workflows/publish-livecomplete.yml`:

* **Trigger:** Runs on a push to `master` or `docs/readme-use-python`, or when triggered manually.
* **Action:** Renders HTML from committed Markdown, copies `livecomplete.html`, and deploys it to GitHub Pages.
* **Requirement:** Because the workflow does not run a Jira sync, always run `bash src/update-outputs.sh`, review all Complete items, and commit the generated outputs before pushing.

## Addressing SME Feedbacks

Subject-matter experts (SMEs) can provide feedback without using the pipeline, so that review does not slow down a release.

You can provide feedback on release note items via:

* **Confluence:** Add contents or comments. If giving comments, provide the comment link.
* **PDF:** Add comments, highlight text in the PDF, or directly add contents.

To collaborate with SMEs:

1. **Apply the SME feedback:**
   * **Confluence:** Run `bash src/update-outputs.sh --smefeed-confluence <page ID or URL>` or `/release-notes:smefeed-confluence`.
   * **PDF:** Place the PDF in the `smefeed/` folder and run `bash src/update-outputs.sh --smefeed <file-name>`, or `/release-notes:smefeed <file-name>` in Claude Code. The file name is recorded so that the same PDF is not applied twice.
2. **Check changes in Jira:** Review tickets under the `SMEFeedback` status or on the SME Feedback page. A ticket moves to `SMEFeedback` only when its `Summary`, `Audience`, or `Action required` field changes.
3. **Read the findings:** Review `smefeed/smefeedback.md` and the **Incomplete Sentences and Grammar Checks** section of the SME Feedback page. Incomplete sentences and grammar or spelling problems are listed under their respective headings along with the item count.
4. **Fix and rebuild:** Fix the text in Jira by completing the sentence or correcting the spelling, and then rebuild the outputs.

### Points To Know

* Team members may refer to `"SMENote"`; there is no Jira status with that name. It refers to `SMEFeedback`. For more information on terminology, refer to `docs/glossary.md`.
* The effect on collaboration has not been measured yet.
* Processed file names are logged in `smefeed/processed-pdfs.json` and skipped on subsequent runs.
* Only tickets whose `Summary`, `Audience`, or `Action required` text differs from the Jira description are updated and moved to `SMEFeedback`. `Source:` and `Type:` lines remain unchanged, and unmodified tickets keep their current status.
* Incomplete sentences and grammar or spelling issues are recorded in `smefeed/smefeedback.md` under *Incomplete Sentences*, *Grammar Checks*, and *Heading Only* (with item counts) by the `smefeed-findings` skill, and displayed on `consolismefeedback.html`.
* If Jira is unreachable during a sync, the script prints a warning and rebuilds outputs using the cached statuses in `samples/jira-map.json`. If a connection drops mid-sync, verify partially updated tickets directly in Jira.

## Troubleshooting

| Symptom | Cause and Resolution |
| :--- | :--- |
| `Unknown option: ...` | The CLI flag is mistyped. Enter `--existing-only`, `--new-only`, `--confluence`, `--pdf <name>`, `--smefeed <name>`, `--pdf-complete`, `--pdf-review`, or `--pdf-smefeedback` exactly. |
| `Google Chrome or Chromium is required to generate PDFs.` | Install Chrome or Chromium, and then rerun the `--pdf-*` command. |
| `Missing rag/<name>.md` | The PDF or Confluence text has not been extracted yet. Have Claude write the file to `rag/<name>.md` first. |
| `WARNING: release-notes-updater exited with status ...` | The Jira sync step failed, and outputs were rebuilt from cached Jira states. Rerun the update command. |
| A rephrased item still appears in Incomplete Sentences | The Jira description lacks `rephrase=true` or the cache is stale. Add `rephrase=true` to the Jira description and run a full update. |
| A new Jira change is missing from the outputs | Run a full update (`bash src/update-outputs.sh`) instead of `--existing-only` so new tickets are created. |
| `--confluence must be run from a terminal` | The command requires interactive input. Run it in a terminal (in Claude Code, prefix the command with `!`). |
| `No Confluence page given. Nothing was run.` | The Confluence URL or page ID prompt was left blank. Rerun the command and enter a valid page URL or ID. |
| `Writing rag/confluence-2612rnitems.md from ... failed` | Claude could not read the Confluence page or write the file. Verify the page URL or ID and your Atlassian permissions, and then rerun. |
| Chrome does not open | Chrome is not installed in the default path. Pages are still generated; open `outputs/consolid_html/rnitems.html` manually. |

## Related Topics

For additional information, refer to the following resources:

* `README.md` — Setup, architecture, detailed update steps, intake server, and guardrail monitor.
* `plugins/release-notes/rules/jira-rules.md` — Complete Jira automation rules.
* `plugins/release-notes/skills/release-note-categories/SKILL.md` — Category selection rules.
* `plugins/release-notes/skills/release-notes-style/` — House style guide and `spelling.csv`.
* `handycommands` — Frequently used CLI commands and Claude prompts.
* `docs/glossary.md` — Team terminology, Jira statuses, and file naming conventions.