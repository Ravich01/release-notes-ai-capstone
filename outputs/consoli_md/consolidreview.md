# sample-1 In Review

## Changes in Review (Jira status: Review)
- Visitor management and desk-booking portal lets office coordinators issue temporary building badges and track daily workspace occupancy. (C11, KAN-88). Action: None.

# sample-2 In Review

## Changes in Review (Jira status: Review)
- Omnichannel buy-online-pickup-in-store (BOPIS) orchestration reserves local store inventory in real time and sends automated SMS pickup QR codes to shoppers. (C5, KAN-77). Action: None.
- Fixed an issue where promotional buy-one-get-one (BOGO) discounts failed to recalculate when a shopper removed an eligible item at checkout. (C12, KAN-83). Action: None.
- Fixed offline POS queue sync conflicts that duplicated loyalty point accruals after temporary store Wi-Fi outages. (C14, KAN-85). Action: None.
- Added smart fitting room tablets allowing shoppers to request alternate sizes or colors directly from store associates on the sales floor. (C15, KAN-96). Action: None.
- Fixed tax-exempt checkout overrides failing to apply when processing split cash and credit card transactions. (C17, KAN-98). Action: None.
- When a requested size or SKU is unavailable on the sales floor, store associates can place an instant ship-to-home order directly from aisle tablets using the customer's existing loyalty profile, which captures lost store demand while. (C19, KAN-127). Action: None.
- Price updates published in the central merchandising catalog now push to store electronic shelf labels within 5 minutes instead of waiting for overnight batch windows, ensuring promotional tags remain accurate during. (C20, KAN-128). Action: None.
- Fixed an issue where Buy-One-Get-One promotional discounts applied unevenly across split-tax apparel items during POS checkout. (C21, KAN-129). Action: None.
- When a store register processes loyalty redemptions in offline mode for more than 6 consecutive hours, duplicate point deductions occasionally. (C22, KAN-130). Action: Run the Loyalty Sync Reconciliation utility from the back-office terminal once internet connectivity stabilizes.
- When an associate processes an undamaged in-store return, the POS terminal prints a bin-location restock slip so floor staff can replenish high-demand shelves before. (C28, KAN-162). Action: None.
- Fixed an issue where customers crossing an annual spend threshold via multi-package online orders did not receive their upgraded VIP loyalty tier badge until 48 hours after final delivery. (C30, KAN-176). Action: None.
- Dynamic Curbside Arrival Geofencing. (C31, KAN-179). Action: None.
- Real-Time Multi-Store Inventory Lookup at POS. (C32, KAN-180). Action: None.

# sample-3 In Review

## Changes in Review (Jira status: Review)
- Automated three-way invoice matching reconciles purchase orders, goods receipt notes, and vendor invoices before releasing payment approvals. (C1, KAN-19). Action: None.
- Added multi-currency bank feed synchronization with automated daily FX rate lock-ins for intercompany settlements. (C2, KAN-20). Action: Connect corporate bank feeds in Treasury Settings.
- Corporate credit card expense auto-categorization maps merchant category codes directly to general ledger cost centers and flags policy violations. (C4, KAN-22). Action: None.
- Tax calculation engine updated to support automated e-invoicing schema validation and withholding tax rules across 18 additional jurisdictions. (C7, KAN-25). Action: Enable regional e-invoicing templates in Tax Configuration.
- Fixed asset depreciation calculator supports mid-quarter convention adjustments and automated disposal gain/loss journal postings. (C10, KAN-28). Action: None.
- Fixed an issue where partial customer credit memos failed to reduce open invoice balances on aged receivables summary reports. (C11, KAN-29). Action: None.
- Resolved unrealized foreign exchange gain/loss miscalculations when revaluing multi-currency vendor accruals at period end. (C12, KAN-30). Action: None.
- Resolved intercompany elimination entries failing to auto-balance when subsidiary entities used differing fiscal year-end calendars. (C14, KAN-32). Action: None.
- Fixed audit trail export truncating user approval timestamps for journal entries exceeding 200 line items. (C15, KAN-33). Action: None.
- Launched automated vendor W-9 and tax residency form collection with direct ERP compliance status syncing. (C16, KAN-104). Action: None.
- Fixed multi-department budget variance reports. (C17, KAN-105). Action: None.
- Automated Vendor W-9 & Tax Certificate Expiration Tracking. (C28, KAN-182). Action: None.
- Multi-Currency Credit Memo FX Rate Lock. (C29, KAN-183). Action: None.

# sample-4 In Review

## Changes in Review (Jira status: Review)
- Added real-time sentiment analysis indicators on incoming chat transcripts to flag frustrated customers for priority supervisor escalation. (C11, KAN-73). Action: None.
- Omnichannel Ticket Merge & Split. (C15, KAN-111). Action: None.
- Live SLA Countdown Indicators. (C16, KAN-112). Action: None.
- Canned Response Macro Variables. (C17, KAN-113). Action: None.
- CSAT Survey Link Expiration. (C18, KAN-114). Action: None.
- Escalation Tier Routing. (C19, KAN-115). Action: None.
- During active ticket triage, the agent workspace now surfaces the top three matching help center articles based on customer intent and inserts trackable article links in one click. (C20, KAN-116). Action: None.
- Fixed an issue where multi-page PDF screenshots uploaded by customers failed to render inline inside the agent ticket timeline. (C21, KAN-117). Action: None.
- When an active service incident is declared, the customer chat widget automatically displays a localized status notice and suppresses duplicate incident ticket creation until. (C22, KAN-118). Action: Configure incident triggers in Chat Widget > Status Rules.
- Resolved a bug where private agent whisper notes from a secondary merged ticket temporarily appeared in the public customer portal timeline. (C32, KAN-177). Action: None.
- Automated Sentiment-Driven Escalation Routing. (C33, KAN-184). Action: None.
- Custom SLA Holiday Calendar Override. (C34, KAN-185). Action: None.

# sample-5 In Review

## Changes in Review (Jira status: Review)
- Introduced IoT container seal tamper alerts that immediately notify security and logistics teams when unauthorized door openings occur in transit. (C27, KAN-99). Action: None.
- Enhanced vendor onboarding portals to automatically validate ISO certifications and insurance expiration dates prior to purchase order issuance. (C28, KAN-100). Action: None.
- Fixed pallet label barcode printing misalignments on thermal printers when generating multi-SKU mixed-load manifests. (C29, KAN-101). Action: None.
- When shipping mixed orders containing both standard items and regulated lithium-battery SKUs, the thermal pack station prints only the primary carrier label and omits the mandatory safety data sheet. (C46, KAN-178). Action: Reprint the hazardous material manifest manually from the Compliance Documents tab.
