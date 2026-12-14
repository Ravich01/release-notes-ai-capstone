# sample-1 SMEFeedback

## What's New
- Added dark mode option in Settings (NW-1042). (C1, KAN-7). Action: None.
- Added dark mode option in admin system settings (NW-1042). (C2, KAN-8). Action: None.
- Added role-based access control (RBAC) policy templates allowing administrators to clone permission sets across regional departments in one click. (C9, KAN-86). Action: None.
- Automated SCIM Group-to-Role Synchronization. (C32, KAN-188). Action: None.

## Improvements
- Faster login on slow networks. (C3, KAN-9). Action: None.
- Improved search relevance. (C8, KAN-14). Action: None.
- Granular Session IP Binding for Privileged Roles. (C33, KAN-181). Action: None.

## Fixed
- Fixed crash when exporting empty reports (NW-988). (C5, KAN-11). Action: None.
- Fixed control panel not saving preferences. (C6, KAN-12). Action: None.

## Known Issues
- Notifications may arrive up to 5 minutes late on Android. (C7, KAN-13). Action: Check notification settings after update.

# sample-2 SMEFeedback

## Breaking Changes
- Removed legacy v1 export API; use the v2 export endpoint instead. (C1, KAN-15). Action: Migrate to v2 export endpoint before upgrading.

## What's New
- Added scheduled exports (NW-1101). (C2, KAN-16). Action: None.
- Omnichannel buy-online-pickup-in-store (BOPIS) orchestration reserves local store inventory in real time and sends automated SMS pickup QR codes to shoppers. (C5, KAN-77). Action: None.
- Added mobile point-of-sale (mPOS) contactless tap-to-pay checkout so floor staff can process split-tender payments anywhere in the store. (C6, KAN-76). Action: Pair NFC card readers in POS Device Settings.
- Dynamic markdown optimizer recommends automated clearance price tiers based on sell-through velocity, seasonal end dates, and regional stock levels. (C7, KAN-78). Action: None.
- Dynamic Curbside Arrival Geofencing. (C31, KAN-179). Action: None.

## Improvements
- Sign in now remembers device for 30 days. (C4, KAN-18). Action: None.
- End-of-day register reconciliation report groups cash drawer variances, gift card activations, and voided transactions by cashier shift. (C11, KAN-82). Action: None.
- Updated store transfer balancing rules to automatically redistribute slow-moving regional inventory to high-demand flagship locations. (C16, KAN-97). Action: None.
- Real-Time Multi-Store Inventory Lookup at POS. (C32, KAN-180). Action: None.

## Fixed
- Fixed incorrect time zone on weekly reports. (C3, KAN-17). Action: None.

# sample-3 SMEFeedback

## What's New
- Corporate credit card expense auto-categorization maps merchant category codes directly to general ledger cost centers and flags policy violations. (C4, KAN-22). Action: None.
- Launched automated vendor W-9 and tax residency form collection with direct ERP compliance status syncing. (C16, KAN-104). Action: None.
- Automated Vendor W-9 & Tax Certificate Expiration Tracking. (C28, KAN-182). Action: None.

## Fixed
- Fixed an issue where partial customer credit memos failed to reduce open invoice balances on aged receivables summary reports. (C11, KAN-29). Action: None.
- Resolved intercompany elimination entries failing to auto-balance when subsidiary entities used differing fiscal year-end calendars. (C14, KAN-32). Action: None.
- Multi-Currency Credit Memo FX Rate Lock. (C29, KAN-183). Action: None.

# sample-4 SMEFeedback

## What's New
- Omnichannel Ticket Merge & Split. (C15, KAN-111). Action: None.
- Automated Sentiment-Driven Escalation Routing. (C33, KAN-184). Action: None.

## Improvements
- Added automatic language detection and inline machine translation for incoming customer chat and email messages across 25 supported languages. (C12, KAN-74). Action: None.

## Fixed
- Fixed an issue where multi-page PDF screenshots uploaded by customers failed to render inline inside the agent ticket timeline. (C21, KAN-117). Action: None.
- Custom SLA Holiday Calendar Override. (C34, KAN-185). Action: None.

# sample-5 SMEFeedback

## What's New
- IoT pallet telemetry integrations now trigger instant quarantine holds and quality assurance notifications whenever refrigerated transit temperatures breach configured tolerances during cold-chain transport. (C43, KAN-167). Action: Set temperature thresholds in Warehouse > Telemetry Rules.
- Automated carrier detention and demurrage fee auditing validates invoiced waiting charges against GPS gate-in and gate-out timestamps before approval. (C47, KAN-186). Action: None.

## Improvements
- Safety stock threshold alerts now factor in regional transit lead times and seasonal demand spikes. (C5, KAN-51). Action: Review and update lead-time buffers in Inventory Rules.
- Cold-chain telemetry logs display temperature excursion timestamps alongside carrier handover checkpoints. (C7, KAN-53). Action: None.
- Fixed duplicate carrier webhook status updates that caused delivered pallets to revert to In Transit on the Control Tower map. (C21, KAN-68). Action: None.
- Added automated carbon footprint calculation per shipment leg to track Scope 3 emissions across ocean, air, and road carriers. (C26, KAN-75). Action: None.

## Fixed
- Resolved EDI 856 parsing failures, due to which you can now have alphanumeric prefixes in supplier tracking numbers. (C9, KAN-55). Action: None.
- Fixed inventory allocation locks that remained active after a backordered transfer request was canceled. (C10, KAN-56). Action: None.
- Fixed unit-of-measure conversion mismatches when supplier Advance Shipping Notices listed cartons instead of individual eaches. (C23, KAN-70). Action: None.

## Known Issues
- Dead-stock ageing reports excluding quarantined inventory held in bonded storage locations. (C24, KAN-71). Action: None.
- Fixed partial pallet label reprint sequences that duplicated master serial shipping container codes (SSCC) when reprinting damaged thermal labels. (C48, KAN-187). Action: None.
