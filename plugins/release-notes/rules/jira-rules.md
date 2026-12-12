# Skills: Jira workflow rules

Rules for Jira tickets used by the release-notes pipeline. These apply whenever a ticket is created, its due date is set, or its status is checked.

## 1. Draft documentation moves to Review automatically

A ticket whose documentation is in **Draft** moves to **Review** automatically when either condition is met:

- **Three days after creation.** The ticket has been in Draft for 3 days since it was created, or
- **Five days before the due date.** Today is 5 days or less from the ticket's due date.

Whichever condition is met first triggers the move.

## 2. Due date for newly created tickets

When a new Jira ticket is created, its due date is set automatically:

- **Standard priority:** 21 December 2026.
- **High priority:** 18 December 2026.

## 3. Due date ceiling

No ticket's due date may be later than **21 December 2026**. If a requested or computed due date is after 21 December 2026, set it to 21 December 2026.

## Notes

- Dates are calendar dates in 2026.
- The ceiling in section 3 applies to every due date, including the defaults in section 2.

## 4. Bold tags in the Jira summary

If the `Summary:` line of a Jira ticket description contains `<b>` and `</b>` tags:

- The text between the opening and closing tags must be bold.
- Any text after the closing tag (the concluding text) must start a new paragraph.

Example: `<b>Introduction of Cycle count variance workflows</b>` followed by concluding text. The heading text is bold, and the concluding text starts on a new line after a blank line.

If a summary has no bold tags, this rule does not apply.

## 5. Grammar and spelling are reported, not moved

Each release-note item is checked against the rules in `plugins/release-notes/skills/release-notes-style/SKILL.md` and the rows of `spelling.csv`. Findings are reported with the key and the fix needed.

- A spelling error is reported. It does not move the ticket to Review, and the item text is not changed.
- A missing full stop is not a grammar error. The agents add it (section 9), and the output markdown shows it.
- No status change follows from a grammar or spelling check.

## 6. Incomplete headings go to Review

A release-note heading in `samples/inputbase` is **incomplete** when either:

- it has no `Category Type:` value, or
- its text does not end with a full stop.

An incomplete heading's ticket goes to **Review**, whatever its `Status:` line says, or when it has no `Status:` line. The Review move happens when the ticket is created, and again on each check if it has left Review.

- The category is still set from the text, so the ticket has a `Type:` line. The writer confirms the category in Review.
- A heading that is complete is not affected by this section. Its status comes from its `Status:` line, and a complete heading with no status line starts in To Do.

## 7. Incomplete items go to Review at High priority

A release-note item (its `Summary:` line and its description) is **incomplete** when any of these is missing or empty:

- the `Summary:` line,
- the `Audience:` line,
- the `Action required:` line,
- the `Type:` line.

An incomplete item's Story must be in **Review**, and its priority must be **High**, whatever its status. A High priority Story's due date must be no later than 18 December 2026 (section 2).

- This applies to every item, including the incomplete headings in section 6.
- A missing full stop is not "incomplete" under this section. It is a grammar error under section 5.

## 8. High-priority tickets go to Review on creation

A ticket created with priority **High** or **Highest** moves straight to **Review** as soon as it is created. This applies to every high-priority ticket, whatever its content. A ticket created at standard priority starts in To Do.

## 9. Incomplete sentences go to Review, new and existing

A release-note sentence is **incomplete** when grammar and spelling corrections cannot make it complete. Examples: a sentence cut off mid-phrase, such as one ending "...after backordered" or "...while."

- An incomplete sentence's ticket must be in **Review**, both when it is created and for a ticket that already exists. Its priority is High (section 7), and its due date is no later than 18 December 2026.
- A missing final full stop is not incompleteness. It is a human error that the agents correct: the agent adds the full stop to the changes file's summary and to the `Summary:` line in the Jira description. A ticket is not moved to Review for it.
- A ticket with a complete sentence is left in its current status, or To Do when created, unless another section applies.

## 10. A Jira heading cannot be duplicated

The Jira summary (the heading, the Summary field) of a release-notes Story must be unique in the KAN project.

- Two headings are duplicates when they are the same after ignoring case and punctuation. A duplicate is never created.
- Before a Story is created, its heading is compared with the Summary of every Story in the project (all pages of a `project = KAN AND issuetype = Story` search). If a Story with the same heading already exists, the new Story is not created. The change is mapped to the existing Story, and the report says so.
- If an existing project Story already has the same heading and the two are different changes, do not rename either one. Report both keys and the heading, and leave the fix to the writer.
- A heading that is not a duplicate is created as it is.
- The check runs on every create and in every sync report. It applies in the same way to headings created by hand.

