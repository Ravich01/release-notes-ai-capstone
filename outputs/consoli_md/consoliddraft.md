# Northwind Admin Staff Module 26.12 Release Notes (In Draft)

## What's New
- Added dark mode option in Settings. (All users). Action: None. <!--jira:KAN-7-->
- Added dark mode option in admin system settings. (All users). Action: None. <!--jira:KAN-8-->
- Added role-based access control (RBAC) policy templates allowing administrators to clone permission sets across regional departments in one click. (System administrators). Action: None. <!--jira:KAN-86-->
- Automated employee onboarding and offboarding workflows provision SSO accounts, assign module licenses, and revoke API tokens based on HR directory status changes. (IT administrators). Action: Connect HRIS directory sync in Identity Settings. <!--jira:KAN-87-->
- Visitor management and desk-booking portal lets office coordinators issue temporary building badges and track daily workspace occupancy. (Office administrators). Action: None. <!--jira:KAN-88-->
- System administrators can now set mandatory expiration lifespans on service account tokens and trigger automated email reminders to token owners 14 days prior to revocation. (System Admins, Security Operations). Action: Configure token policies in Security > API Keys. <!--jira:KAN-121-->
- Super administrators can now assign regional branch managers to manage user password resets, device enrollments, and group memberships strictly within their designated regional branch without exposing global tenant settings. (Super Admins, Regional IT Leads). Action: Define regional scopes in Admin > Organizational Units. <!--jira:KAN-139-->
- Administrators can now grant time-bound elevated permissions to support engineers or auditors for up to 4 hours, with automatic privilege revocation and full session transcript logging upon expiration. (Security Admins, Compliance Officers). Action: Configure approval workflows in Security > Privileged Access. <!--jira:KAN-141-->
- System administrators now receive automated dashboard warnings and email digests 30 days prior to SAML signing certificate expiration, accompanied by a guided zero-downtime key rollover wizard. (Identity Admins, IT Security). Action: Verify notification recipients in Security > SSO Certificates. <!--jira:KAN-159-->
- System administrators can now enforce a global 90-day rotation policy on machine-to-machine API credentials, automatically disabling unrotated tokens and notifying technical owners prior to deactivation. (Security Admins, DevOps Leads). Action: Enable key rotation policies in Security > Service Accounts. <!--jira:KAN-169-->
- Automated SCIM Group-to-Role Synchronization. (None). Action: None. <!--jira:KAN-188-->

## Improvements
- Faster sign in on slow networks. (Mobile users). Action: None. <!--jira:KAN-9-->
- Improved search relevance. (All users). Action: None. <!--jira:KAN-14-->
- Centralized audit log viewer supports filtering user sign in events, permission escalations, and configuration edits by IP address and date range. (Security administrators). Action: None. <!--jira:KAN-89-->
- Bulk user import wizard validates email uniqueness, department codes, and manager hierarchies before creating staff profiles. (HR administrators). Action: None. <!--jira:KAN-90-->
- Automated license utilization alerts notify department heads when inactive user seats exceed 30 days so unused licenses can be reclaimed. (System administrators). Action: Set inactivity threshold in License Management. <!--jira:KAN-91-->
- Facility maintenance ticketing routes IT hardware, HVAC, and office supply requests to designated vendor queues with SLA tracking. (Facilities coordinators). Action: None. <!--jira:KAN-92-->
- System audit trails now record before-and-after values whenever privileged administrators modify user email addresses, tax IDs, or bank routing fields across master records. (Compliance Officers, System Admins). Action: None. <!--jira:KAN-122-->
- HR and IT administrators can now schedule future deactivation timestamps for departing employees and automatically transfer ownership of their saved reports and scheduled workflows to a designated manager. (HR Operations, System Admins). Action: None. <!--jira:KAN-123-->
- Outbound system event webhooks now automatically retry failed deliveries using exponential backoff over 24 hours and preserve undelivered payloads in an inspectable dead-letter queue for one-click replay. (System Admins, Integration Engineers). Action: None. <!--jira:KAN-140-->
- The administrative storage console now displays per-department file consumption metrics alongside one-click cleanup filters for orphaned temporary exports. (System Admins). Action: None. <!--jira:KAN-160-->
- Real-time security and configuration audit events can now be streamed directly to external SIEM endpoints with sub-minute latency and built-in JSON schema validation. (Compliance Officers, Security Operations). Action: None. <!--jira:KAN-170-->
- Granular Session IP Binding for Privileged Roles. (None). Action: None. <!--jira:KAN-181-->

