# User Guide: Northwind Release Notes Application

This guide explains how to use the application day to day. For setup, the architecture, and the pipeline design, see [README.md](../README.md).

## 1. What the application does

The application turns release-note items from Jira into release-note pages for each product module. Jira holds the item status and the writer's decisions. The application reads that state and builds:

- one markdown file and one HTML page per view (Complete, Review, Draft, SME Feedback)
- a live Complete page
- an entry page (`rnitems.html`) with search across all items

Nothing is published automatically. Writers decide the category and approve the wording.

### Project goal: smooth collaboration with SMEs

The goal is to make working with subject-matter experts (SMEs) smooth, so that review does not slow down a release. SMEs can give feedback without using the pipeline:

1. **Give feedback as a PDF or a Confluence page.** For a Confluence page, run `bash src/update-outputs.sh --smefeed-confluence <page ID or URL>` (or `/release-notes:smefeed-confluence`). The PDF route is below.
   **Give feedback as a PDF.** Put the PDF in `smefeed/` and run `bash src/update-outputs.sh --smefeed <file-name>`, or `/release-notes:smefeed <file-name>` in Claude Code. The file name is recorded, so the same PDF is not applied twice.
2. **Check what changed.** A ticket moves to SMEFeedback only when its Summary, Audience or Action changed. Look for it in Jira under the status SMEFeedback, or on the SME Feedback page.
3. **Read the findings.** Incomplete sentences and grammar or spelling problems are listed under their headings, with the count, in `smefeed/smefeedback.md` and in the Incomplete Sentences and Grammar Checks section of the SME Feedback page.
4. **Fix the text in Jira.** The writer completes the sentence or the spelling. Then rebuild the outputs.

Terms: the team may say "SMENote"; there is no Jira status with that name. It means SMEFeedback. `docs/glossary.md` lists the names.

The effect on collaboration has not been measured yet.

## 2. Who does what

| Role | Main tasks |
|---|---|
| Writer | Reads the Review page, confirms categories, rephrases incomplete sentences, and adds the markers described in section 5 |
| Engineer or content owner | Adds new items (section 4) and runs the update command |
| Reviewer | Checks the Incomplete Sentences section and the Review pages |

## 3. Running the application

Run these commands from the repository root in **Git Bash**. They need Python and the `claude` CLI on the PATH. The commands used most often, with the Claude prompts that go with them, are listed in [handycommands](../handycommands).

| Command | What it does | Jira changes |
|---|---|---|
| `bash src/update-outputs.sh` | Full update: imports inputbase items, syncs every Jira Story, applies fixes, and rebuilds all markdown and HTML | Yes |
| `bash src/update-outputs.sh --existing-only` | Syncs only Stories that changed in Jira since the last sync, then rebuilds. Creates no tickets | Yes (existing Stories only) |
| `bash src/update-outputs.sh --new-only` | Imports `samples/inputbase` into the sample changes files, creates Jira Stories only for changes that have no Jira key, then rebuilds. Add `--confluence` or `--pdf <name>` to also import that Confluence or PDF file (`rag/`). The command does not run the full checks or change existing Stories | Yes (new Stories) |
| `bash src/update-outputs.sh --confluence` | Asks for the Confluence page URL or ID, has Claude write its items to `rag/confluence-2612rnitems.md`, then imports that file and creates Stories for the new changes, then rebuilds. Needs a terminal | Yes |
| `bash src/update-outputs.sh --pdf <name>` (optional) | Imports `rag/<name>.md` (for example `--pdf ERN2`), creates Stories for the new changes, then rebuilds | Yes |
| `bash src/update-outputs.sh --pdf-complete` | Full update, then replaces `outputs/consolid_pdf/consolidcomplete.pdf` | Yes |
| `bash src/update-outputs.sh --pdf-review` | Full update, then replaces `outputs/consolid_pdf/consolidreview.pdf` | Yes |
| `bash src/update-outputs.sh --pdf-smefeedback` | Full update, then replaces `outputs/consolid_pdf/consolismefeedback.pdf` | Yes |
| `bash src/update-outputs.sh --smefeed <pdf-name>` | Applies one SME feedback PDF in `smefeed/` to Jira. Changes a ticket's description only where it differs, moves only those tickets to SMEFeedback (whatever their status), then rebuilds. A PDF already in `smefeed/processed-pdfs.json` is skipped | Yes |
| `bash src/generate-pdf.sh complete` | Generates the Complete PDF from current consolidated Markdown | No |
| `bash src/generate-pdf.sh review` | Generates the Review PDF from current consolidated Markdown | No |
| `bash src/generate-pdf.sh smefeedback` | Generates the SME Feedback PDF from current consolidated Markdown | No |
| `bash src/update-html.sh` | Rebuilds the HTML pages from the current markdown and opens them in Chrome. No Jira calls | No |

