# Northwind Admin Staff Module 26.12 Release Notes

## What's New
- Added dark mode option in Settings. (All users). Action: None. <!--jira:KAN-7-->
- Added dark mode option in admin system settings. (All users). Action: None. <!--jira:KAN-8-->
- Added role-based access control (RBAC) policy templates allowing administrators to clone permission sets across regional departments in one click. (System administrators). Action: None. <!--jira:KAN-86-->
- Automated employee onboarding and offboarding workflows provision SSO accounts, assign module licenses, and revoke API tokens based on HR directory status changes. (IT administrators). Action: Connect HRIS directory sync in Identity Settings. <!--jira:KAN-87-->
- Visitor management and desk-booking portal lets office coordinators issue temporary building badges and track daily workspace occupancy. (Office administrators). Action: None. <!--jira:KAN-88-->
- Automated SCIM Group-to-Role Synchronization. (None). Action: None. <!--jira:KAN-188-->

## Improvements
- Faster sign in on slow networks. (Mobile users). Action: None. <!--jira:KAN-9-->
- Dashboard loads 40% faster for large teams. (Team admins). Action: None. <!--jira:KAN-10-->
- Improved search relevance. (All users). Action: None. <!--jira:KAN-14-->
- Centralized audit log viewer supports filtering user sign in events, permission escalations, and configuration edits by IP address and date range. (Security administrators). Action: None. <!--jira:KAN-89-->
- Bulk user import wizard validates email uniqueness, department codes, and manager hierarchies before creating staff profiles. (HR administrators). Action: None. <!--jira:KAN-90-->
- Automated license utilization alerts notify department heads when inactive user seats exceed 30 days so unused licenses can be reclaimed. (System administrators). Action: Set inactivity threshold in License Management. <!--jira:KAN-91-->
- Facility maintenance ticketing routes IT hardware, HVAC, and office supply requests to designated vendor queues with SLA tracking. (Facilities coordinators). Action: None. <!--jira:KAN-92-->
- Granular Session IP Binding for Privileged Roles. (None). Action: None. <!--jira:KAN-181-->

## Fixed
- Fixed crash when exporting empty reports. (Analysts). Action: None. <!--jira:KAN-11-->
- Fixed dashboard not saving preferences. (All users). Action: None. <!--jira:KAN-12-->
- Fixed an issue where SAML 2.0 single sign-on sessions expired prematurely when users switched between sub-modules in separate browser tabs. (IT administrators). Action: None. <!--jira:KAN-93-->
- Resolved CSV export formatting errors that dropped leading zeros from employee badge IDs and cost-center codes. (HR administrators). Action: None. <!--jira:KAN-94-->
- Fixed custom email notification templates reverting to default branding after system maintenance updates. (System administrators). Action: None. <!--jira:KAN-95-->
- Resolved a bug causing users on secondary corporate email domains to enter an infinite redirect loop after re-authenticating via SAML single sign-on. (None). Action: None. <!--jira:KAN-124-->

## Known Issues
- Notifications may arrive up to 5 minutes late on Android. (Android users). Action: Check notification settings after update. <!--jira:KAN-13-->
- Exporting role-based access matrices containing more than 500 custom permission nodes to CSV format truncates column headers past row 200, leaving downstream audit spreadsheets without headers. (None). Action: Filter the permission matrix by department group before exporting. <!--jira:KAN-125-->

# Northwind Retail Module 26.12 Release Notes

## Breaking Changes
- Removed legacy v1 export API; use the v2 export endpoint instead. (Integration developers). Action: Migrate to v2 export endpoint before upgrading. <!--jira:KAN-15-->

## What's New
- Added scheduled exports. (Team admins). Action: None. <!--jira:KAN-16-->
- Omnichannel buy-online-pickup-in-store (BOPIS) orchestration reserves local store inventory in real time and sends automated SMS pickup QR codes to shoppers. (Store associates). Action: None. <!--jira:KAN-77-->
- Added mobile point-of-sale (mPOS) contactless tap-to-pay checkout so floor staff can process split-tender payments anywhere in the store. (Store associates). Action: Pair NFC card readers in POS Device Settings. <!--jira:KAN-76-->
- Dynamic markdown optimizer recommends automated clearance price tiers based on sell-through velocity, seasonal end dates, and regional stock levels. (Merchandisers). Action: None. <!--jira:KAN-78-->
- Added smart fitting room tablets allowing shoppers to request alternate sizes or colors directly from store associates on the sales floor. (Store associates). Action: None. <!--jira:KAN-96-->
- When a requested size or SKU is unavailable on the sales floor, store associates can place an instant ship-to-home order directly from aisle tablets using the customer's existing loyalty profile, which captures lost store demand while. (Sales Associates, Store Supervisors). Action: None. <!--jira:KAN-127-->
- Dynamic Curbside Arrival Geofencing. (None). Action: None. <!--jira:KAN-179-->

