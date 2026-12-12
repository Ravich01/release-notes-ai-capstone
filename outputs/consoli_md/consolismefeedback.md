# sample-1 SMEFeedback

## What's New
- Added dark mode option in Settings (NW-1042). (C1, KAN-7). Action: None.
- Added dark mode option in admin system settings (NW-1042). (C2, KAN-8). Action: None.
- Added role-based access control (RBAC) policy templates allowing administrators to clone permission sets across regional departments in one click. (C9, KAN-86). Action: None.
- Automated employee onboarding and offboarding workflows provision SSO accounts, assign module licenses, and revoke API tokens based on HR directory status changes. (C10, KAN-87). Action: Connect HRIS directory sync in Identity Settings.
- Automated SCIM Group-to-Role Synchronization. (C32, KAN-188). Action: None.

## Improvements
- Faster login on slow networks. (C3, KAN-9). Action: None.
- Improved search relevance. (C8, KAN-14). Action: None.
- Centralized audit log viewer supports filtering user login events, permission escalations, and configuration edits by IP address and date range. (C12, KAN-89). Action: None.
- Bulk user import wizard validates email uniqueness, department codes, and manager hierarchies before creating staff profiles. (C13, KAN-90). Action: None.
- Automated license utilization alerts notify department heads when inactive user seats exceed 30 days so unused licenses can be reclaimed. (C14, KAN-91). Action: Set inactivity threshold in License Management.
- Facility maintenance ticketing routes IT hardware, HVAC, and office supply requests to designated vendor queues with SLA tracking. (C15, KAN-92). Action: None.
- Granular Session IP Binding for Privileged Roles. (C33, KAN-181). Action: None.

## Fixed
- Fixed crash when exporting empty reports (NW-988). (C5, KAN-11). Action: None.
- Fixed control panel not saving preferences. (C6, KAN-12). Action: None.
- Fixed an issue where SAML 2.0 single sign-on sessions expired prematurely when users switched between sub-modules in separate browser tabs. (C16, KAN-93). Action: None.
- Resolved CSV export formatting errors that dropped leading zeros from employee badge IDs and cost-center codes. (C17, KAN-94). Action: None.
- Fixed custom email notification templates reverting to default branding after system maintenance updates. (C18, KAN-95). Action: None.
- Resolved a bug causing users on secondary corporate email domains to enter an infinite redirect loop after re-authenticating via SAML single sign-on. (C22, KAN-124). Action: None.

## Known Issues
- Notifications may arrive up to 5 minutes late on Android. (C7, KAN-13). Action: Check notification settings after update.
- Exporting role-based access matrices containing more than 500 custom permission nodes to CSV format truncates column headers past row 200, leaving downstream audit spreadsheets without. (C23, KAN-125). Action: Filter the permission matrix by department group before exporting.

# sample-2 SMEFeedback

## Breaking Changes
- Removed legacy v1 export API; use the v2 export endpoint instead. (C1, KAN-15). Action: Migrate to v2 export endpoint before upgrading.

## What's New
- Added scheduled exports (NW-1101). (C2, KAN-16). Action: None.
- Added mobile point-of-sale (mPOS) contactless tap-to-pay checkout so floor staff can process split-tender payments anywhere in the store. (C6, KAN-76). Action: Pair NFC card readers in POS Device Settings.

## Improvements
- Sign in now remembers device for 30 days. (C4, KAN-18). Action: None.

## Fixed
- Fixed incorrect time zone on weekly reports. (C3, KAN-17). Action: None.

# sample-3 SMEFeedback

None.

# sample-4 SMEFeedback

## Fixed
- The filter pagination on the Escalated Tickets dashboard when viewing more than 500 open records. (C10, KAN-46). Action: None.

# sample-5 SMEFeedback