## Fixed
- Fixed crash when exporting empty reports. (Analysts). Action: None. <!--jira:KAN-11-->
- Fixed dashboard not saving preferences. (All users). Action: None. <!--jira:KAN-12-->
- Fixed an issue where SAML 2.0 single sign-on sessions expired prematurely when users switched between sub-modules in separate browser tabs. (IT administrators). Action: None. <!--jira:KAN-93-->
- Resolved CSV export formatting errors that dropped leading zeros from employee badge IDs and cost-center codes. (HR administrators). Action: None. <!--jira:KAN-94-->
- Fixed custom email notification templates reverting to default branding after system maintenance updates. (System administrators). Action: None. <!--jira:KAN-95-->
- Resolved a bug causing users on secondary corporate email domains to enter an infinite redirect loop after re-authenticating via SAML single sign-on. (None). Action: None. <!--jira:KAN-124-->
- Fixed an issue where nested identity provider groups took up to 30 minutes to propagate newly added members into downstream application role assignments. (System Admins, IT Operations). Action: None. <!--jira:KAN-142-->

## Known Issues
- Notifications may arrive up to 5 minutes late on Android. (Android users). Action: Check notification settings after update. <!--jira:KAN-13-->
- Exporting role-based access matrices containing more than 500 custom permission nodes to CSV format truncates column headers past row 200, leaving downstream audit spreadsheets without headers. (None). Action: Filter the permission matrix by department group before exporting. <!--jira:KAN-125-->

## Changes in Draft (Jira status: To Do)
## What's New
- System administrators can now set mandatory expiration lifespans on service account tokens and trigger automated email reminders to token owners 14 days prior to revocation. (C19, KAN-121, To Do). Action: Configure token policies in Security > API Keys.
- Super administrators can now assign regional branch managers to manage user password resets, device enrollments, and group memberships strictly within their designated regional branch without exposing global tenant settings. (C24, KAN-139, To Do). Action: Define regional scopes in Admin > Organizational Units.
- Administrators can now grant time-bound elevated permissions to support engineers or auditors for up to 4 hours, with automatic privilege revocation and full session transcript logging upon expiration. (C26, KAN-141, To Do). Action: Configure approval workflows in Security > Privileged Access.
- System administrators now receive automated dashboard warnings and email digests 30 days prior to SAML signing certificate expiration, accompanied by a guided zero-downtime key rollover wizard. (C28, KAN-159, To Do). Action: Verify notification recipients in Security > SSO Certificates.
- System administrators can now enforce a global 90-day rotation policy on machine-to-machine API credentials, automatically disabling unrotated tokens and notifying technical owners prior to deactivation. (C30, KAN-169, To Do). Action: Enable key rotation policies in Security > Service Accounts.

## Improvements
- System audit trails now record before-and-after values whenever privileged administrators modify user email addresses, tax IDs, or bank routing fields across master records. (C20, KAN-122, To Do). Action: None.
- HR and IT administrators can now schedule future deactivation timestamps for departing employees and automatically transfer ownership of their saved reports and scheduled workflows to a designated manager. (C21, KAN-123, To Do). Action: None.
- Outbound system event webhooks now automatically retry failed deliveries using exponential backoff over 24 hours and preserve undelivered payloads in an inspectable dead-letter queue for one-click replay. (C25, KAN-140, To Do). Action: None.
- The administrative storage console now displays per-department file consumption metrics alongside one-click cleanup filters for orphaned temporary exports. (C29, KAN-160, To Do). Action: None.
- Real-time security and configuration audit events can now be streamed directly to external SIEM endpoints with sub-minute latency and built-in JSON schema validation. (C31, KAN-170, To Do). Action: None.

## Fixed
- Fixed an issue where nested identity provider groups took up to 30 minutes to propagate newly added members into downstream application role assignments. (C27, KAN-142, To Do). Action: None.

# Northwind Retail Module 26.12 Release Notes (In Draft)

## Breaking Changes
- Removed legacy v1 export API; use the v2 export endpoint instead. (Integration developers). Action: Migrate to v2 export endpoint before upgrading. <!--jira:KAN-15-->

## What's New
- Added scheduled exports. (Team admins). Action: None. <!--jira:KAN-16-->
- Omnichannel buy-online-pickup-in-store (BOPIS) orchestration reserves local store inventory in real time and sends automated SMS pickup QR codes to shoppers. (Store associates). Action: None. <!--jira:KAN-77-->
- Added mobile point-of-sale (mPOS) contactless tap-to-pay checkout so floor staff can process split-tender payments anywhere in the store. (Store associates). Action: Pair NFC card readers in POS Device Settings. <!--jira:KAN-76-->
- Dynamic markdown optimizer recommends automated clearance price tiers based on sell-through velocity, seasonal end dates, and regional stock levels. (Merchandisers). Action: None. <!--jira:KAN-78-->
- Added smart fitting room tablets allowing shoppers to request alternate sizes or colors directly from store associates on the sales floor. (Store associates). Action: None. <!--jira:KAN-96-->
- Store cashiers now submit end-of-shift till counts without viewing expected system totals beforehand, reducing reconciliation bias and automatically flagging variance discrepancies above regional thresholds. (Cashiers, Store Managers). Action: Enable blind close mode in Store Settings > Cash Management. <!--jira:KAN-126-->
- When a requested size or SKU is unavailable on the sales floor, store associates can place an instant ship-to-home order directly from aisle tablets using the customer's existing loyalty profile, which captures lost store demand while. (Sales Associates, Store Supervisors). Action: None. <!--jira:KAN-127-->
- Customers completing in-store checkouts can now scan a terminal QR code to receive an itemized digital receipt and automatically register serialized electronics for manufacturer warranty tracking without sharing personal email addresses at the counter. (Cashiers, Store Managers). Action: Enable QR receipt prompts in POS Terminal Settings > Customer Receipts. <!--jira:KAN-143-->
- Regional merchandisers can now trigger automated inter-branch transfer orders to move slow-moving apparel sizes from overstocked suburban branches to high-velocity flagship locations. (Regional Merchandisers, Store Managers). Action: Enable transfer thresholds in Store Inventory > Rebalancing. <!--jira:KAN-145-->
- Store associates can now look up customer event registries directly at the POS register and automatically mark purchased items as fulfilled across online and mobile channels. (Sales Associates, Store Managers). Action: None. <!--jira:KAN-161-->
- Customers scanning garment tags inside store fitting rooms can request alternate sizes or colors directly to associate wristwatches and aisle tablets without leaving the booth. (Sales Associates, Store Supervisors). Action: Pair fitting room beacons in Store Operations > Floor Devices. <!--jira:KAN-171-->
- Dynamic Curbside Arrival Geofencing. (None). Action: None. <!--jira:KAN-179-->

