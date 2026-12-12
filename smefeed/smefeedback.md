# SME feedback: PDF Jira tickets (from outputs/consoli_md/consolidreview.md)

Source: the 83 RN items in `outputs/consoli_md/consolidreview.md`, all in Review. Each is checked for incomplete sentences, grammar and spelling (`plugins/release-notes/rules/jira-rules.md` sections 5 and 9). Sentences are quoted exactly as they appear in `consolidreview.md`. The number in brackets after each heading is the count of RN items in that section.

## Incomplete Sentences (11)

A sentence cut off mid-phrase. Its ticket belongs in Review at High priority (jira-rules.md section 9). The writer must complete the sentence.

1. **sample-1, KAN-125**: Exporting role-based access matrices containing more than 500 custom permission nodes to CSV format truncates column headers past row 200, leaving downstream audit spreadsheets without. (C23, KAN-125). Action: Filter the permission matrix by department group before exporting.
2. **sample-2, KAN-127**: When a requested size or SKU is unavailable on the sales floor, store associates can place an instant ship-to-home order directly from aisle tablets using the customer's existing loyalty profile, which captures lost store demand while. (C19, KAN-127). Action: None.
3. **sample-2, KAN-128**: Price updates published in the central merchandising catalog now push to store electronic shelf labels within 5 minutes instead of waiting for overnight batch windows, ensuring promotional tags remain accurate during. (C20, KAN-128). Action: None.
4. **sample-2, KAN-162**: When an associate processes an undamaged in-store return, the POS terminal prints a bin-location restock slip so floor staff can replenish high-demand shelves before. (C28, KAN-162). Action: None.
5. **sample-4, KAN-118**: When an active service incident is declared, the customer chat widget automatically displays a localized status notice and suppresses duplicate incident ticket creation until. (C22, KAN-118). Action: Configure incident triggers in Chat Widget > Status Rules.
6. **sample-5, KAN-120**: Incoming Advance Shipping Notices (ASNs) tagged for cross-dock fulfillment now bypass standard putaway rules and route directly to outbound staging lanes, reducing dock-to-stock dwell time across regional hubs while. (C36, KAN-120). Action: None.
7. **sample-5, KAN-167**: IoT pallet telemetry integrations now trigger instant quarantine holds and quality assurance notifications whenever refrigerated transit temperatures breach configured tolerances during. (C43, KAN-167). Action: Set temperature thresholds in Warehouse > Telemetry Rules.
8. **KAN-46** (Jira description, from the 12 December PDF): The filter pagination on the Escalated Tickets dashboard when viewing more than 500 open records. Action: None.
   It has no verb, so it is a fragment. Rewrite it as a full sentence, for example "Fixed filter pagination on the Escalated Tickets dashboard when viewing more than 500 open records."
9. **sample-5, KAN-108** (SME comment, 12 December review): Warehouse Bin-Location Barcode Scanning. (C32, KAN-108). Action: None.
   SME comment: incomplete release note stub. Expand it into a full sentence describing the supported barcode symbologies (for example GS1-128, QR) and whether handheld RF validation is required during putaway.
10. **sample-5, KAN-110** (SME comment, 12 December review): Backorder Allocation Queue. (C34, KAN-110). Action: None.
   SME comment: needs context. Specify the prioritization logic (for example FIFO, customer SLA tier, or promised delivery date) and the target user role for this queue.
11. **sample-5, KAN-186** (SME comment, 12 December review): Automated Carrier Detention & Demurrage Fee Auditing. (C47, KAN-186). Action: None.
   SME comment: incomplete description. Explain how this differs from the existing cost estimator in C16 (KAN-63), and whether it reconciles carrier invoices against gate-in and gate-out timestamps.

## Grammar Checks (2)

Grammar findings do not change status (jira-rules.md section 5).

1. **sample-2, KAN-130**: When a store register processes loyalty redemptions in offline mode for more than 6 consecutive hours, duplicate point deductions occasionally. (C22, KAN-130). Action: Run the Loyalty Sync Reconciliation utility from the back-office terminal once internet connectivity stabilizes.
   The verb is missing ("duplicate point deductions occasionally" needs a verb such as "occur"). It is not a cut-off, so the writer completes it.
2. **KAN-55** (Jira description, from the 12 December PDF): "...you can now have alfanumeric prefixes in supplier tracking numbers." Spelling error: "alfanumeric" should be "alphanumeric".

Spelling: no word in the 83 items matches `plugins/release-notes/skills/release-notes-style/spelling.csv`. Style note only: **sample-5, KAN-71** uses "ageing" ("Dead-stock ageing reports..."); consider "aging" if the house style is US spelling.

## Heading Only (20)

These items have a title but no description sentence (for example "Automated Carrier Rate Shopping."). The writer must supply the sentence before release.

- sample-1: KAN-181, KAN-188
- sample-2: KAN-179, KAN-180
- sample-3: KAN-182, KAN-183
- sample-4: KAN-111, KAN-112, KAN-113, KAN-114, KAN-115, KAN-184, KAN-185
- sample-5: KAN-106, KAN-107, KAN-108, KAN-109, KAN-110, KAN-186, KAN-187

SME comments from the 12 December review (sample-5):
- KAN-109 (Split-Shipment Customs Invoice Totals): clarify whether this fixes a pro-rata valuation calculation bug or introduces automated commercial invoice splitting across multi-container shipments.
- KAN-187 (Partial Pallet Label Reprint Sequence): specify whether this is a bug fix for duplicate SSCC serial numbers or a new warehouse floor capability, and include the target audience.

### Confluence review page 2064385 (run of 12 December)

Updated Release Notes applied to Jira (the Summary line of each description; Type, Audience and Action kept):
- KAN-186 (C47): Summary replaced with "Automated carrier detention and demurrage fee auditing validates invoiced waiting charges against GPS gate-in and gate-out timestamps before approval." Already in SMEFeedback.
- KAN-187 (C48): Summary replaced with "Fixed partial pallet label reprint sequences that duplicated master serial shipping container codes (SSCC) when reprinting damaged thermal labels." Moved to SMEFeedback, then to Completed because its description has the writer's `smenote=true` marker.

Review Notes from the page, left for the writer (not applied to Jira):
- KAN-186 (C47): confirm whether any Freight Rules configuration is needed, or whether the action stays None.
- KAN-187 (C48): confirm whether this is a Fixed or an Improvement item (the Jira Type is "Resolved" and was not changed).

Page comments with no "Updated Release Note" label (not applied; the writer to confirm):
- KAN-53 (C7), KAN-56 (C10), KAN-58 (C11), KAN-59 (C12): reworded sentences given in two comments. The KAN-59 comment ends with "Action: Non", which looks cut off mid-word for "None".

No new incomplete-sentence or grammar findings came from this page: the wording on the page is complete for every item.

Resolved by this run (the Jira ticket now holds a complete sentence): KAN-106 and KAN-107 (Heading Only), KAN-186 and KAN-187 (Heading Only, and KAN-187's SME comment), KAN-120 (incomplete item 6, Jira Summary now ends "across regional hubs."), KAN-167 (incomplete item 7, Jira Summary now ends "during cold-chain transport."). The KAN-71 "ageing" style note is also resolved: the Jira Summary and the page both use "aging".

## Summary

| Check | RN items |
|---|---|
| Tickets checked | 83 |
| Incomplete Sentences | 11 |
| Grammar Checks | 2 |
| Spelling errors | 0 |
| Heading Only | 20 |