Notes:

- PDF output is optional. The Markdown and HTML pages are the main outputs. The `--pdf-*` and `generate-pdf.sh` commands are needed only when you want PDF copies.
- PDF commands run the normal update, including Jira sync and Markdown/HTML rebuild, then generate the selected PDF. They require Google Chrome or Chromium and create PDFs only for Complete, Review, or SME Feedback; there is no Draft PDF.
- The `src/generate-pdf.sh` commands refresh HTML using the current consolidated Markdown and generate the selected PDF without syncing Jira or changing the Markdown files.
- To generate a PDF without running the Jira update, first rebuild HTML with `bash src/update-html.sh`, then run `python src/render-pdf.py complete`, `python src/render-pdf.py review`, or `python src/render-pdf.py smefeedback`.
- Type the option exactly. For example, `--existing-only` must not have a trailing character such as `~`. An unknown option stops the script with an error.
- After a full run, the Incomplete Sentences section and the grammar findings reflect that run. The `--existing-only` run refreshes only the Jira statuses it checks.
- Chrome is optional. If Chrome is not found, `update-html.sh` still rebuilds the pages and prints a warning.

Details of what each step does are in README.md under "What `update-outputs.sh` does".

## 4. Adding new release-note items

Each release-note item belongs to one module, and each module is one sample:

| Module | Sample | Product in the changes file | Jira epic |
|---|---|---|---|
| Admin staff | `sample-1` | Northwind Admin staff App | KAN-4 |
| Retail | `sample-2` | Northwind Retail App | KAN-5 |
| Finance | `sample-3` | Northwind Finance App | KAN-6 |
| Customer Support | `sample-4` | Northwind App - Customer Support | KAN-34 |
| Supply Chain | `sample-5` | Northwind App - Supply Chain Support | KAN-36 |

An item whose module does not match one of these five is reported and left out. The application does not guess the module.

There are three ways to add an item:

| Option | Source | How to add it |
|---|---|---|
| 1. Inputbase | `samples/inputbase` (Markdown format, see below) | Write each item in the file with the fields below. The next update imports it. Incomplete items go to Review |
| 2. Confluence | A Confluence release-note page, named by the user (URL or page ID) | Run `bash src/update-outputs.sh --confluence`. The script asks for the page URL or ID, Claude writes each item into `rag/confluence-2612rnitems.md`, then the script creates Stories for the new changes. Each item needs a `Summary:` and a `Type:` |
| 3. PDF (optional) | A PDF named by the user, placed in `samples/pdf-inputs/`. Not needed for a normal update | Give Claude the PDF. Claude writes its items to `rag/<pdf-name>.md`, then run `bash src/update-outputs.sh --pdf <name>` (for example `--pdf ERN2`). Each item needs a `Summary:` and a `Type:` |

After any addition, run a full update so Jira Stories are created and the outputs are rebuilt.

### Fields for each item

For the inputbase option, the writer describes each release-note item in Markdown with these fields:

| Field | Required | Meaning |
|---|---|---|
| `Type` | Yes | The release-notes category: New feature, Dropped feature, Improvement, Known issue, or Fixed issue |
| `Module` | Yes | One of the five modules in the table above. This chooses the sample |
| `Heading` | Yes | The item's heading, which must be unique in the KAN project |
| `Description` | Yes | The release-note sentence. End it with a full stop |
| `Priority` | No | `Medium` or `High`. The default is `Medium` |

Example:

```markdown
Heading: Bulk user import wizard
Category Type: New feature
Module: Admin staff
Description: Bulk user import wizard validates email uniqueness, department codes, and manager hierarchies before creating staff profiles.
Priority: Medium
```

For the Confluence and PDF options, each item must have a `Summary:` (mandatory) and a `Type:`. The module is still needed to pick the sample.

### Priority and due date

