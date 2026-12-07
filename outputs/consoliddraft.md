# Northwind Admin Staff Module 26.12 Release Notes (In Draft)

## What's New
- Added dark mode option in Settings (All users). Action: None.
- Added dark mode option in admin system settings (All users). Action: None.

## Improvements
- Faster sign in on slow networks (Mobile users). Action: None.
- Dashboard loads 40% faster for large teams (Team admins). Action: None.
- Improved search relevance (All users). Action: None.

## Fixed
- Fixed crash when exporting empty reports (Analysts). Action: None.
- Fixed dashboard not saving preferences (All users). Action: None.

## Known Issues
- Notifications may arrive up to 5 minutes late on Android (Android users). Action: Check notification settings after update.

## Changes in Draft (Jira status: To Do)
## What's New
- Added dark mode option in Settings (NW-1042) (C1, KAN-7, To Do). Action: None.

## Improvements
- Dashboard loads 40% faster for large teams (C4, KAN-10, To Do). Action: None.

# Northwind Retail Module 26.12 Release Notes (In Draft)

## Breaking Changes
- Removed legacy v1 export API; use the v2 export endpoint instead (Integration developers). Action: Migrate to v2 export endpoint before upgrading.

## What's New
- Added scheduled exports (Team admins). Action: None.

## Improvements
- Sign in now remembers device for 30 days (All users). Action: None.

## Fixed
- Fixed incorrect time zone on weekly reports (Analysts). Action: None.

## Changes in Draft (Jira status: To Do)
None.

# Northwind Finance Module 26.12 Release Notes (In Draft)

## What's New
- Automated three-way invoice matching reconciles purchase orders, goods receipt notes, and vendor invoices before releasing payment approvals (Accounts payable specialists). Action: None.
- Added multi-currency bank feed synchronization with automated daily FX rate lock-ins for intercompany settlements (Treasury analysts). Action: Connect corporate bank feeds in Treasury Settings.
- ASC 606 and IFRS 15 revenue recognition engine automates deferred revenue amortization schedules for multi-year subscription contracts (Revenue accountants). Action: None.
- Corporate credit card expense auto-categorization maps merchant category codes directly to general ledger cost centers and flags policy violations (Finance controllers). Action: None.
- Real-time cash flow forecasting dashboard models 13-week liquidity projections using open receivables, scheduled payables, and payroll commitments (Financial planners). Action: None.

## Improvements
- Month-end close checklist tracks sub-ledger lock dependencies across accounts receivable, accounts payable, and fixed assets with automated sign-off alerts (Finance controllers). Action: None.
- Tax calculation engine updated to support automated e-invoicing schema validation and withholding tax rules across 18 additional jurisdictions (Tax specialists). Action: Enable regional e-invoicing templates in Tax Configuration.
- Accounts receivable dunning workflows allow customizable escalation cadences and automated payment link generation based on customer risk scores (Accounts receivable specialists). Action: None.
- General ledger journal entry bulk uploader validates balanced debit and credit totals and active account codes prior to posting (Staff accountants). Action: None.
- Fixed asset depreciation calculator supports mid-quarter convention adjustments and automated disposal gain/loss journal postings (Staff accountants). Action: None.

## Fixed
- Fixed an issue where partial customer credit memos failed to reduce open invoice balances on aged receivables summary reports (Accounts receivable specialists). Action: None.
- Resolved unrealized foreign exchange gain/loss miscalculations when revaluing multi-currency vendor accruals at period end (Staff accountants). Action: None.
- Fixed duplicate ACH payment batch submissions when a treasury approver clicked Submit twice during slow gateway responses (Treasury analysts). Action: None.
- Resolved intercompany elimination entries failing to auto-balance when subsidiary entities used differing fiscal year-end calendars (Finance controllers). Action: None.
- Fixed audit trail export truncating user approval timestamps for journal entries exceeding 200 line items (Finance administrators). Action: None.

## Changes in Draft (Jira status: To Do)
## What's New
- Automated three-way invoice matching reconciles purchase orders, goods receipt notes, and vendor invoices before releasing payment approvals (C1, KAN-19, To Do). Action: None.
- Added multi-currency bank feed synchronization with automated daily FX rate lock-ins for intercompany settlements (C2, KAN-20, To Do). Action: Connect corporate bank feeds in Treasury Settings.
- ASC 606 and IFRS 15 revenue recognition engine automates deferred revenue amortization schedules for multi-year subscription contracts (C3, KAN-21, To Do). Action: None.
- Corporate credit card expense auto-categorization maps merchant category codes directly to general ledger cost centers and flags policy violations (C4, KAN-22, To Do). Action: None.