## Improvements
- Sign in now remembers device for 30 days. (All users). Action: None. <!--jira:KAN-18-->
- End-of-day register reconciliation report groups cash drawer variances, gift card activations, and voided transactions by cashier shift. (Store managers). Action: None. <!--jira:KAN-82-->
- Updated store transfer balancing rules to automatically redistribute slow-moving regional inventory to high-demand flagship locations. (Merchandisers). Action: None. <!--jira:KAN-97-->
- Price updates published in the central merchandising catalog now push to store electronic shelf labels within 5 minutes instead of waiting for overnight batch windows, ensuring promotional tags remain accurate during. (Merchandising Teams, Store Operations). Action: None. <!--jira:KAN-128-->
- Store fulfillment tablets now trigger an audible chime and pin customer order details to the top of the dispatch queue the moment a shopper enters the store parking geofence. (Fulfillment Associates, Store Supervisors). Action: None. <!--jira:KAN-144-->
- When an associate processes an undamaged in-store return, the POS terminal prints a bin-location restock slip so floor staff can replenish high-demand shelves before. (Store Associates, Inventory Leads). Action: None. <!--jira:KAN-162-->
- Real-Time Multi-Store Inventory Lookup at POS. (None). Action: None. <!--jira:KAN-180-->

## Fixed
- Fixed incorrect time zone on weekly reports. (Analysts). Action: None. <!--jira:KAN-17-->
- Fixed an issue where promotional buy-one-get-one (BOGO) discounts failed to recalculate when a shopper removed an eligible item at checkout. (Store associates). Action: None. <!--jira:KAN-83-->
- Fixed offline POS queue sync conflicts that duplicated loyalty point accruals after temporary store Wi-Fi outages. (Retail administrators). Action: None. <!--jira:KAN-85-->
- Fixed tax-exempt checkout overrides failing to apply when processing split cash and credit card transactions. (Store managers). Action: None. <!--jira:KAN-98-->
- Fixed an issue where Buy-One-Get-One promotional discounts applied unevenly across split-tax apparel items during POS checkout. (Store Associates, Cashiers). Action: None. <!--jira:KAN-129-->
- Fixed an issue where customers crossing an annual spend threshold via multi-package online orders did not receive their upgraded VIP loyalty tier badge until 48 hours after final delivery. (None). Action: None. <!--jira:KAN-176-->

## Known Issues
- When a store register processes loyalty redemptions in offline mode for more than 6 consecutive hours, duplicate point deductions occasionally. (None). Action: Run the Loyalty Sync Reconciliation utility from the back-office terminal once internet connectivity stabilizes. <!--jira:KAN-130-->
- When a customer pays with two separate physical gift cards in a single transaction, the thermal receipt footer displays the remaining balance for only the second card. Workaround: Verify the first card balance via the POS balance inquiry shortcut. (Cashiers, Store Supervisors). Action: None. <!--jira:KAN-146-->

## Changes in Draft (Jira status: To Do)
## What's New
- Store cashiers now submit end-of-shift till counts without viewing expected system totals beforehand, reducing reconciliation bias and automatically flagging variance discrepancies above regional thresholds. (C18, KAN-126, To Do). Action: Enable blind close mode in Store Settings > Cash Management.
- Customers completing in-store checkouts can now scan a terminal QR code to receive an itemized digital receipt and automatically register serialized electronics for manufacturer warranty tracking without sharing personal email addresses at the counter. (C23, KAN-143, To Do). Action: Enable QR receipt prompts in POS Terminal Settings > Customer Receipts.
- Regional merchandisers can now trigger automated inter-branch transfer orders to move slow-moving apparel sizes from overstocked suburban branches to high-velocity flagship locations. (C25, KAN-145, To Do). Action: Enable transfer thresholds in Store Inventory > Rebalancing.
- Store associates can now look up customer event registries directly at the POS register and automatically mark purchased items as fulfilled across online and mobile channels. (C27, KAN-161, To Do). Action: None.
- Customers scanning garment tags inside store fitting rooms can request alternate sizes or colors directly to associate wristwatches and aisle tablets without leaving the booth. (C29, KAN-171, To Do). Action: Pair fitting room beacons in Store Operations > Floor Devices.