## Improvements
- Sign in now remembers device for 30 days. (All users). Action: None. <!--jira:KAN-18-->
- Loyalty rewards engine now applies tiered birthday multipliers and instant point redemptions across both e-commerce carts and in-store registers. (Marketing specialists). Action: None. <!--jira:KAN-79-->
- Planogram compliance scanner compares shelf photos against store-specific merchandising layouts to highlight missing facings and misplaced price tags. (Store managers). Action: None. <!--jira:KAN-80-->
- End-of-day register reconciliation report groups cash drawer variances, gift card activations, and voided transactions by cashier shift. (Store managers). Action: None. <!--jira:KAN-82-->
- Updated store transfer balancing rules to automatically redistribute slow-moving regional inventory to high-demand flagship locations. (Merchandisers). Action: None. <!--jira:KAN-97-->
- Price updates published in the central merchandising catalog now push to store electronic shelf labels within 5 minutes instead of waiting for overnight batch windows, ensuring promotional tags remain accurate during. (Merchandising Teams, Store Operations). Action: None. <!--jira:KAN-128-->
- When an associate processes an undamaged in-store return, the POS terminal prints a bin-location restock slip so floor staff can replenish high-demand shelves before. (Store Associates, Inventory Leads). Action: None. <!--jira:KAN-162-->
- Real-Time Multi-Store Inventory Lookup at POS. (None). Action: None. <!--jira:KAN-180-->

## Fixed
- Fixed incorrect time zone on weekly reports. (Analysts). Action: None. <!--jira:KAN-17-->
- Endless-aisle kiosk mode allows out-of-stock sizes or colors to be ordered at the register with free ship-to-home fulfillment. (Store associates). Action: Enable Ship-to-Home Routing in Store Fulfillment Settings. <!--jira:KAN-81-->
- Fixed an issue where promotional buy-one-get-one (BOGO) discounts failed to recalculate when a shopper removed an eligible item at checkout. (Store associates). Action: None. <!--jira:KAN-83-->
- Resolved barcode scanner timeouts when reading damaged or low-contrast GS1-128 labels on apparel hangtags. (Store associates). Action: None. <!--jira:KAN-84-->
- Fixed offline POS queue sync conflicts that duplicated loyalty point accruals after temporary store Wi-Fi outages. (Retail administrators). Action: None. <!--jira:KAN-85-->
- Fixed tax-exempt checkout overrides failing to apply when processing split cash and credit card transactions. (Store managers). Action: None. <!--jira:KAN-98-->
- Fixed an issue where Buy-One-Get-One promotional discounts applied unevenly across split-tax apparel items during POS checkout. (Store Associates, Cashiers). Action: None. <!--jira:KAN-129-->
- Fixed an issue where customers crossing an annual spend threshold via multi-package online orders did not receive their upgraded VIP loyalty tier badge until 48 hours after final delivery. (None). Action: None. <!--jira:KAN-176-->

## Known Issues
- When a store register processes loyalty redemptions in offline mode for more than 6 consecutive hours, duplicate point deductions occasionally. (None). Action: Run the Loyalty Sync Reconciliation utility from the back-office terminal once internet connectivity stabilizes. <!--jira:KAN-130-->

# Northwind Finance Module 26.12 Release Notes

## What's New
- Automated three-way invoice matching reconciles purchase orders, goods receipt notes, and vendor invoices before releasing payment approvals. (Accounts payable specialists). Action: None. <!--jira:KAN-19-->
- Added multi-currency bank feed synchronization with automated daily FX rate lock-ins for intercompany settlements. (Treasury analysts). Action: Connect corporate bank feeds in Treasury Settings. <!--jira:KAN-20-->
- ASC 606 and IFRS 15 revenue recognition engine automates deferred revenue amortization schedules for multi-year subscription contracts. (Revenue accountants). Action: None. <!--jira:KAN-21-->
- Corporate credit card expense auto-categorization maps merchant category codes directly to general ledger cost centers and flags policy violations. (Finance controllers). Action: None. <!--jira:KAN-22-->
- Real-time cash flow forecasting dashboard models 13-week liquidity projections using open receivables, scheduled payables, and payroll commitments. (Financial planners). Action: None. <!--jira:KAN-23-->
- Launched automated vendor W-9 and tax residency form collection with direct ERP compliance status syncing. (Accounts payable specialists). Action: None. <!--jira:KAN-104-->
- Automated Vendor W-9 & Tax Certificate Expiration Tracking. (None). Action: None. <!--jira:KAN-182-->

