# sample-1 In Review

## Changes in Review (Jira status: Review)
- System administrators can now set mandatory expiration lifespans on service account tokens and trigger automated email reminders to token owners 14 days prior to revocation. (C19, KAN-121). Action: Configure token policies in Security > API Keys.
- System audit trails now record before-and-after values whenever privileged administrators modify user email addresses, tax IDs, or bank routing fields across master records. (C20, KAN-122). Action: None.
- HR and IT administrators can now schedule future deactivation timestamps for departing employees and automatically transfer ownership of their saved reports and scheduled workflows to a designated manager. (C21, KAN-123). Action: None.
- Super administrators can now assign regional branch managers to manage user password resets, device enrollments, and group memberships strictly within their designated regional branch without exposing global tenant settings. (C24, KAN-139). Action: Define regional scopes in Admin > Organizational Units.
- Outbound system event webhooks now automatically retry failed deliveries using exponential backoff over 24 hours and preserve undelivered payloads in an inspectable dead-letter queue for one-click replay. (C25, KAN-140). Action: None.
- Administrators can now grant time-bound elevated permissions to support engineers or auditors for up to 4 hours, with automatic privilege revocation and full session transcript logging upon expiration. (C26, KAN-141). Action: Configure approval workflows in Security > Privileged Access.
- Fixed an issue where nested identity provider groups took up to 30 minutes to propagate newly added members into downstream application role assignments. (C27, KAN-142). Action: None.
- System administrators now receive automated dashboard warnings and email digests 30 days prior to SAML signing certificate expiration, accompanied by a guided zero-downtime key rollover wizard. (C28, KAN-159). Action: Verify notification recipients in Security > SSO Certificates.
- The administrative storage console now displays per-department file consumption metrics alongside one-click cleanup filters for orphaned temporary exports. (C29, KAN-160). Action: None.
- System administrators can now enforce a global 90-day rotation policy on machine-to-machine API credentials, automatically disabling unrotated tokens and notifying technical owners prior to deactivation. (C30, KAN-169). Action: Enable key rotation policies in Security > Service Accounts.
- Real-time security and configuration audit events can now be streamed directly to external SIEM endpoints with sub-minute latency and built-in JSON schema validation. (C31, KAN-170). Action: None.

# sample-2 In Review

## Changes in Review (Jira status: Review)
- Store cashiers now submit end-of-shift till counts without viewing expected system totals beforehand, reducing reconciliation bias and automatically flagging variance discrepancies above regional thresholds. (C18, KAN-126). Action: Enable blind close mode in Store Settings > Cash Management.
- Customers completing in-store checkouts can now scan a terminal QR code to receive an itemized digital receipt and automatically register serialized electronics for manufacturer warranty tracking without sharing personal email addresses at the counter. (C23, KAN-143). Action: Enable QR receipt prompts in POS Terminal Settings > Customer Receipts.
- Store fulfillment tablets now trigger an audible chime and pin customer order details to the top of the dispatch queue the moment a shopper enters the store parking geofence. (C24, KAN-144). Action: None.
- Regional merchandisers can now trigger automated inter-branch transfer orders to move slow-moving apparel sizes from overstocked suburban branches to high-velocity flagship locations. (C25, KAN-145). Action: Enable transfer thresholds in Store Inventory > Rebalancing.
- When a customer pays with two separate physical gift cards in a single transaction, the thermal receipt footer displays the remaining balance for only the second card. Workaround: Verify the first card balance via the POS balance inquiry shortcut. (C26, KAN-146). Action: None.
- Store associates can now look up customer event registries directly at the POS register and automatically mark purchased items as fulfilled across online and mobile channels. (C27, KAN-161). Action: None.
- Customers scanning garment tags inside store fitting rooms can request alternate sizes or colors directly to associate wristwatches and aisle tablets without leaving the booth. (C29, KAN-171). Action: Pair fitting room beacons in Store Operations > Floor Devices.

# sample-3 In Review

## Changes in Review (Jira status: Review)
- The consolidation engine now detects matching intercompany receivables and payables across subsidiary ledgers and generates draft elimination journal entries at month-end close. (C18, KAN-131). Action: Map intercompany account pairs in Accounting > Consolidation Setup.
- Capitalized equipment purchases now automatically generate monthly straight-line or declining-balance depreciation journal entries upon asset activation and post directly to designated expense accounts. (C20, KAN-147). Action: Assign default asset class lifespans in Finance > Fixed Assets.
- Resolved a calculation error where early-payment net-10 discounts were applied to freight and handling surcharges rather than strictly the eligible merchandise subtotal. (C21, KAN-148). Action: None.
- Employees uploading mobile photos of travel and meal receipts now have merchant names, tax amounts, and transaction dates automatically matched against imported corporate card feed lines. (C22, KAN-149). Action: Enable OCR matching in Expenses > Card Feeds.
- Treasury teams can now model weekly cash inflows and outflows by combining open accounts receivable aging buckets with scheduled vendor payment runs in an interactive scenario view. (C23, KAN-150). Action: None.
- The tax compliance engine now tracks cumulative revenue and transaction counts across jurisdictions in real time, alerting tax managers as soon as regional nexus thresholds are approached. (C24, KAN-163). Action: Review jurisdiction alerts in Finance > Tax Compliance.
- Resolved an issue where 12-month prepaid software subscription schedules left a $0.02 residual balance in the final recognition period. (C25, KAN-164). Action: None.
- Accounting teams can now tag recurring expense accruals to auto-reverse on the first business day of the subsequent fiscal period without manual journal duplication. (C26, KAN-172). Action: Enable auto-reversal flags in General Ledger > Journal Templates.
- The treasury module now automatically computes daily accrued interest across internal subsidiary loan agreements using configurable benchmark rates and day-count conventions. (C27, KAN-173). Action: None.

