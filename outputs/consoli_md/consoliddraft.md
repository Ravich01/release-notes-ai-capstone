# Northwind Admin Staff Module 26.12 Release Notes (In Draft)

## What's New
- Added role-based access control (RBAC) policy templates allowing administrators to clone permission sets across regional departments in one click (System administrators). Action: None.
- Automated employee onboarding and offboarding workflows provision SSO accounts, assign module licenses, and revoke API tokens based on HR directory status changes (IT administrators). Action: Connect HRIS directory sync in Identity Settings.
- Visitor management and desk-booking portal lets office coordinators issue temporary building badges and track daily workspace occupancy (Office administrators). Action: None.

## Improvements
- Centralized audit log viewer supports filtering user sign in events, permission escalations, and configuration edits by IP address and date range (Security administrators). Action: None.
- Bulk user import wizard validates email uniqueness, department codes, and manager hierarchies before creating staff profiles (HR administrators). Action: None.
- Automated license utilization alerts notify department heads when inactive user seats exceed 30 days so unused licenses can be reclaimed (System administrators). Action: Set inactivity threshold in License Management.
- Facility maintenance ticketing routes IT hardware, HVAC, and office supply requests to designated vendor queues with SLA tracking (Facilities coordinators). Action: None.

## Fixed
- Fixed crash when exporting empty reports (Analysts). Action: None.
- Fixed an issue where SAML 2.0 single sign-on sessions expired prematurely when users switched between sub-modules in separate browser tabs (IT administrators). Action: None.
- Resolved CSV export formatting errors that dropped leading zeros from employee badge IDs and cost-center codes (HR administrators). Action: None.
- Fixed custom email notification templates reverting to default branding after system maintenance updates (System administrators). Action: None.

## Changes in Draft (Jira status: To Do)
None.

# Northwind Retail Module 26.12 Release Notes (In Draft)

## What's New
- Omnichannel buy-online-pickup-in-store (BOPIS) orchestration reserves local store inventory in real time and sends automated SMS pickup QR codes to shoppers (Store associates). Action: None.
- Dynamic markdown optimizer recommends automated clearance price tiers based on sell-through velocity, seasonal end dates, and regional stock levels (Merchandisers). Action: None.
- Added smart fitting room tablets allowing shoppers to request alternate sizes or colors directly from store associates on the sales floor. (Store associates). Action: None. <!--jira:KAN-96-->

## Improvements
- Planogram compliance scanner compares shelf photos against store-specific merchandising layouts to highlight missing facings and misplaced price tags (Store managers). Action: None.
- End-of-day register reconciliation report groups cash drawer variances, gift card activations, and voided transactions by cashier shift (Store managers). Action: None.
- Updated store transfer balancing rules to automatically redistribute slow-moving regional inventory to high-demand flagship locations. (Merchandisers). Action: None. <!--jira:KAN-97-->

## Fixed
- Fixed an issue where promotional buy-one-get-one (BOGO) discounts failed to recalculate when a shopper removed an eligible item at checkout (Store associates). Action: None.
- Fixed offline POS queue sync conflicts that duplicated loyalty point accruals after temporary store Wi-Fi outages (Retail administrators). Action: None.
- Fixed tax-exempt checkout overrides failing to apply when processing split cash and credit card transactions. (Store managers). Action: None. <!--jira:KAN-98-->

## Changes in Draft (Jira status: To Do)
None.

# Northwind Finance Module 26.12 Release Notes (In Draft)

## What's New
- Automated three-way invoice matching reconciles purchase orders, goods receipt notes, and vendor invoices before releasing payment approvals (Accounts payable specialists). Action: None.
- Added multi-currency bank feed synchronization with automated daily FX rate lock-ins for intercompany settlements (Treasury analysts). Action: Connect corporate bank feeds in Treasury Settings.
- Corporate credit card expense auto-categorization maps merchant category codes directly to general ledger cost centers and flags policy violations (Finance controllers). Action: None.
- Launched automated vendor W-9 and tax residency form collection with direct ERP compliance status syncing. (Accounts payable specialists). Action: None. <!--jira:KAN-104-->

## Improvements
- Tax calculation engine updated to support automated e-invoicing schema validation and withholding tax rules across 18 additional jurisdictions (Tax specialists). Action: Enable regional e-invoicing templates in Tax Configuration.
- Fixed asset depreciation calculator supports mid-quarter convention adjustments and automated disposal gain/loss journal postings (Staff accountants). Action: None.

## Fixed
- Fixed an issue where partial customer credit memos failed to reduce open invoice balances on aged receivables summary reports (Accounts receivable specialists). Action: None.
- Resolved unrealized foreign exchange gain/loss miscalculations when revaluing multi-currency vendor accruals at period end (Staff accountants). Action: None.
- Resolved intercompany elimination entries failing to auto-balance when subsidiary entities used differing fiscal year-end calendars (Finance controllers). Action: None.
- Fixed multi-department budget variance reports (Financial planners). Action: None.

## Known Issues
- Audit trail export may truncate user approval timestamps for journal entries exceeding 200 line items (Finance administrators). Action: None.

## Changes in Draft (Jira status: To Do)
None.

# Northwind Customer Support Module 26.12 Release Notes (In Draft)

## What's New
- Added real-time sentiment analysis indicators on incoming chat transcripts to flag frustrated customers for priority supervisor escalation (Support agents). Action: None.
- Omnichannel Ticket Merge & Split (None). Action: None.
- During active ticket triage, the agent workspace now surfaces the top three matching help center articles based on customer intent and inserts trackable article links in one click. (Support Agents, Knowledge Managers). Action: None. <!--jira:KAN-116-->