## Improvements
- Store fulfillment tablets now trigger an audible chime and pin customer order details to the top of the dispatch queue the moment a shopper enters the store parking geofence. (C24, KAN-144, To Do). Action: None.

## Known Issues
- When a customer pays with two separate physical gift cards in a single transaction, the thermal receipt footer displays the remaining balance for only the second card. Workaround: Verify the first card balance via the POS balance inquiry shortcut. (C26, KAN-146, To Do). Action: None.

# Northwind Finance Module 26.12 Release Notes (In Draft)

## What's New
- Automated three-way invoice matching reconciles purchase orders, goods receipt notes, and vendor invoices before releasing payment approvals. (Accounts payable specialists). Action: None. <!--jira:KAN-19-->
- Added multi-currency bank feed synchronization with automated daily FX rate lock-ins for intercompany settlements. (Treasury analysts). Action: Connect corporate bank feeds in Treasury Settings. <!--jira:KAN-20-->
- Corporate credit card expense auto-categorization maps merchant category codes directly to general ledger cost centers and flags policy violations. (Finance controllers). Action: None. <!--jira:KAN-22-->
- Launched automated vendor W-9 and tax residency form collection with direct ERP compliance status syncing. (Accounts payable specialists). Action: None. <!--jira:KAN-104-->
- The consolidation engine now detects matching intercompany receivables and payables across subsidiary ledgers and generates draft elimination journal entries at month-end close. (Controllers, Senior Accountants). Action: Map intercompany account pairs in Accounting > Consolidation Setup. <!--jira:KAN-131-->
- Capitalized equipment purchases now automatically generate monthly straight-line or declining-balance depreciation journal entries upon asset activation and post directly to designated expense accounts. (Fixed Asset Accountants, Controllers). Action: Assign default asset class lifespans in Finance > Fixed Assets. <!--jira:KAN-147-->
- Employees uploading mobile photos of travel and meal receipts now have merchant names, tax amounts, and transaction dates automatically matched against imported corporate card feed lines. (Expense Auditors, Accounts Payable). Action: Enable OCR matching in Expenses > Card Feeds. <!--jira:KAN-149-->
- The tax compliance engine now tracks cumulative revenue and transaction counts across jurisdictions in real time, alerting tax managers as soon as regional nexus thresholds are approached. (Tax Managers, Controllers). Action: Review jurisdiction alerts in Finance > Tax Compliance. <!--jira:KAN-163-->
- Accounting teams can now tag recurring expense accruals to auto-reverse on the first business day of the subsequent fiscal period without manual journal duplication. (Senior Accountants, Controllers). Action: Enable auto-reversal flags in General Ledger > Journal Templates. <!--jira:KAN-172-->
- Automated Vendor W-9 & Tax Certificate Expiration Tracking. (None). Action: None. <!--jira:KAN-182-->

## Improvements
- Tax calculation engine updated to support automated e-invoicing schema validation and withholding tax rules across 18 additional jurisdictions. (Tax specialists). Action: Enable regional e-invoicing templates in Tax Configuration. <!--jira:KAN-25-->
- Fixed asset depreciation calculator supports mid-quarter convention adjustments and automated disposal gain/loss journal postings. (Staff accountants). Action: None. <!--jira:KAN-28-->
- Accounts payable clerks now receive inline warning badges on vendor bills whenever cumulative year-to-date payments approach statutory tax reporting thresholds. (Accounts Payable). Action: None. <!--jira:KAN-132-->
- Treasury teams can now model weekly cash inflows and outflows by combining open accounts receivable aging buckets with scheduled vendor payment runs in an interactive scenario view. (Treasury Managers, CFOs). Action: None. <!--jira:KAN-150-->
- The treasury module now automatically computes daily accrued interest across internal subsidiary loan agreements using configurable benchmark rates and day-count conventions. (Treasury Analysts, Controllers). Action: None. <!--jira:KAN-173-->

## Fixed
- Fixed an issue where partial customer credit memos failed to reduce open invoice balances on aged receivables summary reports. (Accounts receivable specialists). Action: None. <!--jira:KAN-29-->
- Resolved intercompany elimination entries failing to auto-balance when subsidiary entities used differing fiscal year-end calendars. (Finance controllers). Action: None. <!--jira:KAN-32-->
- Resolved a calculation error where early-payment net-10 discounts were applied to freight and handling surcharges rather than strictly the eligible merchandise subtotal. (Accounts Payable). Action: None. <!--jira:KAN-148-->
- Resolved an issue where 12-month prepaid software subscription schedules left a $0.02 residual balance in the final recognition period. (General Ledger Accountants). Action: None. <!--jira:KAN-164-->
- Multi-Currency Credit Memo FX Rate Lock. (None). Action: None. <!--jira:KAN-183-->

