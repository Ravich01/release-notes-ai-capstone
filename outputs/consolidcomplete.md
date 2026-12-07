# Northwind Admin Staff Module 26.12 Release Notes

## What's New
- Added dark mode option in admin system settings (All users). Action: None.

## Improvements
- Faster sign in on slow networks (Mobile users). Action: None.
- Improved search relevance (All users). Action: None.

## Fixed
- Fixed dashboard not saving preferences (All users). Action: None.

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

## Improvements
- Locator preference is saved locally and kept across all Object Spy sessions for a user (Automation testers). Action: None.
- Git integration workflow updated to stop repeated incorrect Task modification notifications (Automation testers). Action: None.

## Fixed
- Reports and Dashboard access failed when the Northwind Server URL contained blank spaces (Automation testers). Action: None.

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
- Cycle count variance workflows allow warehouse supervisors to approve or recount bin discrepancies directly from handheld RF scanners (Warehouse operators). Action: None.

## Improvements
- Bulk CSV import for freight rate cards validates currency codes and weight brackets before committing updates (Logistics coordinators). Action: None.

## Fixed
- Fixed an issue where split shipments across multiple containers showed partial fulfillment as closed in the vendor portal (Logistics coordinators). Action: None.
- Resolved EDI 856 parsing failures when supplier tracking numbers contained alphanumeric prefixes (Supply chain administrators). Action: None.
- Fixed inventory allocation locks that remained active after a backordered transfer request was canceled (Inventory planners). Action: None.