## Improvements
- Tax calculation engine updated to support automated e-invoicing schema validation and withholding tax rules across 18 additional jurisdictions. (Tax specialists). Action: Enable regional e-invoicing templates in Tax Configuration. <!--jira:KAN-25-->
- Accounts receivable dunning workflows allow customizable escalation cadences and automated payment link generation based on customer risk scores. (Accounts receivable specialists). Action: None. <!--jira:KAN-26-->
- General ledger journal entry bulk uploader validates balanced debit and credit totals and active account codes prior to posting. (Staff accountants). Action: None. <!--jira:KAN-27-->
- Fixed asset depreciation calculator supports mid-quarter convention adjustments and automated disposal gain/loss journal postings. (Staff accountants). Action: None. <!--jira:KAN-28-->

## Fixed
- Month-end close checklist tracks sub-ledger lock dependencies across accounts receivable, accounts payable, and fixed assets with automated sign-off alerts. (Finance controllers). Action: None. <!--jira:KAN-24-->
- Fixed an issue where partial customer credit memos failed to reduce open invoice balances on aged receivables summary reports. (Accounts receivable specialists). Action: None. <!--jira:KAN-29-->
- Resolved unrealized foreign exchange gain/loss miscalculations when revaluing multi-currency vendor accruals at period end. (Staff accountants). Action: None. <!--jira:KAN-30-->
- Fixed duplicate ACH payment batch submissions when a treasury approver clicked Submit twice during slow gateway responses. (Treasury analysts). Action: None. <!--jira:KAN-31-->
- Resolved intercompany elimination entries failing to auto-balance when subsidiary entities used differing fiscal year-end calendars. (Finance controllers). Action: None. <!--jira:KAN-32-->
- Fixed multi-department budget variance reports. (Financial planners). Action: None. <!--jira:KAN-105-->
- Multi-Currency Credit Memo FX Rate Lock. (None). Action: None. <!--jira:KAN-183-->

## Known Issues
- Fixed audit trail export truncating user approval timestamps for journal entries exceeding 200 line items. (Finance administrators). Action: None. <!--jira:KAN-33-->

# Northwind Customer Support Module 26.12 Release Notes

## What's New
- AI-assisted ticket routing automatically classifies incoming customer emails by urgency and assigns them to the right tier-1 or tier-2 queue. (Support agents). Action: None. <!--jira:KAN-37-->
- Added multi-channel conversation merging so agents can combine live chat, email, and phone logs from the same customer into one timeline. (Support agents). Action: None. <!--jira:KAN-38-->
- New self-service Knowledge Base widget allows customers to search troubleshooting articles directly inside the support portal before submitting a ticket. (Support administrators). Action: Enable the Knowledge Base widget in Portal Settings. <!--jira:KAN-39-->
- Added real-time sentiment analysis indicators on incoming chat transcripts to flag frustrated customers for priority supervisor escalation. (Support agents). Action: None. <!--jira:KAN-73-->
- Added automated post-call transcript summarization that populates CRM case notes and follow-up action items within 10 seconds of call completion. (Support agents). Action: None. <!--jira:KAN-102-->
- Omnichannel Ticket Merge & Split. (None). Action: None. <!--jira:KAN-111-->
- During active ticket triage, the agent workspace now surfaces the top three matching help center articles based on customer intent and inserts trackable article links in one click. (Support Agents, Knowledge Managers). Action: None. <!--jira:KAN-116-->
- Automated Sentiment-Driven Escalation Routing. (None). Action: None. <!--jira:KAN-184-->

## Improvements
- SLA countdown timer now pauses automatically when a ticket status is set to Awaiting Customer Response and resumes upon reply. (Support agents). Action: None. <!--jira:KAN-40-->
- Canned response templates support dynamic customer variables such as account tier, open order ID, and regional support hours. (Support agents). Action: None. <!--jira:KAN-41-->
- CSAT survey triggers can be configured to send after a custom delay window rather than immediately upon ticket closure. (Support administrators). Action: Configure the CSAT delay timer in Notification Settings. <!--jira:KAN-42-->
- Agent collision detection displays a live banner when two agents open or type in the same customer ticket simultaneously. (Support agents). Action: None. <!--jira:KAN-43-->
- Added automatic language detection and inline machine translation for incoming customer chat and email messages across 25 supported languages. (Support agents). Action: None. <!--jira:KAN-74-->
- Live SLA Countdown Indicators. (None). Action: None. <!--jira:KAN-112-->
- Canned Response Macro Variables. (None). Action: None. <!--jira:KAN-113-->
- When an active service incident is declared, the customer chat widget automatically displays a localized status notice and suppresses duplicate incident ticket creation until. (Support Supervisors, Incident Managers). Action: Configure incident triggers in Chat Widget > Status Rules. <!--jira:KAN-118-->