| Priority | Default | Due date (set when the Story is created) | Starting status |
|---|---|---|---|
| Medium | Yes | 21 December 2026 | To Do |
| High | No | 18 December 2026 | Review |

No due date may be later than 21 December 2026. An incomplete item is always High priority and goes to Review, whatever `Priority` the writer gives.

Other software can also add changes through the intake MCP server (`release-notes-intake`). This is not one of the three options above. See README.md, "Intake MCP server".

### Tickets created directly in Jira

A Story can also be created directly in the KAN project, without going through inputbase, Confluence or a PDF. How it is handled depends on where it is placed:

| Where the Story is | What happens |
|---|---|
| Under a sample's epic (for example KAN-5 for Retail), and its summary matches a change that has no ticket | The sync maps it to that change. The Story appears in the outputs with its Jira status |
| Under a sample's epic, with the change written as JSON in its description (`type`, `summary`, `audience`, `action_required`), and no existing change with that summary | The build adds it as a new change in the sample's changes file, linked to this Jira key. The Story appears in the outputs |
| Under a sample's epic, and its summary matches no change | Listed as unmapped. The Story does not appear in the outputs, and the sync report shows it |
| No epic | Draft, listed in the "Without Epics" section of the outputs with its Jira status. Moves to Review automatically or manually (`jira-rules.md` section 13). Not published as a change |

A directly created Story follows the same status rules as any other Story (section 8). Matching ignores case and punctuation, so the summary needs the same words as the change, not the same spelling of every character. A Story whose summary matches a change that already has a ticket is not mapped. The build lists it as unmapped, with the duplicate as the reason.

## 5. Writer actions

Writers add markers in the Jira description or in a comment. The application reads them. Only writers add these markers; the updater never writes them.

| Marker or action | Where | Effect |
|---|---|---|
| `rnfinal=<category>` | Description or comment | Sets the final category. The newest marker wins over the `Type:` line. Accepted categories: New feature, Dropped feature, Improvement, Known issue, Fixed issue (variants such as "known issues" are also accepted) |
| `rephrase=true` | Description | Confirms that a rephrased sentence is correct. The item is removed from the Incomplete Sentences section |
| `rnapproved=true` | Description | Approves an item that the incomplete-sentence or grammar/spelling check flagged. The item is removed from the Incomplete Sentences section. Use it only for flagged items; it has no effect on other items |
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

Open `outputs/consolid_html/rnitems.html` first. This is the entry page.

The entry page is laid out from top to bottom as follows:

- **Title and search box:** the search box covers every item on the four consolidated pages. Type one or more words; every word must match the item text, the product name or the page name. Each result shows its page and product, and links to that item in its product section. Only the first 100 results are shown. Searching by ticket key (for example `KAN-97`) does not find items yet.
- **Open livecomplete.html:** opens the live Complete page in a new tab.
- **Copy update command:** copies `bash src/update-outputs.sh` to the clipboard, so you can paste it into a terminal in the repo folder. If the clipboard is blocked, the page shows the command to copy by hand.
- **Four cards:** Complete, In Review, In Draft and SME Feedback Waiting. Each card opens its consolidated page. The cards are hidden while a search is shown.

Each consolidated page has:

- a **search box** that filters the items on that page
- **Expand all** and **Collapse all** buttons
- a **Home** button that returns to the entry page (`rnitems.html`)
- an **Open livecomplete.html** button, on the Complete page only
- one collapsible section per product module

The live page (`livecomplete.html`) has no Home button. Its Fixed and Known Issues sections have Jira links.

The **Review** page (`consolidreview.html`) also has an **Incomplete Sentences and Grammar Checks** section, after the product sections. This section lists each Review item that:

- ends in a word that cannot finish a sentence (for example "...while." or "...during.")
- has no main verb
- fails the grammar or spelling check (capital letter, final full stop, text after "Action:", or a word in `spelling.csv`)
- was reported by the updater's grammar check (saved to `build-tmp/grammar-check.json` on full runs)

Items with `rephrase=true` or `rnapproved=true` are left out. The same list is saved to `outputs/incomplete-sentences.json`, grouped by module, for reference.

Each ticket key on the Review page (for example KAN-87) is a link that opens the Jira ticket in a new tab. The Complete, Draft and live Complete pages link their keys to Jira in the same way. The SME Feedback page has no ticket links.