## Improvements
- Tax calculation engine updated to support automated e-invoicing schema validation and withholding tax rules across 18 additional jurisdictions (C7, KAN-25, To Do). Action: Enable regional e-invoicing templates in Tax Configuration.
- Fixed asset depreciation calculator supports mid-quarter convention adjustments and automated disposal gain/loss journal postings (C10, KAN-28, To Do). Action: None.

## Fixed
- Fixed an issue where partial customer credit memos failed to reduce open invoice balances on aged receivables summary reports (C11, KAN-29, To Do). Action: None.
- Resolved unrealized foreign exchange gain/loss miscalculations when revaluing multi-currency vendor accruals at period end (C12, KAN-30, To Do). Action: None.
- Resolved intercompany elimination entries failing to auto-balance when subsidiary entities used differing fiscal year-end calendars (C14, KAN-32, To Do). Action: None.

# Northwind Customer Support Module 26.12 Release Notes (In Draft)

## What's New
- AI-assisted ticket routing automatically classifies incoming customer emails by urgency and assigns them to the right tier-1 or tier-2 queue (Support agents). Action: None.
- Added multi-channel conversation merging so agents can combine live chat, email, and phone logs from the same customer into one timeline (Support agents). Action: None.
- New self-service Knowledge Base widget allows customers to search troubleshooting articles directly inside the support portal before submitting a ticket (Support administrators). Action: Enable the Knowledge Base widget in Portal Settings.
- Added real-time sentiment analysis indicators on incoming chat transcripts to flag frustrated customers for priority supervisor escalation (Support agents). Action: None.

## Improvements
- SLA countdown timer now pauses automatically when a ticket status is set to Awaiting Customer Response and resumes upon reply (Support agents). Action: None.
- Canned response templates support dynamic customer variables such as account tier, open order ID, and regional support hours (Support agents). Action: None.
- CSAT survey triggers can be configured to send after a custom delay window rather than immediately upon ticket closure (Support administrators). Action: Configure the CSAT delay timer in Notification Settings.
- Agent collision detection displays a live banner when two agents open or type in the same customer ticket simultaneously (Support agents). Action: None.
- Added automatic language detection and inline machine translation for incoming customer chat and email messages across 25 supported languages (Support agents). Action: None.

## Fixed
- Fixed an issue where inline screenshots pasted into ticket replies failed to render for customers using desktop email clients (Support agents). Action: None.
- Resolved duplicate webhook notifications triggered when a support supervisor reassigned a ticket across regional queues (Support administrators). Action: None.
- Fixed filter pagination on the Escalated Tickets dashboard when viewing more than 500 open records (Support agents). Action: None.

## Changes in Draft (Jira status: To Do)
## Improvements
- Added automatic language detection and inline machine translation for incoming customer chat and email messages across 25 supported languages (C12, KAN-74, To Do). Action: None.

# Northwind Supply Chain Module 26.12 Release Notes (In Draft)

## What's New
- Real-time carrier exception alerts notify logistics coordinators when a shipment is delayed at customs or misses a scheduled hub scan (Logistics coordinators). Action: None.
- Added vendor SLA scorecard view to track on-time delivery rates, ASN accuracy, and defect claims across suppliers (Procurement specialists). Action: None.
- Automated RMA and reverse-logistics label generation allows warehouse teams to issue return shipping labels directly from a damaged-goods claim (Warehouse operators). Action: Configure default carrier return accounts in Warehouse Settings.
- Dynamic port congestion rerouting suggests alternate maritime ports and inland rail hubs when vessel dwell times exceed 72 hours (Logistics coordinators). Action: None.
- Added multi-tier supplier risk heatmaps tracking geopolitical alerts, weather disruptions, and single-source component dependencies (Procurement specialists). Action: None.
- Automated customs HS code validation flags missing commercial invoice fields and tariff mismatches before cross-border dispatch (Trade compliance specialists). Action: Enable HS Code Pre-Check in Compliance Settings.
- Cycle count variance workflows allow warehouse supervisors to approve or recount bin discrepancies directly from handheld RF scanners (Warehouse operators). Action: None.