## Fixed
- Fixed an issue where inline screenshots pasted into ticket replies failed to render for customers using desktop email clients. (Support agents). Action: None. <!--jira:KAN-44-->
- Resolved duplicate webhook notifications triggered when a support supervisor reassigned a ticket across regional queues. (Support administrators). Action: None. <!--jira:KAN-45-->
- The filter pagination on the Escalated Tickets dashboard when viewing more than 500 open records. (Support agents). Action: None. <!--jira:KAN-46-->
- CSAT Survey Link Expiration. (None). Action: None. <!--jira:KAN-114-->
- Fixed an issue where multi-page PDF screenshots uploaded by customers failed to render inline inside the agent ticket timeline. (None). Action: None. <!--jira:KAN-117-->
- Resolved a bug where private agent whisper notes from a secondary merged ticket temporarily appeared in the public customer portal timeline. (None). Action: None. <!--jira:KAN-177-->
- Custom SLA Holiday Calendar Override. (None). Action: None. <!--jira:KAN-185-->

## Known Issues
- Escalation Tier Routing. (None). Action: None. <!--jira:KAN-115-->

# Northwind Supply Chain Module 26.12 Release Notes

## What's New
- Real-time carrier exception alerts notify logistics coordinators when a shipment is delayed at customs or misses a scheduled hub scan. (Logistics coordinators). Action: None. <!--jira:KAN-47-->
- Added vendor SLA scorecard view to track on-time delivery rates, ASN accuracy, and defect claims across suppliers. (Procurement specialists). Action: None. <!--jira:KAN-48-->
- Introducing the Purchase order discrepancy resolver to highlight quantity and unit-price mismatches between ASN manifests and warehouse receiving logs. (Warehouse operators). Action: None. <!--jira:KAN-50-->
- Dynamic port congestion rerouting suggests alternate maritime ports and inland rail hubs when vessel dwell times exceed 72 hours. (Logistics coordinators). Action: None. <!--jira:KAN-58-->
- Added multi-tier supplier risk heatmaps tracking geopolitical alerts, weather disruptions, and single-source component dependencies. (Procurement specialists). Action: None. <!--jira:KAN-59-->
- Automated customs HS code validation flags missing commercial invoice fields and tariff mismatches before cross-border dispatch. (Trade compliance specialists). Action: Enable HS Code Pre-Check in Compliance Settings. <!--jira:KAN-60-->
- Demand forecasting engine incorporates promotional lift overrides and regional holiday calendars for SKU replenishment runs. (Inventory planners). Action: None. <!--jira:KAN-64-->
- Cycle count variance workflows allow warehouse supervisors to approve or recount bin discrepancies directly from handheld RF scanners. (Warehouse operators). Action: None. <!--jira:KAN-57-->
- Introduced IoT container seal tamper alerts that immediately notify security and logistics teams when unauthorized door openings occur in transit. (Logistics coordinators). Action: None. <!--jira:KAN-99-->
- Automated carrier rate shopping compares real-time LTL and FTL freight quotes across contracted carriers prior to shipment tender. (None). Action: None. <!--jira:KAN-106-->
- Predictive low-stock reorder alerts calculate replenishment triggers using rolling 30-day consumption velocity and supplier lead times. (None). Action: None. <!--jira:KAN-107-->
- Carriers and freight brokers can now self-book inbound receiving slots through an external portal synced with live warehouse bay capacity and unloading crew shifts. (Receiving Clerks, Logistics Coordinators). Action: Publish dock availability windows in Warehouse Settings > Dock Schedule. <!--jira:KAN-119-->
- IoT pallet telemetry integrations now trigger instant quarantine holds and quality assurance notifications whenever refrigerated transit temperatures breach configured tolerances during cold-chain transport. (Cold-Chain Logistics, Quality Assurance). Action: Set temperature thresholds in Warehouse > Telemetry Rules. <!--jira:KAN-167-->
- Automated carrier detention and demurrage fee auditing validates invoiced waiting charges against GPS gate-in and gate-out timestamps before approval. (None). Action: None. <!--jira:KAN-186-->