## Known Issues
- Fixed audit trail export truncating user approval timestamps for journal entries exceeding 200 line items. (Finance administrators). Action: None. <!--jira:KAN-33-->

## Changes in Draft (Jira status: To Do)
## What's New
- The consolidation engine now detects matching intercompany receivables and payables across subsidiary ledgers and generates draft elimination journal entries at month-end close. (C18, KAN-131, To Do). Action: Map intercompany account pairs in Accounting > Consolidation Setup.
- Capitalized equipment purchases now automatically generate monthly straight-line or declining-balance depreciation journal entries upon asset activation and post directly to designated expense accounts. (C20, KAN-147, To Do). Action: Assign default asset class lifespans in Finance > Fixed Assets.
- Employees uploading mobile photos of travel and meal receipts now have merchant names, tax amounts, and transaction dates automatically matched against imported corporate card feed lines. (C22, KAN-149, To Do). Action: Enable OCR matching in Expenses > Card Feeds.
- The tax compliance engine now tracks cumulative revenue and transaction counts across jurisdictions in real time, alerting tax managers as soon as regional nexus thresholds are approached. (C24, KAN-163, To Do). Action: Review jurisdiction alerts in Finance > Tax Compliance.
- Accounting teams can now tag recurring expense accruals to auto-reverse on the first business day of the subsequent fiscal period without manual journal duplication. (C26, KAN-172, To Do). Action: Enable auto-reversal flags in General Ledger > Journal Templates.

## Improvements
- Accounts payable clerks now receive inline warning badges on vendor bills whenever cumulative year-to-date payments approach statutory tax reporting thresholds. (C19, KAN-132, To Do). Action: None.
- Treasury teams can now model weekly cash inflows and outflows by combining open accounts receivable aging buckets with scheduled vendor payment runs in an interactive scenario view. (C23, KAN-150, To Do). Action: None.
- The treasury module now automatically computes daily accrued interest across internal subsidiary loan agreements using configurable benchmark rates and day-count conventions. (C27, KAN-173, To Do). Action: None.

## Fixed
- Resolved a calculation error where early-payment net-10 discounts were applied to freight and handling surcharges rather than strictly the eligible merchandise subtotal. (C21, KAN-148, To Do). Action: None.
- Resolved an issue where 12-month prepaid software subscription schedules left a $0.02 residual balance in the final recognition period. (C25, KAN-164, To Do). Action: None.

# Northwind Customer Support Module 26.12 Release Notes (In Draft)

## What's New
- Added real-time sentiment analysis indicators on incoming chat transcripts to flag frustrated customers for priority supervisor escalation. (Support agents). Action: None. <!--jira:KAN-73-->
- Omnichannel Ticket Merge & Split. (None). Action: None. <!--jira:KAN-111-->
- During active ticket triage, the agent workspace now surfaces the top three matching help center articles based on customer intent and inserts trackable article links in one click. (Support Agents, Knowledge Managers). Action: None. <!--jira:KAN-116-->
- Support agents can now merge duplicate customer inquiries from email, live chat, and social channels into a single chronological thread, or split multi-issue tickets into separate child cases without losing attachment history. (Support Agents, Team Leads). Action: None. <!--jira:KAN-133-->
- Customers can now initiate self-service warranty exchanges directly from their order history page, generating prepaid return shipping labels and linking the RMA tracking number automatically to a support case. (Support Agents, Returns Coordinators). Action: Configure eligible return windows in Support > Self-Service RMA. <!--jira:KAN-151-->
- Support specialists can now request a one-click browser co-browsing session with sensitive form fields automatically masked, allowing agents to highlight UI controls directly on the customer screen. (Tier-2 Support Agents, Technical Specialists). Action: Enable co-browsing permissions in Support > Channel Settings. <!--jira:KAN-153-->
- Completed phone support calls now automatically attach a structured call transcript summary and extracted follow-up tasks directly to the customer ticket timeline. (Support Agents, Team Leads). Action: Enable call transcription in Support > Voice Channels. <!--jira:KAN-165-->
- Support and account specialists now receive automated 30-day renewal health alerts whenever customer product usage drops by more than 25% month-over-month, paired with guided outreach templates. (Customer Success Managers, Senior Support Agents). Action: Configure health thresholds in Support > Retention Alerts. <!--jira:KAN-174-->
- Automated Sentiment-Driven Escalation Routing. (None). Action: None. <!--jira:KAN-184-->