## Improvements
- Purchase order discrepancy resolver highlights quantity and unit-price mismatches between ASN manifests and warehouse receiving logs (Warehouse operators). Action: None.
- Safety stock threshold alerts now factor in regional transit lead times and seasonal demand spikes (Inventory planners). Action: Review and update lead-time buffers in Inventory Rules.
- Bulk CSV import for freight rate cards validates currency codes and weight brackets before committing updates (Logistics coordinators). Action: None.
- Cold-chain telemetry logs display temperature excursion timestamps alongside carrier handover checkpoints (Logistics coordinators). Action: None.
- Lot traceability search now resolves backward and forward batch genealogy across raw materials, sub-assemblies, and finished goods in under 3 seconds (Quality assurance teams). Action: None.
- Dock door appointment scheduler automatically adjusts unloading slot durations based on pallet count and hazardous material flags (Warehouse operators). Action: None.
- Demurrage and detention cost estimator calculates daily container storage penalties 48 hours prior to free-time expiration (Logistics coordinators). Action: Configure carrier free-time thresholds in Freight Rules.
- Demand forecasting engine incorporates promotional lift overrides and regional holiday calendars for SKU replenishment runs (Inventory planners). Action: None.
- Webhook payloads for ERP inventory syncs now include warehouse zone codes and batch expiration dates (Supply chain administrators). Action: Update ERP webhook mapping if consuming batch metadata.
- Added automated carbon footprint calculation per shipment leg to track Scope 3 emissions across ocean, air, and road carriers (Logistics coordinators). Action: None.

## Fixed
- Fixed an issue where split shipments across multiple containers showed partial fulfillment as closed in the vendor portal (Logistics coordinators). Action: None.
- Resolved EDI 856 parsing failures when supplier tracking numbers contained alphanumeric prefixes (Supply chain administrators). Action: None.
- Fixed inventory allocation locks that remained active after a backordered transfer request was canceled (Inventory planners). Action: None.
- Fixed an issue where cross-docking transfer orders failed to generate pick tickets when inbound containers arrived ahead of schedule (Warehouse operators). Action: None.
- Resolved currency conversion rounding errors on multi-leg air freight invoices billed in EUR and settled in USD (Procurement specialists). Action: None.
- Fixed duplicate carrier webhook status updates that caused delivered pallets to revert to In Transit on the Control Tower map (Logistics coordinators). Action: None.
- Resolved timeout errors when exporting quarterly supplier on-time-in-full (OTIF) audit logs exceeding 50,000 rows (Supply chain administrators). Action: None.
- Fixed unit-of-measure conversion mismatches when supplier Advance Shipping Notices listed cartons instead of individual eaches (Warehouse operators). Action: None.
- Fixed dead-stock aging reports excluding quarantined inventory held in bonded storage locations (Inventory planners). Action: None.

## Changes in Draft (Jira status: To Do)
## Improvements
- Demand forecasting engine incorporates promotional lift overrides and regional holiday calendars for SKU replenishment runs (C17, KAN-64, To Do). Action: None.
- Webhook payloads for ERP inventory syncs now include warehouse zone codes and batch expiration dates (C18, KAN-65, To Do). Action: Update ERP webhook mapping if consuming batch metadata.
- Added automated carbon footprint calculation per shipment leg to track Scope 3 emissions across ocean, air, and road carriers (C26, KAN-75, To Do). Action: None.

## Fixed
- Fixed an issue where cross-docking transfer orders failed to generate pick tickets when inbound containers arrived ahead of schedule (C19, KAN-66, To Do). Action: None.
- Resolved currency conversion rounding errors on multi-leg air freight invoices billed in EUR and settled in USD (C20, KAN-67, To Do). Action: None.
- Fixed duplicate carrier webhook status updates that caused delivered pallets to revert to In Transit on the Control Tower map (C21, KAN-68, To Do). Action: None.
- Resolved timeout errors when exporting quarterly supplier on-time-in-full (OTIF) audit logs exceeding 50,000 rows (C22, KAN-69, To Do). Action: None.
- Fixed unit-of-measure conversion mismatches when supplier Advance Shipping Notices listed cartons instead of individual eaches (C23, KAN-70, To Do). Action: None.
- Fixed dead-stock aging reports excluding quarantined inventory held in bonded storage locations (C24, KAN-71, To Do). Action: None.
