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
