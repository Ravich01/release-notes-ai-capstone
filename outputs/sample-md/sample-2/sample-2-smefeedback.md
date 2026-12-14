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
