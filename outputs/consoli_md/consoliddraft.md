# Northwind Admin Staff Module 26.12 Release Notes (In Draft)

## What's New
- System administrators can now set mandatory expiration lifespans on service account tokens and trigger automated email reminders to token owners 14 days prior to revocation. (System Admins, Security Operations). Action: Configure token policies in Security > API Keys. <!--jira:KAN-121-->
- Super administrators can now assign regional branch managers to manage user password resets, device enrollments, and group memberships strictly within their designated regional branch without exposing global tenant settings. (Super Admins, Regional IT Leads). Action: Define regional scopes in Admin > Organizational Units. <!--jira:KAN-139-->
- Administrators can now grant time-bound elevated permissions to support engineers or auditors for up to 4 hours, with automatic privilege revocation and full session transcript logging upon expiration. (Security Admins, Compliance Officers). Action: Configure approval workflows in Security > Privileged Access. <!--jira:KAN-141-->
- System administrators now receive automated dashboard warnings and email digests 30 days prior to SAML signing certificate expiration, accompanied by a guided zero-downtime key rollover wizard. (Identity Admins, IT Security). Action: Verify notification recipients in Security > SSO Certificates. <!--jira:KAN-159-->
- System administrators can now enforce a global 90-day rotation policy on machine-to-machine API credentials, automatically disabling unrotated tokens and notifying technical owners prior to deactivation. (Security Admins, DevOps Leads). Action: Enable key rotation policies in Security > Service Accounts. <!--jira:KAN-169-->

## Improvements
- System audit trails now record before-and-after values whenever privileged administrators modify user email addresses, tax IDs, or bank routing fields across master records. (Compliance Officers, System Admins). Action: None. <!--jira:KAN-122-->
- HR and IT administrators can now schedule future deactivation timestamps for departing employees and automatically transfer ownership of their saved reports and scheduled workflows to a designated manager. (HR Operations, System Admins). Action: None. <!--jira:KAN-123-->
- Outbound system event webhooks now automatically retry failed deliveries using exponential backoff over 24 hours and preserve undelivered payloads in an inspectable dead-letter queue for one-click replay. (System Admins, Integration Engineers). Action: None. <!--jira:KAN-140-->
- The administrative storage console now displays per-department file consumption metrics alongside one-click cleanup filters for orphaned temporary exports. (System Admins). Action: None. <!--jira:KAN-160-->
- Real-time security and configuration audit events can now be streamed directly to external SIEM endpoints with sub-minute latency and built-in JSON schema validation. (Compliance Officers, Security Operations). Action: None. <!--jira:KAN-170-->

## Fixed
- Fixed an issue where nested identity provider groups took up to 30 minutes to propagate newly added members into downstream application role assignments. (System Admins, IT Operations). Action: None. <!--jira:KAN-142-->

## Changes in Draft (Jira status: To Do)
None.

# Northwind Retail Module 26.12 Release Notes (In Draft)

## What's New
- Store cashiers now submit end-of-shift till counts without viewing expected system totals beforehand, reducing reconciliation bias and automatically flagging variance discrepancies above regional thresholds. (Cashiers, Store Managers). Action: Enable blind close mode in Store Settings > Cash Management. <!--jira:KAN-126-->
- Customers completing in-store checkouts can now scan a terminal QR code to receive an itemized digital receipt and automatically register serialized electronics for manufacturer warranty tracking without sharing personal email addresses at the counter. (Cashiers, Store Managers). Action: Enable QR receipt prompts in POS Terminal Settings > Customer Receipts. <!--jira:KAN-143-->
- Regional merchandisers can now trigger automated inter-branch transfer orders to move slow-moving apparel sizes from overstocked suburban branches to high-velocity flagship locations. (Regional Merchandisers, Store Managers). Action: Enable transfer thresholds in Store Inventory > Rebalancing. <!--jira:KAN-145-->
- Store associates can now look up customer event registries directly at the POS register and automatically mark purchased items as fulfilled across online and mobile channels. (Sales Associates, Store Managers). Action: None. <!--jira:KAN-161-->
- Customers scanning garment tags inside store fitting rooms can request alternate sizes or colors directly to associate wristwatches and aisle tablets without leaving the booth. (Sales Associates, Store Supervisors). Action: Pair fitting room beacons in Store Operations > Floor Devices. <!--jira:KAN-171-->

