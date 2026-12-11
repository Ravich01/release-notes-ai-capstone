# sample-1 In Review

## Changes in Review (Jira status: Review)
- Fixed crash when exporting empty reports (NW-988). (C5, KAN-11). Action: None.
- Added role-based access control (RBAC) policy templates allowing administrators to clone permission sets across regional departments in one click. (C9, KAN-86). Action: None.
- Automated employee onboarding and offboarding workflows provision SSO accounts, assign module licenses, and revoke API tokens based on HR directory status changes. (C10, KAN-87). Action: Connect HRIS directory sync in Identity Settings.
- Visitor management and desk-booking portal lets office coordinators issue temporary building badges and track daily workspace occupancy. (C11, KAN-88). Action: None.
- Centralized audit log viewer supports filtering user login events, permission escalations, and configuration edits by IP address and date range. (C12, KAN-89). Action: None.
- Bulk user import wizard validates email uniqueness, department codes, and manager hierarchies before creating staff profiles. (C13, KAN-90). Action: None.
- Automated license utilization alerts notify department heads when inactive user seats exceed 30 days so unused licenses can be reclaimed. (C14, KAN-91). Action: Set inactivity threshold in License Management.
- Facility maintenance ticketing routes IT hardware, HVAC, and office supply requests to designated vendor queues with SLA tracking. (C15, KAN-92). Action: None.
- Fixed an issue where SAML 2.0 single sign-on sessions expired prematurely when users switched between sub-modules in separate browser tabs. (C16, KAN-93). Action: None.
- Resolved CSV export formatting errors that dropped leading zeros from employee badge IDs and cost-center codes. (C17, KAN-94). Action: None.
- Fixed custom email notification templates reverting to default branding after system maintenance updates. (C18, KAN-95). Action: None.
- Resolved a bug causing users on secondary corporate email domains to enter an infinite redirect loop after re-authenticating via SAML single sign-on. (C22, KAN-124). Action: None.
- Exporting role-based access matrices containing more than 500 custom permission nodes to CSV format truncates column headers past row 200, leaving downstream audit spreadsheets without. (C23, KAN-125). Action: Filter the permission matrix by department group before exporting.

# sample-2 In Review

## Changes in Review (Jira status: Review)
- Omnichannel buy-online-pickup-in-store (BOPIS) orchestration reserves local store inventory in real time and sends automated SMS pickup QR codes to shoppers. (C5, KAN-77). Action: None.
- Fixed an issue where promotional buy-one-get-one (BOGO) discounts failed to recalculate when a shopper removed an eligible item at checkout. (C12, KAN-83). Action: None.
- Fixed offline POS queue sync conflicts that duplicated loyalty point accruals after temporary store Wi-Fi outages. (C14, KAN-85). Action: None.
- Added smart fitting room tablets allowing shoppers to request alternate sizes or colors directly from store associates on the sales floor. (C15, KAN-96). Action: None.
- Updated store transfer balancing rules to automatically redistribute slow-moving regional inventory to high-demand flagship locations. (C16, KAN-97). Action: None.
- Fixed tax-exempt checkout overrides failing to apply when processing split cash and credit card transactions. (C17, KAN-98). Action: None.
- When a requested size or SKU is unavailable on the sales floor, store associates can place an instant ship-to-home order directly from aisle tablets using the customer's existing loyalty profile, which captures lost store demand while. (C19, KAN-127). Action: None.
- Price updates published in the central merchandising catalog now push to store electronic shelf labels within 5 minutes instead of waiting for overnight batch windows, ensuring promotional tags remain accurate during. (C20, KAN-128). Action: None.
- Fixed an issue where Buy-One-Get-One promotional discounts applied unevenly across split-tax apparel items during POS checkout. (C21, KAN-129). Action: None.
- When a store register processes loyalty redemptions in offline mode for more than 6 consecutive hours, duplicate point deductions occasionally. (C22, KAN-130). Action: Run the Loyalty Sync Reconciliation utility from the back-office terminal once internet connectivity stabilizes.
- When an associate processes an undamaged in-store return, the POS terminal prints a bin-location restock slip so floor staff can replenish high-demand shelves before. (C28, KAN-162). Action: None.
- Fixed an issue where customers crossing an annual spend threshold via multi-package online orders did not receive their upgraded VIP loyalty tier badge until 48 hours after final delivery. (C30, KAN-176). Action: None.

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

# sample-5 In Review