## Improvements
- Live SLA Countdown Indicators (None). Action: None.
- Canned Response Macro Variables (None). Action: None.
- When an active service incident is declared, the customer chat widget automatically displays a localized status notice and suppresses duplicate incident ticket creation until. (Support Supervisors, Incident Managers). Action: None. <!--jira:KAN-118-->

## Fixed
- Fixed custom ticket view filters resetting to default queues whenever an agent refreshed their browser session. (Support agents). Action: None. <!--jira:KAN-103-->
- CSAT Survey Link Expiration (None). Action: None.
- Fixed an issue where multi-page PDF screenshots uploaded by customers failed to render inline inside the agent ticket timeline. (None). Action: None. <!--jira:KAN-117-->

## Known Issues
- Escalation Tier Routing (None). Action: None.

## Changes in Draft (Jira status: To Do)
## What's New
- During active ticket triage, the agent workspace now surfaces the top three matching help center articles based on customer intent and inserts trackable article links in one click. (C20, KAN-116, To Do). Action: None.

## Fixed
- Fixed custom ticket view filters resetting to default queues whenever an agent refreshed their browser session. (C14, KAN-103, To Do). Action: None.
- Fixed an issue where multi-page PDF screenshots uploaded by customers failed to render inline inside the agent ticket timeline. (C21, KAN-117, To Do). Action: None.

# Northwind Supply Chain Module 26.12 Release Notes (In Draft)

## What's New
- Dynamic port congestion rerouting suggests alternate maritime ports and inland rail hubs when vessel dwell times exceed 72 hours (Logistics coordinators). Action: None.
- Added multi-tier supplier risk heatmaps tracking geopolitical alerts, weather disruptions, and single-source component dependencies (Procurement specialists). Action: None.
- Automated customs HS code validation flags missing commercial invoice fields and tariff mismatches before cross-border dispatch (Trade compliance specialists). Action: Enable HS Code Pre-Check in Compliance Settings.
- Demand forecasting engine incorporates promotional lift overrides and regional holiday calendars for SKU replenishment runs (Inventory planners). Action: None.
- Cycle count variance workflows allow warehouse supervisors to approve or recount bin discrepancies directly from handheld RF scanners (Warehouse operators). Action: None.
- Introduced IoT container seal tamper alerts that immediately notify security and logistics teams when unauthorized door openings occur in transit. (Logistics coordinators). Action: None. <!--jira:KAN-99-->
- Automated Carrier Rate Shopping (None). Action: None.
- Predictive Low-Stock Reorder Alerts (None). Action: None.
- Carriers and freight brokers can now self-book inbound receiving slots through an external portal synced with live warehouse bay capacity and unloading crew shifts. (Receiving Clerks, Logistics Coordinators). Action: None. <!--jira:KAN-119-->

## Improvements
- Cold-chain telemetry logs display temperature excursion timestamps alongside carrier handover checkpoints (Logistics coordinators). Action: None.
- Lot traceability search now resolves backward and forward batch genealogy across raw materials, sub-assemblies, and finished goods in under 3 seconds (Quality assurance teams). Action: None.
- Dock door appointment scheduler automatically adjusts unloading slot durations based on pallet count and hazardous material flags (Warehouse operators). Action: None.
- Demurrage and detention cost estimator calculates daily container storage penalties 48 hours prior to free-time expiration (Logistics coordinators). Action: Configure carrier free-time thresholds in Freight Rules.
- Webhook payloads for ERP inventory syncs now include warehouse zone codes and batch expiration dates (Supply chain administrators). Action: Update ERP webhook mapping if consuming batch metadata.
- Enhanced vendor onboarding portals to automatically validate ISO certifications and insurance expiration dates prior to purchase order issuance. (Procurement specialists). Action: None. <!--jira:KAN-100-->
- Warehouse Bin-Location Barcode Scanning (None). Action: None.
- Incoming Advance Shipping Notices (ASNs) tagged for cross-dock fulfillment now bypass standard putaway rules and route directly to outbound staging lanes, reducing dock-to-stock dwell time across regional hubs while. (Warehouse Supervisors, Dispatchers). Action: None. <!--jira:KAN-120-->

## Fixed
- Fixed inventory allocation locks that remained active after a backordered transfer request was canceled (Inventory planners). Action: None.
- Fixed an issue where cross-docking transfer orders failed to generate pick tickets when inbound containers arrived ahead of schedule (Warehouse operators). Action: None.
- Resolved timeout errors when exporting quarterly supplier on-time-in-full (OTIF) audit logs exceeding 50,000 rows (Supply chain administrators). Action: None.
- Fixed unit-of-measure conversion mismatches when supplier Advance Shipping Notices listed cartons instead of individual eaches (Warehouse operators). Action: None.
- Fixed pallet label barcode printing misalignments on thermal printers when generating multi-SKU mixed-load manifests. (Warehouse operators). Action: None. <!--jira:KAN-101-->
- Split-Shipment Customs Invoice Totals (None). Action: None.

## Known Issues
- Dead-stock ageing reports excluding quarantined inventory held in bonded storage locations. (Inventory planners). Action: None. <!--jira:KAN-71-->
- Backorder Allocation Queue (None). Action: None.

## Changes in Draft (Jira status: To Do)
## What's New
- Carriers and freight brokers can now self-book inbound receiving slots through an external portal synced with live warehouse bay capacity and unloading crew shifts. (C35, KAN-119, To Do). Action: None.