## Improvements
- Added automatic language detection and inline machine translation for incoming customer chat and email messages across 25 supported languages. (Support agents). Action: None. <!--jira:KAN-74-->
- Live SLA Countdown Indicators. (None). Action: None. <!--jira:KAN-112-->
- Canned Response Macro Variables. (None). Action: None. <!--jira:KAN-113-->
- When an active service incident is declared, the customer chat widget automatically displays a localized status notice and suppresses duplicate incident ticket creation until. (Support Supervisors, Incident Managers). Action: Configure incident triggers in Chat Widget > Status Rules. <!--jira:KAN-118-->
- Ticket queues now display color-coded SLA countdown badges that turn amber 30 minutes before breach and red upon expiration. (Support Agents, Supervisors). Action: None. <!--jira:KAN-134-->
- Incoming email and chat replies expressing repeated frustration or urgent cancellation intent are now automatically flagged with a high-priority sentiment indicator for rapid supervisor review. (Support Supervisors, Senior Agents). Action: None. <!--jira:KAN-152-->

## Fixed
- The filter pagination on the Escalated Tickets dashboard when viewing more than 500 open records. (Support agents). Action: None. <!--jira:KAN-46-->
- Fixed custom ticket view filters resetting to default queues whenever an agent refreshed their browser session. (Support agents). Action: None. <!--jira:KAN-103-->
- CSAT Survey Link Expiration. (None). Action: None. <!--jira:KAN-114-->
- Fixed an issue where multi-page PDF screenshots uploaded by customers failed to render inline inside the agent ticket timeline. (None). Action: None. <!--jira:KAN-117-->
- Resolved an issue where regional public holidays configured in the support schedule were ignored when calculating automated out-of-office email replies. (Support Operations, Team Leads). Action: None. <!--jira:KAN-154-->
- Resolved a bug where private agent whisper notes from a secondary merged ticket temporarily appeared in the public customer portal timeline. (None). Action: None. <!--jira:KAN-177-->
- Custom SLA Holiday Calendar Override. (None). Action: None. <!--jira:KAN-185-->

## Known Issues
- Escalation Tier Routing. (None). Action: None. <!--jira:KAN-115-->
- Running a bulk tag-removal macro on more than 500 closed tickets simultaneously leaves up to 10% of records unchanged until the search index refreshes. Workaround: Run bulk tag edits in batches of 200 tickets or fewer. (Support Supervisors). Action: None. <!--jira:KAN-166-->

## Changes in Draft (Jira status: To Do)
## What's New
- Support agents can now merge duplicate customer inquiries from email, live chat, and social channels into a single chronological thread, or split multi-issue tickets into separate child cases without losing attachment history. (C23, KAN-133, To Do). Action: None.
- Customers can now initiate self-service warranty exchanges directly from their order history page, generating prepaid return shipping labels and linking the RMA tracking number automatically to a support case. (C25, KAN-151, To Do). Action: Configure eligible return windows in Support > Self-Service RMA.
- Support specialists can now request a one-click browser co-browsing session with sensitive form fields automatically masked, allowing agents to highlight UI controls directly on the customer screen. (C27, KAN-153, To Do). Action: Enable co-browsing permissions in Support > Channel Settings.
- Completed phone support calls now automatically attach a structured call transcript summary and extracted follow-up tasks directly to the customer ticket timeline. (C29, KAN-165, To Do). Action: Enable call transcription in Support > Voice Channels.
- Support and account specialists now receive automated 30-day renewal health alerts whenever customer product usage drops by more than 25% month-over-month, paired with guided outreach templates. (C31, KAN-174, To Do). Action: Configure health thresholds in Support > Retention Alerts.

## Improvements
- Ticket queues now display color-coded SLA countdown badges that turn amber 30 minutes before breach and red upon expiration. (C24, KAN-134, To Do). Action: None.
- Incoming email and chat replies expressing repeated frustration or urgent cancellation intent are now automatically flagged with a high-priority sentiment indicator for rapid supervisor review. (C26, KAN-152, To Do). Action: None.

## Fixed
- Fixed custom ticket view filters resetting to default queues whenever an agent refreshed their browser session. (C14, KAN-103, To Do). Action: None.
- Resolved an issue where regional public holidays configured in the support schedule were ignored when calculating automated out-of-office email replies. (C28, KAN-154, To Do). Action: None.

## Known Issues
- Running a bulk tag-removal macro on more than 500 closed tickets simultaneously leaves up to 10% of records unchanged until the search index refreshes. Workaround: Run bulk tag edits in batches of 200 tickets or fewer. (C30, KAN-166, To Do). Action: None.

# Northwind Supply Chain Module 26.12 Release Notes (In Draft)

