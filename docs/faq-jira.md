# FAQ: inputs, samples, outputs and working with SMEs

## Inputs

**What goes in?**
- **Release-note items, in four ways:** the inputbase file (`samples/inputbase`), PDFs of release notes in `samples/pdf-inputs/`, a Confluence release-note page (read with `--confluence`), and changes added through the intake tool.
- **SME feedback, in three ways:** a review PDF in `smefeed/`, a Confluence review page (read with `--smefeed-confluence`), and comments on the page.

**Where does an item go first?**
Items from the PDF and Confluence routes are written as text to `samples/rag/` (for PDFs and the Confluence page), then ingested into the sample changes files. The inputbase rules decide the module, category, labels and starting status (`plugins/release-notes/skills/inputbase-intake/SKILL.md`).

**Does a PDF or Confluence page added to `samples/rag/` become a release note?**
Yes, if it holds release-note items. Do not put an SME feedback PDF there: the ingest reads every file in `samples/rag/`, and it would add the feedback as new changes.

## Samples

**What is a sample?**
A sample is one module of the release: `sample-1` (Admin staff), `sample-2` (Retail), `sample-3` (Finance), `sample-4` (Customer Support) and `sample-5` (Supply Chain). Each sample has one changes file.

**What is in a changes file?**
`samples/sample-N-changes.json` lists each change with its ID (C1, C2 and so on), type, summary, audience and action required, and the Jira key (`jira`) once the change has a ticket. These files are the reference: the outputs are built from them, and the Jira description of each ticket is checked against them.

**What is `samples/jira-map.json`?**
It maps each change ID to its Jira key and records each ticket's status at the last sync.

**Can I edit a changes file by hand?**
You can, but the next sync compares the Jira descriptions with the file. Change the file, not the output, and run the sync or the SME update.

## Outputs

**What does the pipeline write?**
- `outputs/sample-md/sample-N/`: one markdown file per sample and view (complete, draft, review, SME feedback).
- `outputs/consoli_md/`: the four consolidated markdown files, one per view, combining all samples.
- `outputs/consolid_html/`: HTML pages for the same views, plus the live page and the item index.
- `outputs/consolid_pdf/`: PDFs of the views, made only with the `--pdf-*` options.

**Should I edit an output?**
No. Outputs are rebuilt from the changes files and the Jira status. An edit is lost on the next build. Change the source instead.

**Why does an output show Jira keys?**
The review and SME pages keep Jira keys so the writer can trace each item. Strip the keys from the text that is published.

**Which output shows incomplete sentences?**
The review page and the SME feedback page each have an "Incomplete Sentences and Grammar Checks" section for their own items. `smefeed/smefeedback.md` holds the findings from SME reviews, grouped by heading with counts.

## Working with SMEs through SMEFeedback

**What does SMEFeedback mean?**
SME feedback is feedback the SME has given on a release-note ticket: changed text, a highlight, or a comment. The Jira status SMEFeedback marks a ticket that carries SME feedback and still needs the writer's action. There is no status called SMENote: the name refers to SMEFeedback.

**How does an SME's feedback reach Jira?**
1. The SME sends feedback as a PDF, a Confluence page, or comments on the page.
2. Run `bash src/update-outputs.sh --smefeed <file>` for a PDF, or `--smefeed-confluence <page>` for a page. Or use the slash commands `/release-notes:smefeed` and `/release-notes:smefeed-confluence`.
3. The run compares each item with its changes file. Changed tickets have their description updated and move to SMEFeedback. A comment on a ticket also moves it there.
4. Findings go to `smefeed/smefeedback.md`, and the SME Feedback page shows them.

**Which tickets move to SMEFeedback?**
Only tickets with a change: a description, audience or action that differs from the changes file, a highlight or a comment in the review. A ticket that did not change keeps its status. From Review or Completed the move is one step. From To Do it goes through Review first, because Jira does not allow To Do straight to SMEFeedback.

**Can a ticket go back to Review?**
Yes. Any Jira status can move to any other status, including Review, Completed or SMEFeedback. An SME update does not block the move.

**How does a ticket leave SMEFeedback?**
A ticket leaves SMEFeedback when someone moves it, to Completed or to any other status. Completed is not set automatically: an agent moves a ticket there only when the writer or the user asks. The `smenote=true` marker is optional. A writer may add it to a comment or the description, and the next SME run reports it, but no run requires it before a move.

**Who does what?**
- The **SME** reviews the items and comments in the PDF or on the page, and highlights what needs changing.
- The **writer** completes incomplete sentences in Jira, answers the review questions, and may add the optional `smenote=true` marker when an item is done.
- The **pipeline** applies the changes, moves the tickets, and rebuilds the outputs. It never approves a note. Every review ends with "Awaiting human approval."

**Why did a ticket not move?**
Look at the run's report. A ticket that did not change is not moved. A ticket with an error (for example a Jira permission refusal) stays where it is and is listed in `smefeed/processed-pdfs.json`.

**Where do I check the state of the feedback?**
- Jira: search for `project = KAN AND status = SMEFeedback`.
- `smefeed/processed-pdfs.json`: one entry per feedback file or page, with the tickets changed, moved and not moved.
- `smefeed/smefeedback.md`: the findings and the comments.

## See also

- [docs/faq-components.md](faq-components.md): agents, guardrails, MCP servers, the plugin, skills, hooks and commands.
- [handycommands](../handycommands): every run command.
- [README.md](../README.md), [charter.md](../charter.md) and [docs/user-guide.md](user-guide.md): the overview, the purpose and the day-to-day use.