## 11. Stories and Tasks both count

A release-notes ticket can be a Story or a Task. Both are mapped in `samples/jira-map.json`, both are read for status, both count as children of their epic, and both are checked for duplicate headings (section 10). New tickets are created as Stories.

## 12. Decisions the team has made

- **A status set by a full Jira sync is final.** If the sync moves a ticket to a new status, keep it there. Do not move it back to Completed or any earlier status, and do not offer to revert it. Rebuild the outputs and report the status the sync set.
- **PDF of Jira tickets goes to the smefeed folder.** When such a PDF is given, its SME feedback goes into `smefeed/smefeedback.md`. Do not change those tickets' status in Jira unless the user asks. The name SMENote means the existing SMEFeedback status (there is no status called SMENote).
- **Only changed release-note items go to SMEFeedback.** An item whose description or heading changed in an SME update moves to SMEFeedback, whatever its status. An item that did not change keeps its status.
- **A Jira status can move to any other status.** No status is locked. Any ticket may be moved to any status when a rule or a person asks for it. If Jira needs two steps for a move, make both.
- **The `smenote=true` marker is optional.** A writer may add `smenote=true` (any case) to a comment or description, and a skill that finds it may report it. No rule requires the marker before a ticket moves, and the absence of the marker never blocks a move.
- **Completed is not set automatically.** No agent step moves a ticket to Completed on its own. A ticket moves to Completed when the writer or the user asks for it, whether or not `smenote=true` is present.
- **An SME update does not block a status change.** A PDF, a Confluence page or a manual change may move a ticket from Completed or SMEFeedback back to Review, or to any other status, when the change calls for it.
- **An SME comment moves its ticket to SMEFeedback.** An item that carries an SME comment moves to SMEFeedback even when its wording did not change. Action: None means the end user makes no change.
- **A To Do ticket can go to SMEFeedback.** Jira does not allow To Do to SMEFeedback in one step, so the SME flow moves it to Review (transition 51) and then to SMEFeedback (transition 21).
- **Highlighted or commented items go to SMEFeedback.** A ticket that an SME highlights or comments in a review file moves to SMEFeedback whatever its status and whether or not its wording changed.
- **Highlighted or commented items go to SMEFeedback.** A ticket that an SME highlights or comments in a review file moves to SMEFeedback whatever its status and whether or not its wording changed.

## 13. Tickets without an epic

- A Story or Task in the KAN project that is not under one of the five module epics (KAN-4 Admin staff, KAN-5 Retail, KAN-6 Finance, KAN-34 Customer Support, KAN-36 Supply Chain) is a **ticket without an epic**.
- A ticket without an epic is in **Draft**. It is listed in a section called **Without Epics** in the outputs, with its Jira status. Stories and Tasks are both listed, each with its own status.
- It moves to **Review** automatically (section 1) or manually, as a writer decides.
- The rule for a module applies to the item text, not to Jira: an item with no matching module in `samples/inputbase` is reported and left out, never guessed.


## 14. Labels and complete text on every release-notes ticket

- **Default labels.** Every Story or Task mapped to a release-notes change carries two labels: the release label `26.12-Release-Notes` and the module label (`Admin staff`, `Retail`, `Finance`, `Supply Chain` or `Customer Support`, as in `inputbase-intake` section 3). These are set when the ticket is created. Any other label the ticket has is kept.
- **Existing tickets.** A mapped ticket that lacks either default label gets it added on the next sync run with `Apply fixes: yes`. Without that, the missing label is reported only.
- **Complete description.** The description holds the `Summary:`, `Audience:` and `Action required:` lines, and each one must have text. The `Summary:` line is shown on the HTML pages, so it must be a clear, complete sentence. A sentence that cannot be made complete goes to Review under section 9. A missing line, or an empty one, makes the item incomplete under section 7.

## 15. Excluded tickets are not considered

- The tickets listed in `samples/excluded-tickets.json` are excluded. Every sync and SME or check skill skips them: no read, no update, no status move, no label change, no duplicate check, and no creation in their place. Each is named once in the report under "Excluded tickets", with its reason.
- The list is changed only by the `excluded-tickets` skill and only on the writer's instruction. The exclusion does not close or delete a ticket in Jira.