## What's New
- Dynamic port congestion rerouting suggests alternate maritime ports and inland rail hubs when vessel dwell times exceed 72 hours. (C11, KAN-58). Action: None.
- Added multi-tier supplier risk heatmaps tracking geopolitical alerts, weather disruptions, and single-source component dependencies. (C12, KAN-59). Action: None.
- Automated customs HS code validation flags missing commercial invoice fields and tariff mismatches before cross-border dispatch. (C13, KAN-60). Action: Enable HS Code Pre-Check in Compliance Settings.
- Demand forecasting engine incorporates promotional lift overrides and regional holiday calendars for SKU replenishment runs. (C17, KAN-64). Action: None.
- Cycle count variance workflows allow warehouse supervisors to approve or recount bin discrepancies directly from handheld RF scanners. (C25, KAN-57). Action: None.
- Automated Carrier Rate Shopping. (C30, KAN-106). Action: None.
- Predictive Low-Stock Reorder Alerts. (C31, KAN-107). Action: None.
- Carriers and freight brokers can now self-book inbound receiving slots through an external portal synced with live warehouse bay capacity and unloading crew shifts. (C35, KAN-119). Action: Publish dock availability windows in Warehouse Settings > Dock Schedule.
- IoT pallet telemetry integrations now trigger instant quarantine holds and quality assurance notifications whenever refrigerated transit temperatures breach configured tolerances during. (C43, KAN-167). Action: Set temperature thresholds in Warehouse > Telemetry Rules.
- Automated Carrier Detention & Demurrage Fee Auditing. (C47, KAN-186). Action: None.

## Improvements
- Safety stock threshold alerts now factor in regional transit lead times and seasonal demand spikes. (C5, KAN-51). Action: Review and update lead-time buffers in Inventory Rules.
- Cold-chain telemetry logs display temperature excursion timestamps alongside carrier handover checkpoints. (C7, KAN-53). Action: None.
- The Lot Traceability search now resolves backward and forward batch genealogy across raw materials, sub-assemblies, and finished goods in under 3 seconds. (C14, KAN-61). Action: None.
- Dock door appointment scheduler automatically adjusts unloading slot durations based on pallet count and hazardous material flags. (C15, KAN-62). Action: None.
- Demurrage and detention cost estimator calculates daily container storage penalties 48 hours prior to free-time expiration. (C16, KAN-63). Action: Configure carrier free-time thresholds in Freight Rules.
- Webhook payloads for ERP inventory syncs now include warehouse zone codes and batch expiration dates. (C18, KAN-65). Action: Update ERP webhook mapping if consuming batch metadata.
- Resolved currency conversion rounding errors on multi-leg air freight invoices billed in EUR and settled in USD. (C20, KAN-67). Action: None.
- Fixed duplicate carrier webhook status updates that caused delivered pallets to revert to In Transit on the Control Tower map. (C21, KAN-68). Action: None.
- Warehouse Bin-Location Barcode Scanning. (C32, KAN-108). Action: None.
- Incoming Advance Shipping Notices (ASNs) tagged for cross-dock fulfillment now bypass standard putaway rules and route directly to outbound staging lanes, reducing dock-to-stock dwell time across regional hubs while. (C36, KAN-120). Action: None.

## Fixed
- Resolved EDI 856 parsing failures, due to which you can now have alphanumeric prefixes in supplier tracking numbers. (C9, KAN-55). Action: None.
- Fixed inventory allocation locks that remained active after a backordered transfer request was canceled. (C10, KAN-56). Action: None.
- Fixed an issue where cross-docking transfer orders failed to generate pick tickets when inbound containers arrived ahead of schedule. (C19, KAN-66). Action: None.
- Resolved timeout errors when exporting quarterly supplier on-time-in-full (OTIF) audit logs exceeding 50,000 rows. (C22, KAN-69). Action: None.
- Fixed unit-of-measure conversion mismatches when supplier Advance Shipping Notices listed cartons instead of individual eaches. (C23, KAN-70). Action: None.
- Split-Shipment Customs Invoice Totals. (C33, KAN-109). Action: None.

## Known Issues
- Dead-stock ageing reports excluding quarantined inventory held in bonded storage locations. (C24, KAN-71). Action: None.
- Backorder Allocation Queue. (C34, KAN-110). Action: None.