Markdown copies are in `outputs/consoli_md/` (the consolidated files) and `outputs/sample-md/sample-N/` (one set per sample).

## 7. Jira rules the application enforces

These are set in `plugins/release-notes/rules/jira-rules.md`. The updater applies them on each full run.

- **Status:** Incomplete items go to Review. High-priority Stories go to Review when created.
- **Status drives the outputs:** Each output follows the Jira status of its Stories. A stored status in `samples/jira-map.json` sets the section a Story appears in. A Story with the Completed status appears in `consolidcomplete.md` and the Complete page. A Story with the Review status appears in `consolidreview.md`.
- **Sync changes apply:** When a full sync changes a Story's status, the new status is final. For example, a Completed Story that the sync moves to Review stays in Review, and the outputs show Review after the next rebuild. Writers can change it back in Jira, and the next sync picks up that change.
- **Due dates:** No due date may be later than 21 December 2026. Medium-priority Stories are due on 21 December 2026, and High-priority Stories are due on 18 December 2026 (see section 4, "Priority and due date").
- **Headings:** Each Story's heading must be unique in the KAN project.
- **Heading length:** A Jira heading (the Summary field) cannot be more than 9 words. The words `a`, `an` and `the` are not counted. A longer heading is shortened to the first 9 counted words of the description's `Summary:` line, and the report lists each one changed. The outputs never show the Jira heading; they show the change summary from `samples/<sample>-changes.json`.
- **Summary line:** Each Story's description must have a `Summary:` line. A missing final full stop is added automatically.
- **Default labels:** Every release-notes Story or Task carries the release label `26.12-Release-Notes` and its module label (`Admin staff`, `Retail`, `Finance`, `Supply Chain` or `Customer Support`). New tickets get both when created. An existing ticket that is missing one gets it added on a sync run with `Apply fixes: yes`. Other labels are kept.
- **Complete text:** The `Summary:`, `Audience:` and `Action required:` lines must each have text, and the Summary must be a clear, complete sentence, because these texts appear on the HTML pages. An incomplete sentence goes to Review (section 9 of the Jira rules).

### What the Jira ticket description contains

Each release-notes Story has a description, which the application reads and updates. It holds these lines, in this order:

| Line | Meaning | Who changes it |
|---|---|---|
| `Source:` | Where the item came from, for example the changes ID (C1, C2, ...) or the PDF or Confluence page | Set when the Story is created; not changed by SME updates |
| `Type:` | The release-notes category (New feature, Dropped feature, Improvement, Known issue, Fixed issue) | Set when the Story is created |
| `Summary:` | The release-note sentence. It ends with a full stop, and it is the source for the output text and for a shortened heading | Updated by the sync and by an SME update |
| `Audience:` | Who the change is for, for example All users | Updated by an SME update |
| `Action required:` | What the reader must do, or `None` | Updated by an SME update |

Rules for the description:

- An SME update (a PDF, a Confluence page or PDF comments) changes only the `Summary:`, `Audience:` and `Action required:` lines. The `Source:` and `Type:` lines are never changed by an update.
- A description is changed only when its values differ from the changes file. A ticket whose values already match is left as it is.
- Do not put the output text in the heading. The heading is shortened from the `Summary:` line, not replaced by it.
- A Story whose description has no `Summary:` line is incomplete and goes to Review (section 7 of the Jira rules).

### What `samples/jira-map.json` stores

`samples/jira-map.json` is the saved link between the release-note changes and Jira. The build reads it, so the outputs can be rebuilt without calling Jira.

| Key | Holds |
|---|---|
| `cloudId`, `project` | The Jira site and project (KAN) |
| `samples` | For each sample, the change IDs (C1, C2, ...) and their Jira Story keys (KAN-n) |
| `statuses` | Each Story key and its last known Jira status, for example Completed or Review |
| `lastChecked` | The time of the last sync |
| `missing` | Keys the sync could not find in Jira |

How the file is used:

- A sync writes new statuses to `build-tmp/jira-state.json`. When `build-outputs.py` runs, it applies that file to `jira-map.json`, deletes it, and rebuilds the outputs.
- If `build-tmp/jira-state.json` does not exist, the build uses the statuses already stored in `jira-map.json`.
- The Completed list in `consolidcomplete.md` and the Review list in `consolidreview.md` come from the `statuses` section.
- Do not edit the statuses by hand. The next sync sets them from Jira, so a hand edit is overwritten.