## What's New
- Dynamic port congestion rerouting suggests alternate maritime ports and inland rail hubs when vessel dwell times exceed 72 hours. (Logistics coordinators). Action: None. <!--jira:KAN-58-->
- Added multi-tier supplier risk heatmaps tracking geopolitical alerts, weather disruptions, and single-source component dependencies. (Procurement specialists). Action: None. <!--jira:KAN-59-->
- Automated customs HS code validation flags missing commercial invoice fields and tariff mismatches before cross-border dispatch. (Trade compliance specialists). Action: Enable HS Code Pre-Check in Compliance Settings. <!--jira:KAN-60-->
- Demand forecasting engine incorporates promotional lift overrides and regional holiday calendars for SKU replenishment runs. (Inventory planners). Action: None. <!--jira:KAN-64-->
- Cycle count variance workflows allow warehouse supervisors to approve or recount bin discrepancies directly from handheld RF scanners. (Warehouse operators). Action: None. <!--jira:KAN-57-->
- Introduced IoT container seal tamper alerts that immediately notify security and logistics teams when unauthorized door openings occur in transit. (Logistics coordinators). Action: None. <!--jira:KAN-99-->
- Automated carrier rate shopping compares real-time LTL and FTL freight quotes across contracted carriers prior to shipment tender. (None). Action: None. <!--jira:KAN-106-->
- Predictive low-stock reorder alerts calculate replenishment triggers using rolling 30-day consumption velocity and supplier lead times. (None). Action: None. <!--jira:KAN-107-->
- Carriers and freight brokers can now self-book inbound receiving slots through an external portal synced with live warehouse bay capacity and unloading crew shifts. (Receiving Clerks, Logistics Coordinators). Action: Publish dock availability windows in Warehouse Settings > Dock Schedule. <!--jira:KAN-119-->
- The shipping engine now compares real-time freight quotes across integrated LTL and parcel carriers before generating a bill of lading. Dispatchers can configure preferred transit-time rules or lowest-cost thresholds directly in Shipping Preferences. (Logistics Coordinators, Warehouse Leads). Action: Set carrier priority rules in Shipping Preferences. <!--jira:KAN-135-->
- Warehouse pick lists for perishable and batch-tracked SKUs now automatically enforce First-Expired, First-Out (FEFO) bin sequencing and block scanner confirmation if an associate scans a newer lot ahead of expiring stock. (Warehouse Pickers, Quality Assurance Leads). Action: Enable FEFO rules on tracked item categories in Inventory > Lot Controls. <!--jira:KAN-155-->
- Receiving clerks are now automatically prompted to divert a configurable percentage of incoming vendor pallets to quarantine inspection lanes based on historical supplier defect scores. (Receiving Supervisors, Quality Engineers). Action: Set inspection percentages in Procurement > Vendor Quality. <!--jira:KAN-157-->
- IoT pallet telemetry integrations now trigger instant quarantine holds and quality assurance notifications whenever refrigerated transit temperatures breach configured tolerances during cold-chain transport. (Cold-Chain Logistics, Quality Assurance). Action: Set temperature thresholds in Warehouse > Telemetry Rules. <!--jira:KAN-167-->
- Ocean freight tracking feeds now flag inbound container shipments facing multi-day port dwell delays and recommend alternate inland rail transshipment hubs to protect factory production schedules. (Global Logistics Managers, Import Planners). Action: Enable port risk alerts in Transportation > Ocean Visibility. <!--jira:KAN-175-->
- Automated carrier detention and demurrage fee auditing validates invoiced waiting charges against GPS gate-in and gate-out timestamps before approval. (None). Action: None. <!--jira:KAN-186-->

## Improvements
- Safety stock threshold alerts now factor in regional transit lead times and seasonal demand spikes. (Inventory planners). Action: Review and update lead-time buffers in Inventory Rules. <!--jira:KAN-51-->
- Cold-chain telemetry logs display temperature excursion timestamps alongside carrier handover checkpoints. (Logistics coordinators). Action: None. <!--jira:KAN-53-->
- The Lot Traceability search now resolves backward and forward batch genealogy across raw materials, sub-assemblies, and finished goods in under 3 seconds. (Quality assurance teams). Action: None. <!--jira:KAN-61-->
- Dock door appointment scheduler automatically adjusts unloading slot durations based on pallet count and hazardous material flags. (Warehouse operators). Action: None. <!--jira:KAN-62-->
- Demurrage and detention cost estimator calculates daily container storage penalties 48 hours prior to free-time expiration. (Logistics coordinators). Action: Configure carrier free-time thresholds in Freight Rules. <!--jira:KAN-63-->
- Webhook payloads for ERP inventory syncs now include warehouse zone codes and batch expiration dates. (Supply chain administrators). Action: Update ERP webhook mapping if consuming batch metadata. <!--jira:KAN-65-->
- Fixed duplicate carrier webhook status updates that caused delivered pallets to revert to In Transit on the Control Tower map. (Logistics coordinators). Action: None. <!--jira:KAN-68-->
- Added automated carbon footprint calculation per shipment leg to track Scope 3 emissions across ocean, air, and road carriers. (Logistics coordinators). Action: None. <!--jira:KAN-75-->
- Enhanced vendor onboarding portals to automatically validate ISO certifications and insurance expiration dates prior to purchase order issuance. (Procurement specialists). Action: None. <!--jira:KAN-100-->
- Warehouse Bin-Location Barcode Scanning. (None). Action: None. <!--jira:KAN-108-->
- Incoming Advance Shipping Notices (ASNs) tagged for cross-dock fulfillment now bypass standard putaway rules and route directly to outbound staging lanes, reducing dock-to-stock dwell time across regional hubs. (Warehouse Supervisors, Dispatchers). Action: None. <!--jira:KAN-120-->
- Mobile handheld scanners now validate bin-to-bin transfer scans offline and sync batch movements automatically once Wi-Fi connectivity returns, reducing manual putaway errors across high-volume distribution centers. (Warehouse Operators). Action: Update handheld app to v4.2. <!--jira:KAN-136-->
- Outbound load planning now calculates three-dimensional pallet stacking volume across multi-stop delivery routes to maximize trailer cube utilization and reduce partial truckload shipments. (Transportation Planners, Dispatchers). Action: None. <!--jira:KAN-158-->