## Changes in Review (Jira status: Review)
- Cold-chain telemetry logs display temperature excursion timestamps alongside carrier handover checkpoints. (C7, KAN-53). Action: None.
- Fixed inventory allocation locks that remained active after a backordered transfer request was canceled. (C10, KAN-56). Action: None.
- Dynamic port congestion rerouting suggests alternate maritime ports and inland rail hubs when vessel dwell times exceed 72 hours. (C11, KAN-58). Action: None.
- Added multi-tier supplier risk heatmaps tracking geopolitical alerts, weather disruptions, and single-source component dependencies. (C12, KAN-59). Action: None.
- Automated customs HS code validation flags missing commercial invoice fields and tariff mismatches before cross-border dispatch. (C13, KAN-60). Action: Enable HS Code Pre-Check in Compliance Settings.
- The Lot Traceability search now resolves backward and forward batch genealogy across raw materials, sub-assemblies, and finished goods in under 3 seconds. (C14, KAN-61). Action: None.
- Dock door appointment scheduler automatically adjusts unloading slot durations based on pallet count and hazardous material flags. (C15, KAN-62). Action: None.
- Demurrage and detention cost estimator calculates daily container storage penalties 48 hours prior to free-time expiration. (C16, KAN-63). Action: Configure carrier free-time thresholds in Freight Rules.
- Demand forecasting engine incorporates promotional lift overrides and regional holiday calendars for SKU replenishment runs. (C17, KAN-64). Action: None.
- Webhook payloads for ERP inventory syncs now include warehouse zone codes and batch expiration dates. (C18, KAN-65). Action: Update ERP webhook mapping if consuming batch metadata.
- Fixed an issue where cross-docking transfer orders failed to generate pick tickets when inbound containers arrived ahead of schedule. (C19, KAN-66). Action: None.
- Resolved currency conversion rounding errors on multi-leg air freight invoices billed in EUR and settled in USD. (C20, KAN-67). Action: None.
- Fixed duplicate carrier webhook status updates that caused delivered pallets to revert to In Transit on the Control Tower map. (C21, KAN-68). Action: None.
- Resolved timeout errors when exporting quarterly supplier on-time-in-full (OTIF) audit logs exceeding 50,000 rows. (C22, KAN-69). Action: None.
- Fixed unit-of-measure conversion mismatches when supplier Advance Shipping Notices listed cartons instead of individual eaches. (C23, KAN-70). Action: None.
- Dead-stock ageing reports excluding quarantined inventory held in bonded storage locations. (C24, KAN-71). Action: None.
- Cycle count variance workflows allow warehouse supervisors to approve or recount bin discrepancies directly from handheld RF scanners. (C25, KAN-57). Action: None.
- Introduced IoT container seal tamper alerts that immediately notify security and logistics teams when unauthorized door openings occur in transit. (C27, KAN-99). Action: None.
- Enhanced vendor onboarding portals to automatically validate ISO certifications and insurance expiration dates prior to purchase order issuance. (C28, KAN-100). Action: None.
- Fixed pallet label barcode printing misalignments on thermal printers when generating multi-SKU mixed-load manifests. (C29, KAN-101). Action: None.
- Automated Carrier Rate Shopping. (C30, KAN-106). Action: None.
- Predictive Low-Stock Reorder Alerts. (C31, KAN-107). Action: None.
- Warehouse Bin-Location Barcode Scanning. (C32, KAN-108). Action: None.
- Split-Shipment Customs Invoice Totals. (C33, KAN-109). Action: None.
- Backorder Allocation Queue. (C34, KAN-110). Action: None.
- Carriers and freight brokers can now self-book inbound receiving slots through an external portal synced with live warehouse bay capacity and unloading crew shifts. (C35, KAN-119). Action: Publish dock availability windows in Warehouse Settings > Dock Schedule.
- Incoming Advance Shipping Notices (ASNs) tagged for cross-dock fulfillment now bypass standard putaway rules and route directly to outbound staging lanes, reducing dock-to-stock dwell time across regional hubs while. (C36, KAN-120). Action: None.
- IoT pallet telemetry integrations now trigger instant quarantine holds and quality assurance notifications whenever refrigerated transit temperatures breach configured tolerances during. (C43, KAN-167). Action: Set temperature thresholds in Warehouse > Telemetry Rules.
- When shipping mixed orders containing both standard items and regulated lithium-battery SKUs, the thermal pack station prints only the primary carrier label and omits the mandatory safety data sheet. (C46, KAN-178). Action: Reprint the hazardous material manifest manually from the Compliance Documents tab.