## Improvements
- Store fulfillment tablets now trigger an audible chime and pin customer order details to the top of the dispatch queue the moment a shopper enters the store parking geofence. (Fulfillment Associates, Store Supervisors). Action: None. <!--jira:KAN-144-->

## Known Issues
- When a customer pays with two separate physical gift cards in a single transaction, the thermal receipt footer displays the remaining balance for only the second card. Workaround: Verify the first card balance via the POS balance inquiry shortcut. (Cashiers, Store Supervisors). Action: None. <!--jira:KAN-146-->

## Changes in Draft (Jira status: To Do)
None.

# Northwind Finance Module 26.12 Release Notes (In Draft)

## What's New
- The consolidation engine now detects matching intercompany receivables and payables across subsidiary ledgers and generates draft elimination journal entries at month-end close. (Controllers, Senior Accountants). Action: Map intercompany account pairs in Accounting > Consolidation Setup. <!--jira:KAN-131-->
- Capitalized equipment purchases now automatically generate monthly straight-line or declining-balance depreciation journal entries upon asset activation and post directly to designated expense accounts. (Fixed Asset Accountants, Controllers). Action: Assign default asset class lifespans in Finance > Fixed Assets. <!--jira:KAN-147-->
- Employees uploading mobile photos of travel and meal receipts now have merchant names, tax amounts, and transaction dates automatically matched against imported corporate card feed lines. (Expense Auditors, Accounts Payable). Action: Enable OCR matching in Expenses > Card Feeds. <!--jira:KAN-149-->
- The tax compliance engine now tracks cumulative revenue and transaction counts across jurisdictions in real time, alerting tax managers as soon as regional nexus thresholds are approached. (Tax Managers, Controllers). Action: Review jurisdiction alerts in Finance > Tax Compliance. <!--jira:KAN-163-->
- Accounting teams can now tag recurring expense accruals to auto-reverse on the first business day of the subsequent fiscal period without manual journal duplication. (Senior Accountants, Controllers). Action: Enable auto-reversal flags in General Ledger > Journal Templates. <!--jira:KAN-172-->

## Improvements
- Accounts payable clerks now receive inline warning badges on vendor bills whenever cumulative year-to-date payments approach statutory tax reporting thresholds. (Accounts Payable). Action: None. <!--jira:KAN-132-->
- Treasury teams can now model weekly cash inflows and outflows by combining open accounts receivable aging buckets with scheduled vendor payment runs in an interactive scenario view. (Treasury Managers, CFOs). Action: None. <!--jira:KAN-150-->
- The treasury module now automatically computes daily accrued interest across internal subsidiary loan agreements using configurable benchmark rates and day-count conventions. (Treasury Analysts, Controllers). Action: None. <!--jira:KAN-173-->

## Fixed
- Resolved a calculation error where early-payment net-10 discounts were applied to freight and handling surcharges rather than strictly the eligible merchandise subtotal. (Accounts Payable). Action: None. <!--jira:KAN-148-->
- Resolved an issue where 12-month prepaid software subscription schedules left a $0.02 residual balance in the final recognition period. (General Ledger Accountants). Action: None. <!--jira:KAN-164-->

## Changes in Draft (Jira status: To Do)
## Improvements
- Accounts payable clerks now receive inline warning badges on vendor bills whenever cumulative year-to-date payments approach statutory tax reporting thresholds. (C19, KAN-132, To Do). Action: None.

# Northwind Customer Support Module 26.12 Release Notes (In Draft)

## What's New
- Support agents can now merge duplicate customer inquiries from email, live chat, and social channels into a single chronological thread, or split multi-issue tickets into separate child cases without losing attachment history. (Support Agents, Team Leads). Action: None. <!--jira:KAN-133-->
- Customers can now initiate self-service warranty exchanges directly from their order history page, generating prepaid return shipping labels and linking the RMA tracking number automatically to a support case. (Support Agents, Returns Coordinators). Action: Configure eligible return windows in Support > Self-Service RMA. <!--jira:KAN-151-->
- Support specialists can now request a one-click browser co-browsing session with sensitive form fields automatically masked, allowing agents to highlight UI controls directly on the customer screen. (Tier-2 Support Agents, Technical Specialists). Action: Enable co-browsing permissions in Support > Channel Settings. <!--jira:KAN-153-->
- Completed phone support calls now automatically attach a structured call transcript summary and extracted follow-up tasks directly to the customer ticket timeline. (Support Agents, Team Leads). Action: Enable call transcription in Support > Voice Channels. <!--jira:KAN-165-->
- Support and account specialists now receive automated 30-day renewal health alerts whenever customer product usage drops by more than 25% month-over-month, paired with guided outreach templates. (Customer Success Managers, Senior Support Agents). Action: Configure health thresholds in Support > Retention Alerts. <!--jira:KAN-174-->