## 8. Review, generated outputs and the public live page

### Review rules

A Story is in **Review** when its Jira status is Review. The following rules put it there, and the writer clears them with the markers in section 5.

| Rule | Source | Effect |
|---|---|---|
| Incomplete sentence: cut off, ends in a word that cannot finish a sentence, or has no main verb | `jira-rules.md` sections 7 and 9 | Review at High priority |
| Incomplete item: missing Audience or Action, or no Module | `jira-rules.md` sections 6 and 7 | Review at High priority |
| Draft older than 3 days since creation, or due in 5 days or less | `jira-rules.md` section 1 | Draft moves to Review |
| Created with High or Highest priority | `jira-rules.md` section 8 | Review on creation |
| Category unclear, or in the review register with no `rnfinal=` marker | `review-register` skill | Review until the writer records the final category |

Rules for clearing a Review item:

- The writer adds `rnfinal=<category>` for a category decision (section 5).
- The writer adds `rephrase=true` after correcting an incomplete sentence (section 5).
- The writer adds `rnapproved=true` to approve an item that the incomplete-sentence or grammar/spelling check flagged (section 5). The marker is for flagged items only.
- A missing final full stop is not a Review reason. The updater adds it.
- A Story in the review register with no final category stays in Review, even if someone moves it to Completed, until the writer records the category.
- A status set by a full sync is final. See section 7, "Sync changes apply".

### How good and poor wording is identified

Three checks decide whether an item's wording is acceptable. The first two run automatically on each build. The third is a judgement by the reviewer agent.

| Check | Where it is defined | What it looks for | Result |
|---|---|---|---|
| Grammar | `src/run-pipeline.py`, `grammar_checks` | The item starts with a capital letter, ends with a full stop, and has text after `Action:` | Listed in Incomplete Sentences on the Review page |
| Spelling | `plugins/release-notes/skills/release-notes-style/spelling.csv` | No misspelled word from the list appears in the item. The check reports the correct spelling | Listed in Incomplete Sentences on the Review page |
| Incomplete sentence | `src/render-html.py`, `DANGLING_ENDINGS` and `NO_VERB_KEYS` | The sentence ends in a word that cannot end a sentence, such as "during", "while", "instead" or "of". The same check covers a missing main verb, but only for the keys listed in `NO_VERB_KEYS` | Listed in Incomplete Sentences on the Review page |
| Updater grammar check (step 6c) | `release-notes-updater` agent | Grammar and spelling findings from the sync | Saved to `build-tmp/grammar-check.json` and merged into the same list. The file is written only on a full run that completes this step |
| Wording quality | `reviewer` agent, with the `release-notes-checklist` skill | The draft is compared with `release-notes-style/examples/good.md` and `bad.md`, then scored | Scored for Draft, Review and SMEFeedback items only |

Notes:

- The automatic checks find format and grammar problems. They do not judge whether a note reads well. The writer and the reviewer make that judgement.
- A missing main verb is detected only for the keys in `NO_VERB_KEYS`. Any other sentence with no verb is not flagged automatically.
- The reviewer uses the `terminology_check` and `validate_release_note` tools. Those tools are named in the agent definition, but no server providing them is listed in `.mcp.json`, so confirm they run before relying on the reviewer's scores.
- The writer clears a flagged item with `rephrase=true` after correcting it, or with `rnapproved=true` to approve it as it is (section 5).

### How the markdown files are generated

Each run does these steps in order:

1. **Import:** `samples/inputbase` (and the Confluence or PDF file, if named) is written into `samples/sample-N-changes.json`.
2. **Jira sync:** the release-notes-updater reads each Story and writes `build-tmp/jira-state.json` (statuses) and `build-tmp/jira-cache.json`. The sync does not write the outputs.
3. **Apply and build:** `src/build-outputs.py` applies `jira-state.json` to `samples/jira-map.json`, deletes `jira-state.json`, and writes the markdown.

Each item goes to the file for its Jira status:

| Jira status | Complete file | Review file | Draft file | SME Feedback file |
|---|---|---|---|---|
| Completed | Yes | | | |
| Review | | Yes | | |
| To Do | | | Yes | |
| SMEFeedback | | | | Yes |

The build writes these files:

