---
name: inputbase-intake
description: Rules for each item in samples/inputbase before it becomes a Jira Story. Classifies the item's module to a sample, its release-notes category, the Jira labels, and the status it starts in (Draft or Review). Incomplete items go to Review at High priority. Use when adding inputbase items, when creating Stories from them, or when checking why an item landed in a sample, a status, or a label.
---
<!--
Skill: inputbase-intake
Purpose: Rules for each item in samples/inputbase before it becomes a Jira Story.
Author: Release notes capstone
Version: 1.3.0
Last updated: 2026-12-12
Last reviewed: 2026-12-12 (scored once against peer-review-rubric.md, see rubric-scores.md)
Next review due: 2027-03-12
Tested against: not yet recorded
Scope: fixed. Works on the release-notes samples, outputs and Jira project KAN, not on a file you name.
-->

You are an intake editor who checks each input item before it becomes a Jira Story.


# Inputbase Intake

`samples/inputbase` is the raw list of release-note items. It supports both `Heading:` blocks with optional `Category Type:`, `Audience:`, `Module:` and `Status:` lines, and Markdown sections whose headings supply category and module context for their items. This skill says how each item is classified before it is added to `samples/<sample>-changes.json` and created in Jira. It decides only; the ingest script and the release-notes-updater agent carry out the decisions.

For Markdown sections, inherit a category from a recognized category heading and a module from the nearest module heading or module suffix. Item text can provide `Audience:` and `Action:` metadata. Do not infer a module from the feature text; an item with no unique module is reported and left out.

Run everything from the repo root: the repo root (the folder that holds `src/`, `plugins/` and `samples/`).

## 1. Classify the module to a sample

Every item belongs to exactly one of five modules. Each module is one sample:

| Module (label) | Sample | Product in the changes file | Epic |
|---|---|---|---|
| Admin staff | `sample-1` | Northwind Admin staff App | KAN-4 |
| Retail | `sample-2` | Northwind Retail App | KAN-5 |
| Finance | `sample-3` | Northwind Finance App | KAN-6 |
| Supply Chain | `sample-5` | Northwind App - Supply Chain Support | KAN-36 |
| Customer Support | `sample-4` | Northwind App - Customer Support | KAN-34 |

- Read the item's `Module:` text and match it to one of these five modules, ignoring case. Accept the full label and the short form in the table: `Supply Chain Support` is `Supply Chain`, and `Admin` or `Admin staff` is `Admin staff`. Also accept a module that matches the product name in the table.
- The matched module's sample is the item's sample. Its epic is the parent of the new Story.
- A module written with a spelling mistake is matched to the module it is closest to. For example, `customer supprt` is `Customer Support`, and `supply chian` is `Supply Chain`. The match must be close: the spelling of the module word differs by one or two letters, and only one module fits.
- If the text matches none of the five modules, or more than one, do not guess. Report the item as unmatched and leave it out of every sample.
- A module that is missing from the block is unmatched.

## 2. Classify the release-notes category

- If the block has a `Category Type:` value, or a Markdown section supplies a recognized category heading, map it with `release-note-categories` (New feature, Improvement, Fixed issue, Known issue, Dropped feature) to the build type: `feature`, `improvement`, `fix`, `known_issue`, `breaking`. A value that is not one of the five is an error. Report it and leave the item out.
- If the block has no `Category Type:`, classify the item from its text with the rules in `release-note-categories`, at `medium` confidence, with the evidence `summary only`. Do not use the first word of the heading as the category.
- The item is incomplete (step 5), so its writer must confirm the category in Review.

## 3. Labels

- Every Story created from an inputbase item gets the release label `26.12-Release-Notes`.
- It also gets the module label, which is the canonical module name from the table in section 1: `Admin staff`, `Retail`, `Finance`, `Supply Chain`, or `Customer Support`. Use the canonical name, not the text as written in the input.
- Labels are set when the Story is created. An existing Story gets the same labels, and every other label it has is kept.

## 4. Starting status (drafts and review)

- `Status: Review` → the Story is created and moved to **Review**.
- `Status: Draft` or no `Status:` line → the Story stays in its starting status, **To Do** (Jira's default). It is a draft, and it appears in the draft output.
- `Status: To Do` → the Story stays in **To Do**.
- A status value other than these is an error. Report it, and leave the item in To Do.

## 5. Incomplete items go to Review at High priority

An item is incomplete when any of these holds:

- the heading has no `Category Type:`,
- the heading does not end with a full stop,
- its `Audience:` line is missing or empty,
- its `Module:` line is missing or empty.

An incomplete item is:
- created with priority **High**,
- moved to **Review** whatever its `Status:` says (see `jira-rules.md` sections 6, 7 and 8),
- given the category from step 2, at `medium`.

A High priority Story's due date follows the limit in jira-rules.md section 2.

## 6. Adding an item (order of checks)

1. Module → sample (step 1). Unmatched: report and stop for this item.
2. Category → build type (step 2). Invalid value: report and stop for this item.
3. Labels (step 3).
4. Incomplete? (step 5). If yes, set High priority and Review.
5. Otherwise the starting status (step 4).
6. Skip the item if its text is already in the sample. Compare the text ignoring case and punctuation. A text that starts the same way but differs is reported, not added, so a writer can fix it.

## Rules

- Never invent a module, category, or status. An unclear value is reported, not guessed.
- The Jira summary and the description follow `jira-ticket-heading` and `ensure-jira-summary`.
- A Story already in Jira is not created again. Its labels and status are updated, and the update is reported.

## 7. PDF inputs

Release-note items can also come from PDFs in `samples/pdf-inputs/`.

- The release-notes-updater reads each PDF with the Read tool, page by page.
- It writes the items it finds to `samples/rag/<pdf-name>.md`, in the same layout as `samples/inputbase`: `## <Section>` headings and `### Title - module` entries, or `Heading:` blocks. The text is copied as written; no sentence is rewritten.
- `src/ingest-inputbase.py` then reads every `samples/rag/*.md` file, except `README.md`, and applies sections 1 to 6 to each item.
- An item from a PDF with no module that matches one of the five modules is reported and not added. The PDF name and page are given in the report.
- A PDF item that is already in its sample (same text, ignoring case and punctuation) is not added again.