## Improvements
- Ticket queues now display color-coded SLA countdown badges that turn amber 30 minutes before breach and red upon expiration. (Support Agents, Supervisors). Action: None. <!--jira:KAN-134-->
- Incoming email and chat replies expressing repeated frustration or urgent cancellation intent are now automatically flagged with a high-priority sentiment indicator for rapid supervisor review. (Support Supervisors, Senior Agents). Action: None. <!--jira:KAN-152-->

## Fixed
- Fixed custom ticket view filters resetting to default queues whenever an agent refreshed their browser session. (Support agents). Action: None. <!--jira:KAN-103-->
- Resolved an issue where regional public holidays configured in the support schedule were ignored when calculating automated out-of-office email replies. (Support Operations, Team Leads). Action: None. <!--jira:KAN-154-->

## Known Issues
- Running a bulk tag-removal macro on more than 500 closed tickets simultaneously leaves up to 10% of records unchanged until the search index refreshes. Workaround: Run bulk tag edits in batches of 200 tickets or fewer. (Support Supervisors). Action: None. <!--jira:KAN-166-->

## Changes in Draft (Jira status: To Do)
None.

# Northwind Supply Chain Module 26.12 Release Notes (In Draft)

## What's New
- The shipping engine now compares real-time freight quotes across integrated LTL and parcel carriers before generating a bill of lading. Dispatchers can configure preferred transit-time rules or lowest-cost thresholds directly in Shipping Preferences. (Logistics Coordinators, Warehouse Leads). Action: Set carrier priority rules in Shipping Preferences. <!--jira:KAN-135-->
- Warehouse pick lists for perishable and batch-tracked SKUs now automatically enforce First-Expired, First-Out (FEFO) bin sequencing and block scanner confirmation if an associate scans a newer lot ahead of expiring stock. (Warehouse Pickers, Quality Assurance Leads). Action: Enable FEFO rules on tracked item categories in Inventory > Lot Controls. <!--jira:KAN-155-->
- Receiving clerks are now automatically prompted to divert a configurable percentage of incoming vendor pallets to quarantine inspection lanes based on historical supplier defect scores. (Receiving Supervisors, Quality Engineers). Action: Set inspection percentages in Procurement > Vendor Quality. <!--jira:KAN-157-->
- Ocean freight tracking feeds now flag inbound container shipments facing multi-day port dwell delays and recommend alternate inland rail transshipment hubs to protect factory production schedules. (Global Logistics Managers, Import Planners). Action: Enable port risk alerts in Transportation > Ocean Visibility. <!--jira:KAN-175-->
- Automated Carrier Detention & Demurrage Fee Auditing (None). Action: None.

## Improvements
- Mobile handheld scanners now validate bin-to-bin transfer scans offline and sync batch movements automatically once Wi-Fi connectivity returns, reducing manual putaway errors across high-volume distribution centers. (Warehouse Operators). Action: Update handheld app to v4.2. <!--jira:KAN-136-->
- Outbound load planning now calculates three-dimensional pallet stacking volume across multi-stop delivery routes to maximize trailer cube utilization and reduce partial truckload shipments. (Transportation Planners, Dispatchers). Action: None. <!--jira:KAN-158-->

## Fixed
- Fixed an issue where canceled purchase orders were inadvertently included in vendor on-time delivery metrics, artificially skewing supplier scorecard lead-time averages. (Procurement Specialists, Buyers). Action: None. <!--jira:KAN-156-->
- Fixed a validation bug that allowed receiving clerks to confirm inbound pallet quantities exceeding the open purchase order line tolerance without supervisor override. (Receiving Clerks, Warehouse Supervisors). Action: None. <!--jira:KAN-168-->

## Known Issues
- Partial Pallet Label Reprint Sequence (None). Action: None.

## Changes in Draft (Jira status: To Do)
None.