## Fixed
- Resolved EDI 856 parsing failures, due to which you can now have alphanumeric prefixes in supplier tracking numbers. (Supply chain administrators). Action: None. <!--jira:KAN-55-->
- Fixed inventory allocation locks that remained active after a backordered transfer request was canceled. (Inventory planners). Action: None. <!--jira:KAN-56-->
- Fixed an issue where cross-docking transfer orders failed to generate pick tickets when inbound containers arrived ahead of schedule. (Warehouse operators). Action: None. <!--jira:KAN-66-->
- Resolved timeout errors when exporting quarterly supplier on-time-in-full (OTIF) audit logs exceeding 50,000 rows. (Supply chain administrators). Action: None. <!--jira:KAN-69-->
- Fixed unit-of-measure conversion mismatches when supplier Advance Shipping Notices listed cartons instead of individual eaches. (Warehouse operators). Action: None. <!--jira:KAN-70-->
- Fixed pallet label barcode printing misalignments on thermal printers when generating multi-SKU mixed-load manifests. (Warehouse operators). Action: None. <!--jira:KAN-101-->
- Split-Shipment Customs Invoice Totals. (None). Action: None. <!--jira:KAN-109-->
- Fixed an issue where canceled purchase orders were inadvertently included in vendor on-time delivery metrics, artificially skewing supplier scorecard lead-time averages. (Procurement Specialists, Buyers). Action: None. <!--jira:KAN-156-->
- Fixed a validation bug that allowed receiving clerks to confirm inbound pallet quantities exceeding the open purchase order line tolerance without supervisor override. (Receiving Clerks, Warehouse Supervisors). Action: None. <!--jira:KAN-168-->

## Known Issues
- Dead-stock ageing reports excluding quarantined inventory held in bonded storage locations. (Inventory planners). Action: None. <!--jira:KAN-71-->
- Backorder Allocation Queue. (None). Action: None. <!--jira:KAN-110-->
- When shipping mixed orders containing both standard items and regulated lithium-battery SKUs, the thermal pack station prints only the primary carrier label and omits the mandatory safety data sheet. (None). Action: Reprint the hazardous material manifest manually from the Compliance Documents tab. <!--jira:KAN-178-->
- Fixed partial pallet label reprint sequences that duplicated master serial shipping container codes (SSCC) when reprinting damaged thermal labels. (None). Action: None. <!--jira:KAN-187-->

## Changes in Draft (Jira status: To Do)
## What's New
- The shipping engine now compares real-time freight quotes across integrated LTL and parcel carriers before generating a bill of lading. Dispatchers can configure preferred transit-time rules or lowest-cost thresholds directly in Shipping Preferences. (C37, KAN-135, To Do). Action: Set carrier priority rules in Shipping Preferences.
- Warehouse pick lists for perishable and batch-tracked SKUs now automatically enforce First-Expired, First-Out (FEFO) bin sequencing and block scanner confirmation if an associate scans a newer lot ahead of expiring stock. (C39, KAN-155, To Do). Action: Enable FEFO rules on tracked item categories in Inventory > Lot Controls.
- Receiving clerks are now automatically prompted to divert a configurable percentage of incoming vendor pallets to quarantine inspection lanes based on historical supplier defect scores. (C41, KAN-157, To Do). Action: Set inspection percentages in Procurement > Vendor Quality.
- Ocean freight tracking feeds now flag inbound container shipments facing multi-day port dwell delays and recommend alternate inland rail transshipment hubs to protect factory production schedules. (C45, KAN-175, To Do). Action: Enable port risk alerts in Transportation > Ocean Visibility.

## Improvements
- Mobile handheld scanners now validate bin-to-bin transfer scans offline and sync batch movements automatically once Wi-Fi connectivity returns, reducing manual putaway errors across high-volume distribution centers. (C38, KAN-136, To Do). Action: Update handheld app to v4.2.
- Outbound load planning now calculates three-dimensional pallet stacking volume across multi-stop delivery routes to maximize trailer cube utilization and reduce partial truckload shipments. (C42, KAN-158, To Do). Action: None.

## Fixed
- Fixed an issue where canceled purchase orders were inadvertently included in vendor on-time delivery metrics, artificially skewing supplier scorecard lead-time averages. (C40, KAN-156, To Do). Action: None.
- Fixed a validation bug that allowed receiving clerks to confirm inbound pallet quantities exceeding the open purchase order line tolerance without supervisor override. (C44, KAN-168, To Do). Action: None.
