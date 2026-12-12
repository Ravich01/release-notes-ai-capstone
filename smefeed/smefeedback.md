# SME feedback: PDF Jira tickets (from outputs/consoli_md/consolidreview.md)

Source: the 83 RN items in `outputs/consoli_md/consolidreview.md`, all in Review. Each is checked for incomplete sentences, grammar and spelling (`plugins/release-notes/rules/jira-rules.md` sections 5 and 9). Sentences are quoted exactly as they appear in `consolidreview.md`. The number in brackets after each heading is the count of RN items in that section.

## Incomplete Sentences (7)

A sentence cut off mid-phrase. Its ticket belongs in Review at High priority (jira-rules.md section 9). The writer must complete the sentence.

1. **sample-1, KAN-125**: Exporting role-based access matrices containing more than 500 custom permission nodes to CSV format truncates column headers past row 200, leaving downstream audit spreadsheets without. (C23, KAN-125). Action: Filter the permission matrix by department group before exporting.
2. **sample-2, KAN-127**: When a requested size or SKU is unavailable on the sales floor, store associates can place an instant ship-to-home order directly from aisle tablets using the customer's existing loyalty profile, which captures lost store demand while. (C19, KAN-127). Action: None.
3. **sample-2, KAN-128**: Price updates published in the central merchandising catalog now push to store electronic shelf labels within 5 minutes instead of waiting for overnight batch windows, ensuring promotional tags remain accurate during. (C20, KAN-128). Action: None.
4. **sample-2, KAN-162**: When an associate processes an undamaged in-store return, the POS terminal prints a bin-location restock slip so floor staff can replenish high-demand shelves before. (C28, KAN-162). Action: None.
5. **sample-4, KAN-118**: When an active service incident is declared, the customer chat widget automatically displays a localized status notice and suppresses duplicate incident ticket creation until. (C22, KAN-118). Action: Configure incident triggers in Chat Widget > Status Rules.
6. **sample-5, KAN-120**: Incoming Advance Shipping Notices (ASNs) tagged for cross-dock fulfillment now bypass standard putaway rules and route directly to outbound staging lanes, reducing dock-to-stock dwell time across regional hubs while. (C36, KAN-120). Action: None.
7. **sample-5, KAN-167**: IoT pallet telemetry integrations now trigger instant quarantine holds and quality assurance notifications whenever refrigerated transit temperatures breach configured tolerances during. (C43, KAN-167). Action: Set temperature thresholds in Warehouse > Telemetry Rules.

## Grammar Checks (1)

Grammar findings do not change status (jira-rules.md section 5).

1. **sample-2, KAN-130**: When a store register processes loyalty redemptions in offline mode for more than 6 consecutive hours, duplicate point deductions occasionally. (C22, KAN-130). Action: Run the Loyalty Sync Reconciliation utility from the back-office terminal once internet connectivity stabilizes.
   The verb is missing ("duplicate point deductions occasionally" needs a verb such as "occur"). It is not a cut-off, so the writer completes it.

Spelling: no word in the 83 items matches `plugins/release-notes/skills/release-notes-style/spelling.csv`. Style note only: **sample-5, KAN-71** uses "ageing" ("Dead-stock ageing reports..."); consider "aging" if the house style is US spelling.

## Heading Only (20)

These items have a title but no description sentence (for example "Automated Carrier Rate Shopping."). The writer must supply the sentence before release.

- sample-1: KAN-181, KAN-188
- sample-2: KAN-179, KAN-180
- sample-3: KAN-182, KAN-183
- sample-4: KAN-111, KAN-112, KAN-113, KAN-114, KAN-115, KAN-184, KAN-185
- sample-5: KAN-106, KAN-107, KAN-108, KAN-109, KAN-110, KAN-186, KAN-187

## Summary

| Check | RN items |
|---|---|
| Tickets checked | 83 |
| Incomplete Sentences | 7 |
| Grammar Checks | 1 |
| Spelling errors | 0 |
| Heading Only | 20 |
