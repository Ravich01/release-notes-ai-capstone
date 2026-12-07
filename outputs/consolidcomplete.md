# Northwind Admin staff App 2.4 Release Notes (2026-11-18)

## What's New
- Added dark mode option in admin system settings (All users). Action: None.

## Improvements
- Faster sign in on slow networks (Mobile users). Action: None.
- Improved search relevance (All users). Action: None.

## Fixed
- Fixed dashboard not saving preferences (All users). Action: None.

## Known Issues
- Notifications may arrive up to 5 minutes late on Android (Android users). Action: Check notification settings after update.

# Northwind Retail App 2.5 Release Notes (2026-12-02)

## Breaking Changes
- Removed legacy v1 export API; use the v2 export endpoint instead (Integration developers). Action: Migrate to v2 export endpoint before upgrading.

## What's New
- Added scheduled exports (Team admins). Action: None.

## Improvements
- Sign in now remembers device for 30 days (All users). Action: None.

## Fixed
- Fixed incorrect time zone on weekly reports (Analysts). Action: None.

# Northwind Finance App 8.3.0 Release Notes (None)

## Improvements
- Locator preference is saved locally and kept across all Object Spy sessions for a user (Automation testers). Action: None.
- Git integration workflow updated to stop repeated incorrect Task modification notifications (Automation testers). Action: None.

## Fixed
- Reports and Dashboard access failed when the Northwind Server URL contained blank spaces (Automation testers). Action: None.

# Northwind App - Customer Support 8.3.0 Release Notes (None)

## What's New
- AI-assisted ticket routing automatically classifies incoming customer emails by urgency and assigns them to the right tier-1 or tier-2 queue (Support agents). Action: None.
- New self-service Knowledge Base widget allows customers to search troubleshooting articles directly inside the support portal before submitting a ticket (Support administrators). Action: Enable the Knowledge Base widget in Portal Settings.

## Improvements
- CSAT survey triggers can be configured to send after a custom delay window rather than immediately upon ticket closure (Support administrators). Action: Configure the CSAT delay timer in Notification Settings.

## Fixed
- Fixed an issue where inline screenshots pasted into ticket replies failed to render for customers using desktop email clients (Support agents). Action: None.
- Resolved duplicate webhook notifications triggered when a support supervisor reassigned a ticket across regional queues (Support administrators). Action: None.
- Fixed filter pagination on the Escalated Tickets dashboard when viewing more than 500 open records (Support agents). Action: None.

# Northwind App - Supply Chain Support 8.3.0 Release Notes (None)

## What's New
- Cycle count variance workflows allow warehouse supervisors to approve or recount bin discrepancies directly from handheld RF scanners (Warehouse operators). Action: None.

## Improvements
- Safety stock threshold alerts now factor in regional transit lead times and seasonal demand spikes (Inventory planners). Action: Review and update lead-time buffers in Inventory Rules.
- Bulk CSV import for freight rate cards validates currency codes and weight brackets before committing updates (Logistics coordinators). Action: None.

## Fixed
- Fixed an issue where split shipments across multiple containers showed partial fulfillment as closed in the vendor portal (Logistics coordinators). Action: None.
- Resolved EDI 856 parsing failures when supplier tracking numbers contained alphanumeric prefixes (Supply chain administrators). Action: None.
- Fixed inventory allocation locks that remained active after a backordered transfer request was canceled (Inventory planners). Action: None.