# sample-4 In Review

## Changes in Review (Jira status: Review)
- Fixed custom ticket view filters resetting to default queues whenever an agent refreshed their browser session. (C14, KAN-103). Action: None.
- Support agents can now merge duplicate customer inquiries from email, live chat, and social channels into a single chronological thread, or split multi-issue tickets into separate child cases without losing attachment history. (C23, KAN-133). Action: None.
- Ticket queues now display color-coded SLA countdown badges that turn amber 30 minutes before breach and red upon expiration. (C24, KAN-134). Action: None.
- Customers can now initiate self-service warranty exchanges directly from their order history page, generating prepaid return shipping labels and linking the RMA tracking number automatically to a support case. (C25, KAN-151). Action: Configure eligible return windows in Support > Self-Service RMA.
- Incoming email and chat replies expressing repeated frustration or urgent cancellation intent are now automatically flagged with a high-priority sentiment indicator for rapid supervisor review. (C26, KAN-152). Action: None.
- Support specialists can now request a one-click browser co-browsing session with sensitive form fields automatically masked, allowing agents to highlight UI controls directly on the customer screen. (C27, KAN-153). Action: Enable co-browsing permissions in Support > Channel Settings.
- Resolved an issue where regional public holidays configured in the support schedule were ignored when calculating automated out-of-office email replies. (C28, KAN-154). Action: None.
- Completed phone support calls now automatically attach a structured call transcript summary and extracted follow-up tasks directly to the customer ticket timeline. (C29, KAN-165). Action: Enable call transcription in Support > Voice Channels.
- Running a bulk tag-removal macro on more than 500 closed tickets simultaneously leaves up to 10% of records unchanged until the search index refreshes. Workaround: Run bulk tag edits in batches of 200 tickets or fewer. (C30, KAN-166). Action: None.
- Support and account specialists now receive automated 30-day renewal health alerts whenever customer product usage drops by more than 25% month-over-month, paired with guided outreach templates. (C31, KAN-174). Action: Configure health thresholds in Support > Retention Alerts.

# sample-5 In Review

## Changes in Review (Jira status: Review)
- The shipping engine now compares real-time freight quotes across integrated LTL and parcel carriers before generating a bill of lading. Dispatchers can configure preferred transit-time rules or lowest-cost thresholds directly in Shipping Preferences. (C37, KAN-135). Action: Set carrier priority rules in Shipping Preferences.
- Mobile handheld scanners now validate bin-to-bin transfer scans offline and sync batch movements automatically once Wi-Fi connectivity returns, reducing manual putaway errors across high-volume distribution centers. (C38, KAN-136). Action: Update handheld app to v4.2.
- Warehouse pick lists for perishable and batch-tracked SKUs now automatically enforce First-Expired, First-Out (FEFO) bin sequencing and block scanner confirmation if an associate scans a newer lot ahead of expiring stock. (C39, KAN-155). Action: Enable FEFO rules on tracked item categories in Inventory > Lot Controls.
- Fixed an issue where canceled purchase orders were inadvertently included in vendor on-time delivery metrics, artificially skewing supplier scorecard lead-time averages. (C40, KAN-156). Action: None.
- Receiving clerks are now automatically prompted to divert a configurable percentage of incoming vendor pallets to quarantine inspection lanes based on historical supplier defect scores. (C41, KAN-157). Action: Set inspection percentages in Procurement > Vendor Quality.
- Outbound load planning now calculates three-dimensional pallet stacking volume across multi-stop delivery routes to maximize trailer cube utilization and reduce partial truckload shipments. (C42, KAN-158). Action: None.
- Fixed a validation bug that allowed receiving clerks to confirm inbound pallet quantities exceeding the open purchase order line tolerance without supervisor override. (C44, KAN-168). Action: None.
- Ocean freight tracking feeds now flag inbound container shipments facing multi-day port dwell delays and recommend alternate inland rail transshipment hubs to protect factory production schedules. (C45, KAN-175). Action: Enable port risk alerts in Transportation > Ocean Visibility.
