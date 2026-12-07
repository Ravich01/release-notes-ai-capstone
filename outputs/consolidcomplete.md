# Northwind Admin Staff Module 26.12 Release Notes

## What's New
- Added dark mode option in admin system settings (All users). Action: None.
- Added role-based access control (RBAC) policy templates allowing administrators to clone permission sets across regional departments in one click (System administrators). Action: None.
- Automated employee onboarding and offboarding workflows provision SSO accounts, assign module licenses, and revoke API tokens based on HR directory status changes (IT administrators). Action: Connect HRIS directory sync in Identity Settings.

## Improvements
- Faster sign in on slow networks (Mobile users). Action: None.
- Dashboard loads 40% faster for large teams (Team admins). Action: None.
- Improved search relevance (All users). Action: None.
- Automated license utilization alerts notify department heads when inactive user seats exceed 30 days so unused licenses can be reclaimed (System administrators). Action: Set inactivity threshold in License Management.
- Facility maintenance ticketing routes IT hardware, HVAC, and office supply requests to designated vendor queues with SLA tracking (Facilities coordinators). Action: None.

## Fixed
- Fixed dashboard not saving preferences (All users). Action: None.
- Fixed an issue where SAML 2.0 single sign-on sessions expired prematurely when users switched between sub-modules in separate browser tabs (IT administrators). Action: None.
- Resolved CSV export formatting errors that dropped leading zeros from employee badge IDs and cost-center codes (HR administrators). Action: None.
- Fixed custom email notification templates reverting to default branding after system maintenance updates (System administrators). Action: None.

## Known Issues
- Notifications may arrive up to 5 minutes late on Android (Android users). Action: Check notification settings after update.

# Northwind Retail Module 26.12 Release Notes

## Breaking Changes
- Removed legacy v1 export API; use the v2 export endpoint instead (Integration developers). Action: Migrate to v2 export endpoint before upgrading.

## What's New
- Added scheduled exports (Team admins). Action: None.

## Improvements
- Sign in now remembers device for 30 days (All users). Action: None.

## Fixed
- Fixed incorrect time zone on weekly reports (Analysts). Action: None.

# Northwind Finance Module 26.12 Release Notes

## What's New
- Real-time cash flow forecasting dashboard models 13-week liquidity projections using open receivables, scheduled payables, and payroll commitments (Financial planners). Action: None.

## Improvements
- General ledger journal entry bulk uploader validates balanced debit and credit totals and active account codes prior to posting (Staff accountants). Action: None.

## Fixed
- Fixed duplicate ACH payment batch submissions when a treasury approver clicked Submit twice during slow gateway responses (Treasury analysts). Action: None.

# Northwind Customer Support Module 26.12 Release Notes

## What's New
- AI-assisted ticket routing automatically classifies incoming customer emails by urgency and assigns them to the right tier-1 or tier-2 queue (Support agents). Action: None.
- New self-service Knowledge Base widget allows customers to search troubleshooting articles directly inside the support portal before submitting a ticket (Support administrators). Action: Enable the Knowledge Base widget in Portal Settings.
- Added real-time sentiment analysis indicators on incoming chat transcripts to flag frustrated customers for priority supervisor escalation (Support agents). Action: None.

## Improvements
- CSAT survey triggers can be configured to send after a custom delay window rather than immediately upon ticket closure (Support administrators). Action: Configure the CSAT delay timer in Notification Settings.

## Fixed
- Fixed an issue where inline screenshots pasted into ticket replies failed to render for customers using desktop email clients (Support agents). Action: None.
- Resolved duplicate webhook notifications triggered when a support supervisor reassigned a ticket across regional queues (Support administrators). Action: None.
- Fixed filter pagination on the Escalated Tickets dashboard when viewing more than 500 open records (Support agents). Action: None.

# Northwind Supply Chain Module 26.12 Release Notes

## What's New
- Real-time carrier exception alerts notify logistics coordinators when a shipment is delayed at customs or misses a scheduled hub scan (Logistics coordinators). Action: None.
- Dynamic port congestion rerouting suggests alternate maritime ports and inland rail hubs when vessel dwell times exceed 72 hours (Logistics coordinators). Action: None.
- Added multi-tier supplier risk heatmaps tracking geopolitical alerts, weather disruptions, and single-source component dependencies (Procurement specialists). Action: None.
- Automated customs HS code validation flags missing commercial invoice fields and tariff mismatches before cross-border dispatch (Trade compliance specialists). Action: Enable HS Code Pre-Check in Compliance Settings.
- Cycle count variance workflows allow warehouse supervisors to approve or recount bin discrepancies directly from handheld RF scanners (Warehouse operators). Action: None.

## Improvements
- Bulk CSV import for freight rate cards validates currency codes and weight brackets before committing updates (Logistics coordinators). Action: None.
- Lot traceability search now resolves backward and forward batch genealogy across raw materials, sub-assemblies, and finished goods in under 3 seconds (Quality assurance teams). Action: None.
- Dock door appointment scheduler automatically adjusts unloading slot durations based on pallet count and hazardous material flags (Warehouse operators). Action: None.
- Demurrage and detention cost estimator calculates daily container storage penalties 48 hours prior to free-time expiration (Logistics coordinators). Action: Configure carrier free-time thresholds in Freight Rules.

## Fixed
- Fixed an issue where split shipments across multiple containers showed partial fulfillment as closed in the vendor portal (Logistics coordinators). Action: None.
- Resolved EDI 856 parsing failures when supplier tracking numbers contained alphanumeric prefixes (Supply chain administrators). Action: None.
- Fixed inventory allocation locks that remained active after a backordered transfer request was canceled (Inventory planners). Action: None.
