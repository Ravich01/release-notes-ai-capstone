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

## 5. Grammar and spelling errors need the writer's marker

Every release-note item is checked against the four grammar and spelling rules in `.claude/skills/release-notes-style/SKILL.md` and the rows of `.claude/skills/release-notes-style/spelling.csv`. Each error is highlighted in the report.

- After the writer corrects an item, the writer adds `grnspell=true` to the ticket's description or a comment.
- A ticket with a highlighted error and no `grnspell=true` marker (the newest marker wins) must be in **Review**. If it is not, it moves back to Review.
- Only the writer adds `grnspell=true`. Automated steps never write it.
- An item with no errors needs no marker.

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
