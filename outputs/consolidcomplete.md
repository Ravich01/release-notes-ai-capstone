# Northwind Admin Staff Module 26.12 Release Notes

## What's New
- Added dark mode option in admin system settings (All users). Action: None.

## Improvements
- Faster sign in on slow networks (Mobile users). Action: None.
- Dashboard loads 40% faster for large teams (Team admins). Action: None.
- Improved search relevance (All users). Action: None.

## Fixed
- Fixed dashboard not saving preferences (All users). Action: None. <!--jira:KAN-12-->

## Known Issues
- Notifications may arrive up to 5 minutes late on Android (Android users). Action: Check notification settings after update. <!--jira:KAN-13-->

# Northwind Retail Module 26.12 Release Notes

## Breaking Changes
- Removed legacy v1 export API; use the v2 export endpoint instead (Integration developers). Action: Migrate to v2 export endpoint before upgrading.

## What's New
- Added scheduled exports (Team admins). Action: None.

## Improvements
- Sign in now remembers device for 30 days (All users). Action: None.

## Fixed
- Fixed incorrect time zone on weekly reports (Analysts). Action: None. <!--jira:KAN-17-->

# Northwind Finance Module 26.12 Release Notes

## What's New
- ASC 606 and IFRS 15 revenue recognition engine automates deferred revenue amortization schedules for multi-year subscription contracts (Revenue accountants). Action: None.
- Real-time cash flow forecasting dashboard models 13-week liquidity projections using open receivables, scheduled payables, and payroll commitments (Financial planners). Action: None.

## Improvements
- General ledger journal entry bulk uploader validates balanced debit and credit totals and active account codes prior to posting (Staff accountants). Action: None.

## Fixed
- Fixed duplicate ACH payment batch submissions when a treasury approver clicked Submit twice during slow gateway responses (Treasury analysts). Action: None. <!--jira:KAN-31-->

# Northwind Customer Support Module 26.12 Release Notes

## What's New
- AI-assisted ticket routing automatically classifies incoming customer emails by urgency and assigns them to the right tier-1 or tier-2 queue (Support agents). Action: None.
- New self-service Knowledge Base widget allows customers to search troubleshooting articles directly inside the support portal before submitting a ticket (Support administrators). Action: Enable the Knowledge Base widget in Portal Settings.
- Added real-time sentiment analysis indicators on incoming chat transcripts to flag frustrated customers for priority supervisor escalation (Support agents). Action: None.

## Improvements
- CSAT survey triggers can be configured to send after a custom delay window rather than immediately upon ticket closure (Support administrators). Action: Configure the CSAT delay timer in Notification Settings.

## Fixed
- Fixed an issue where inline screenshots pasted into ticket replies failed to render for customers using desktop email clients (Support agents). Action: None. <!--jira:KAN-44-->
- Resolved duplicate webhook notifications triggered when a support supervisor reassigned a ticket across regional queues (Support administrators). Action: None. <!--jira:KAN-45-->
- Fixed filter pagination on the Escalated Tickets dashboard when viewing more than 500 open records (Support agents). Action: None. <!--jira:KAN-46-->

# Northwind Supply Chain Module 26.12 Release Notes

## What's New
- Real-time carrier exception alerts notify logistics coordinators when a shipment is delayed at customs or misses a scheduled hub scan (Logistics coordinators). Action: None.
- Added vendor SLA scorecard view to track on-time delivery rates, ASN accuracy, and defect claims across suppliers (Procurement specialists). Action: None.
- Automated RMA and reverse-logistics label generation allows warehouse teams to issue return shipping labels directly from a damaged-goods claim (Warehouse operators). Action: Configure default carrier return accounts in Warehouse Settings.
- Cycle count variance workflows allow warehouse supervisors to approve or recount bin discrepancies directly from handheld RF scanners (Warehouse operators). Action: None.

## Improvements
- Bulk CSV import for freight rate cards validates currency codes and weight brackets before committing updates (Logistics coordinators). Action: None.
- Added automated carbon footprint calculation per shipment leg to track Scope 3 emissions across ocean, air, and road carriers (Logistics coordinators). Action: None.

## Fixed
- Fixed an issue where split shipments across multiple containers showed partial fulfillment as closed in the vendor portal (Logistics coordinators). Action: None. <!--jira:KAN-54-->
- Resolved EDI 856 parsing failures when supplier tracking numbers contained alphanumeric prefixes (Supply chain administrators). Action: None. <!--jira:KAN-55-->
- Fixed inventory allocation locks that remained active after a backordered transfer request was canceled (Inventory planners). Action: None. <!--jira:KAN-56-->
- Resolved currency conversion rounding errors on multi-leg air freight invoices billed in EUR and settled in USD (Procurement specialists). Action: None. <!--jira:KAN-67-->
- Fixed duplicate carrier webhook status updates that caused delivered pallets to revert to In Transit on the Control Tower map (Logistics coordinators). Action: None. <!--jira:KAN-68-->
- Resolved timeout errors when exporting quarterly supplier on-time-in-full (OTIF) audit logs exceeding 50,000 rows (Supply chain administrators). Action: None. <!--jira:KAN-69-->
- Fixed unit-of-measure conversion mismatches when supplier Advance Shipping Notices listed cartons instead of individual eaches (Warehouse operators). Action: None. <!--jira:KAN-70-->
- Fixed dead-stock aging reports excluding quarantined inventory held in bonded storage locations (Inventory planners). Action: None. <!--jira:KAN-71-->