## Improvements
- Automated RMA and reverse-logistics label generation allows warehouse teams to issue return shipping labels directly from a damaged-goods claim. (Warehouse operators). Action: Configure default carrier return accounts in Warehouse Settings. <!--jira:KAN-49-->
- Safety stock threshold alerts now factor in regional transit lead times and seasonal demand spikes. (Inventory planners). Action: Review and update lead-time buffers in Inventory Rules. <!--jira:KAN-51-->
- Bulk CSV import for freight rate cards validates currency codes and weight brackets before committing updates. (Logistics coordinators). Action: None. <!--jira:KAN-52-->
- Cold-chain telemetry logs display temperature excursion timestamps alongside carrier handover checkpoints. (Logistics coordinators). Action: None. <!--jira:KAN-53-->
- The Lot Traceability search now resolves backward and forward batch genealogy across raw materials, sub-assemblies, and finished goods in under 3 seconds. (Quality assurance teams). Action: None. <!--jira:KAN-61-->
- Dock door appointment scheduler automatically adjusts unloading slot durations based on pallet count and hazardous material flags. (Warehouse operators). Action: None. <!--jira:KAN-62-->
- Demurrage and detention cost estimator calculates daily container storage penalties 48 hours prior to free-time expiration. (Logistics coordinators). Action: Configure carrier free-time thresholds in Freight Rules. <!--jira:KAN-63-->
- Webhook payloads for ERP inventory syncs now include warehouse zone codes and batch expiration dates. (Supply chain administrators). Action: Update ERP webhook mapping if consuming batch metadata. <!--jira:KAN-65-->
- Resolved currency conversion rounding errors on multi-leg air freight invoices billed in EUR and settled in USD. (Procurement specialists). Action: None. <!--jira:KAN-67-->
- Fixed duplicate carrier webhook status updates that caused delivered pallets to revert to In Transit on the Control Tower map. (Logistics coordinators). Action: None. <!--jira:KAN-68-->
- Added automated carbon footprint calculation per shipment leg to track Scope 3 emissions across ocean, air, and road carriers. (Logistics coordinators). Action: None. <!--jira:KAN-75-->
- Enhanced vendor onboarding portals to automatically validate ISO certifications and insurance expiration dates prior to purchase order issuance. (Procurement specialists). Action: None. <!--jira:KAN-100-->
- Warehouse Bin-Location Barcode Scanning. (None). Action: None. <!--jira:KAN-108-->
- Incoming Advance Shipping Notices (ASNs) tagged for cross-dock fulfillment now bypass standard putaway rules and route directly to outbound staging lanes, reducing dock-to-stock dwell time across regional hubs. (Warehouse Supervisors, Dispatchers). Action: None. <!--jira:KAN-120-->

## Fixed
- Fixed an issue where split shipments across multiple containers showed partial fulfilment as closed in the vendor portal. (Logistics coordinators). Action: None. <!--jira:KAN-54-->
- Resolved EDI 856 parsing failures, due to which you can now have alphanumeric prefixes in supplier tracking numbers. (Supply chain administrators). Action: None. <!--jira:KAN-55-->
- Fixed inventory allocation locks that remained active after a backordered transfer request was canceled. (Inventory planners). Action: None. <!--jira:KAN-56-->
- Fixed an issue where cross-docking transfer orders failed to generate pick tickets when inbound containers arrived ahead of schedule. (Warehouse operators). Action: None. <!--jira:KAN-66-->
- Resolved timeout errors when exporting quarterly supplier on-time-in-full (OTIF) audit logs exceeding 50,000 rows. (Supply chain administrators). Action: None. <!--jira:KAN-69-->
- Fixed unit-of-measure conversion mismatches when supplier Advance Shipping Notices listed cartons instead of individual eaches. (Warehouse operators). Action: None. <!--jira:KAN-70-->
- Fixed pallet label barcode printing misalignments on thermal printers when generating multi-SKU mixed-load manifests. (Warehouse operators). Action: None. <!--jira:KAN-101-->
- Split-Shipment Customs Invoice Totals. (None). Action: None. <!--jira:KAN-109-->

## Known Issues
- Dead-stock ageing reports excluding quarantined inventory held in bonded storage locations. (Inventory planners). Action: None. <!--jira:KAN-71-->
- Backorder Allocation Queue. (None). Action: None. <!--jira:KAN-110-->
- When shipping mixed orders containing both standard items and regulated lithium-battery SKUs, the thermal pack station prints only the primary carrier label and omits the mandatory safety data sheet. (None). Action: Reprint the hazardous material manifest manually from the Compliance Documents tab. <!--jira:KAN-178-->
- Fixed partial pallet label reprint sequences that duplicated master serial shipping container codes (SSCC) when reprinting damaged thermal labels. (None). Action: None. <!--jira:KAN-187-->
