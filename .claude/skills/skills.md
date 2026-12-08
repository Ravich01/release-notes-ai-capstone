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