- `outputs/sample-md/sample-N/sample-N-{complete,review,draft,smefeedback}.md`: one set per sample.
- `outputs/consoli_md/consolid{complete,review,draft,smefeedback}.md`: the four consolidated files, which combine all samples.
- `outputs/incomplete-sentences.json`: the Incomplete Sentences list for the Review page.

### How the HTML files are generated

`src/render-html.py` turns the four consolidated markdown files into HTML. The pages are written to `outputs/consolid_html/` by default:

- `consolidcomplete.html`, `consolidreview.html`, `consoliddraft.html`, `consolismefeedback.html`: the four pages.
- `livecomplete.html`: the live Complete page.
- `rnitems.html`: the entry page with search across all items.

The Review page also shows the Incomplete Sentences section, read from `outputs/incomplete-sentences.json`. The SME Feedback page shows the same section for its own items. `bash src/update-html.sh` rebuilds only the HTML, with no Jira calls.

### The public live page

`livecomplete.html` is the only file that is published. A GitHub Actions workflow, `.github/workflows/publish-livecomplete.yml`, does this:

- **When it runs:** on a push to `master` or to `docs/readme-use-python`, and when started by hand.
- **What it does:** renders the HTML from the committed markdown, copies only `livecomplete.html`, and deploys it to GitHub Pages.
- **Result:** the page is public once the deploy finishes. A push to either branch updates it.

Because the workflow does not run the Jira sync, the public page shows the markdown as it was committed. Run `bash src/update-outputs.sh` and commit the outputs before you push. Check the Complete items first, because they become public on push.

## 9. Components: MCP servers, skills, agents, RAG folder and guardrails

### MCP servers

Both are listed in `.mcp.json`.

| Server | Type | Used for |
|---|---|---|
| `atlassian` | Remote (Atlassian MCP) | Reads and writes Jira and Confluence. The release-notes-updater uses it for the Jira sync, and the Confluence skill uses it to read a page |
| `release-notes-intake` | Local (stdio, `mcp-server/src/intake-server.py`) | Other software adds changes to the sample changes files. Tools: `list_modules` and `add_changes` |

### Skills

Skills are the written rules that the agents and commands follow. They are in `plugins/release-notes/skills/`.

| Skill | Used for |
|---|---|
| `jira-rules.md` | Jira rules: due dates, Review rules, heading and summary rules |
| `inputbase-intake` | Classifies each inputbase item: module, category, status and priority |
| `read-confluence-pages` | Reads the Confluence page for `--confluence` |
| `release-note-categories` | Chooses an item's category and its type value |
| `release-notes-style`, `terminology-guard` | House style and approved terms for the wording |
| `review-register` | Keeps `samples/review-register.json`, which holds Stories waiting for a writer's category |
| `ensure-jira-summary`, `jira-ticket-heading` | Keeps the Summary line and the heading in Jira |
| `classify-orphan-stories` | Classifies Stories that have no epic |

### Agents

Agents are the workers that run tasks with the skills above. They are in `plugins/release-notes/agents/`.

| Agent | Used for |
|---|---|
| `release-notes-updater` | The Jira sync that `update-outputs.sh` runs. The agent writes `jira-state.json` and the review register |
| `category-review-router` | Moves Stories with a category conflict to Review for a writer's decision |
| `due-date-checker` | Checks due dates against the rules in `jira-rules.md` |
| `drafter`, `reviewer`, `fixer`, `extractor` | Drafting and reviewing release-note wording. `update-outputs.sh` does not run them |

### Plugin, slash commands and the validator

- The skills, agents, commands and the due-date hook are one plugin, `plugins/release-notes/`, listed in `.claude-plugin/marketplace.json`. Install it with `/plugin marketplace add <repo root>` and `/plugin install release-notes@release-notes`.
- Slash commands: `/release-notes:update-outputs`, `/release-notes:update-existing`, `/release-notes:smefeed <pdf-name>`.
- The validator is an MCP server in `mcp-server/validator/`. It exposes `validate_release_note` and `terminology_check` as tools, and four read-only resources: the terminology list, the spelling list, the Jira rules and the checklist. Build it with `npm run build` in that folder. Check it with `claude mcp list`.
- The team's terms, Jira statuses and file names are in `docs/glossary.md`.

### RAG folder (`rag/`)

This is not a search index. The folder holds the text taken from a Confluence page or a PDF, one Markdown file per source, in the same layout as `samples/inputbase`. `rag/processed-pdfs.json` records which PDFs have been read. `src/ingest-inputbase.py` reads these files and adds their items to the changes files. Edit a file by hand only to correct a sentence.

### Guardrails

Guardrails record what the agents and MCP servers do. They do not block anything.

- **Monitor hook:** `.claude/hooks/guard-monitor.py` runs after each MCP call, agent launch and skill use. Each call adds one line to `logs/guardrail-monitor.log`. The hook always exits without error, so it cannot break a call.
- **Checks:** `python src/monitor.py` reads that log and reports the inventory, usage counts and warnings. The script also checks four things:
  - MCP calls per server: more than 300 in any rolling hour is flagged.
  - Atlassian tools: any tool outside the allowed list is flagged.
  - Sensitive data: email addresses, phone numbers, and API or access keys in logged details are flagged. Only the pattern name is reported.
  - Exit code: `--strict` exits with 1 when anything is flagged.
- **Changing the policy:** the limits and allowed tools are in `src/monitor.py`, under "Guardrail policy". They are proposals, so edit them to match the policy you want.

## SME feedback

An SME feedback PDF is applied with `bash src/update-outputs.sh --smefeed <pdf-file-name>`, or with `/release-notes:smefeed`.

- **Where the PDF goes:** `smefeed/`. Its file name is recorded in `smefeed/processed-pdfs.json`, and a name listed there is not checked again.
- **Which tickets change:** only tickets whose Summary, Audience or Action in the PDF differs from the Jira description. Those descriptions are updated, keeping the Source and Type lines.
- **Which status:** a changed ticket moves to SMEFeedback, whatever its status. An unchanged ticket keeps its status. There is no Jira status called SMENote; the name refers to SMEFeedback.
- **Findings:** incomplete sentences and grammar or spelling problems go in `smefeed/smefeedback.md`, under the headings Incomplete Sentences, Grammar Checks and Heading Only, with the number of items in each heading. The `smefeed-findings` skill files them.
- **SME Feedback page:** `consolismefeedback.html` shows an "Incomplete Sentences and Grammar Checks" section for its own items, the same as the Review page.
- **If Jira is unreachable:** the sync step fails and the script prints a warning. The outputs are still rebuilt, from the statuses in `samples/jira-map.json` (the last successful sync). If the connection drops partway through, changes already sent to Jira stay there, so check the ticket in Jira.

## 10. Troubleshooting

| Symptom | Cause and fix |
|---|---|
| `Unknown option: ...` | The option is mistyped. Use `--existing-only`, `--new-only`, `--confluence`, `--pdf <name>`, `--smefeed <name>`, `--pdf-complete`, `--pdf-review`, or `--pdf-smefeedback` exactly |
| `Google Chrome or Chromium is required to generate PDFs.` | Install Chrome or Chromium, then rerun the selected `--pdf-*` command |
| `Missing rag/<name>.md` | The PDF or Confluence text has not been written yet. Ask Claude to write it first |
| `WARNING: release-notes-updater exited with status ...` | The Jira step failed. The outputs were still rebuilt from the last known Jira state. Run the update again |
| A rephrased item still appears in the section | The Jira description does not contain `rephrase=true`, or the cache was not refreshed. Add the marker, then run a full update |
| A new Jira change does not show in the outputs | Run a full update, not `--existing-only`, so new tickets are created |
| `--confluence must be run from a terminal` | The script asks for the page, so it cannot run from a non-interactive shell. Run it in a terminal (in Claude Code, prefix it with `!`) |
| `No Confluence page given. Nothing was run.` | The page URL or ID was left empty. Run the command again and enter the page |
| `Writing rag/confluence-2612rnitems.md from ... failed` | Claude could not read the page or write the file. Check the page URL or ID and your Atlassian access, then run again |
| Chrome does not open | Chrome is not installed in the default location. The pages are still built; open `outputs/consolid_html/rnitems.html` directly |

## 11. Where to look for more

- [README.md](../README.md): setup, architecture, the update steps in detail, the intake server, and the guardrail monitor
- `plugins/release-notes/rules/jira-rules.md`: the Jira rules
- `plugins/release-notes/skills/release-note-categories/SKILL.md`: how categories are chosen
- `plugins/release-notes/skills/release-notes-style/`: house style and `spelling.csv`
- `handycommands`: the commands used most often
