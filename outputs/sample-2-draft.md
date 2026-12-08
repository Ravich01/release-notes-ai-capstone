# Northwind Retail Module 26.12 Release Notes

## Breaking Changes
- Removed legacy v1 export API; use the v2 export endpoint instead (Integration developers). Action: Migrate to v2 export endpoint before upgrading. <!--jira:KAN-15-->

## What's New
- Added scheduled exports (Team admins). Action: None. <!--jira:KAN-16-->
- Omnichannel buy-online-pickup-in-store (BOPIS) orchestration reserves local store inventory in real time and sends automated SMS pickup QR codes to shoppers (Store associates). Action: None. <!--jira:KAN-77-->
- Added mobile point-of-sale (mPOS) contactless tap-to-pay checkout so floor staff can process split-tender payments anywhere in the store (Store associates). Action: Pair NFC card readers in POS Device Settings. <!--jira:KAN-76-->
- Dynamic markdown optimizer recommends automated clearance price tiers based on sell-through velocity, seasonal end dates, and regional stock levels (Merchandisers). Action: None. <!--jira:KAN-78-->

## Improvements
- Sign in now remembers device for 30 days (All users). Action: None. <!--jira:KAN-18-->
- Loyalty rewards engine now applies tiered birthday multipliers and instant point redemptions across both e-commerce carts and in-store registers (Marketing specialists). Action: None. <!--jira:KAN-79-->
- Planogram compliance scanner compares shelf photos against store-specific merchandising layouts to highlight missing facings and misplaced price tags (Store managers). Action: None. <!--jira:KAN-80-->
- End-of-day register reconciliation report groups cash drawer variances, gift card activations, and voided transactions by cashier shift (Store managers). Action: None. <!--jira:KAN-82-->

## Fixed
- Fixed incorrect time zone on weekly reports (Analysts). Action: None. <!--jira:KAN-17-->
- Endless-aisle kiosk mode allows out-of-stock sizes or colors to be ordered at the register with free ship-to-home fulfillment (Store associates). Action: Enable Ship-to-Home Routing in Store Fulfillment Settings. <!--jira:KAN-81-->
- Fixed an issue where promotional buy-one-get-one (BOGO) discounts failed to recalculate when a shopper removed an eligible item at checkout (Store associates). Action: None. <!--jira:KAN-83-->
- Resolved barcode scanner timeouts when reading damaged or low-contrast GS1-128 labels on apparel hangtags (Store associates). Action: None. <!--jira:KAN-84-->
- Fixed offline POS queue sync conflicts that duplicated loyalty point accruals after temporary store Wi-Fi outages (Retail administrators). Action: None. <!--jira:KAN-85-->

## Quality Score (with grammar)
**Score (draft, with grammar):** 98/100

**Required grammar changes:**
None.

## Changes in Draft (Jira status: To Do)
## What's New
- Omnichannel buy-online-pickup-in-store (BOPIS) orchestration reserves local store inventory in real time and sends automated SMS pickup QR codes to shoppers (C5, KAN-77, To Do). Action: None.
- Added mobile point-of-sale (mPOS) contactless tap-to-pay checkout so floor staff can process split-tender payments anywhere in the store (C6, KAN-76, To Do). Action: Pair NFC card readers in POS Device Settings.
- Dynamic markdown optimizer recommends automated clearance price tiers based on sell-through velocity, seasonal end dates, and regional stock levels (C7, KAN-78, To Do). Action: None.

## Improvements
- Loyalty rewards engine now applies tiered birthday multipliers and instant point redemptions across both e-commerce carts and in-store registers (C8, KAN-79, To Do). Action: None.
- Planogram compliance scanner compares shelf photos against store-specific merchandising layouts to highlight missing facings and misplaced price tags (C9, KAN-80, To Do). Action: None.
- End-of-day register reconciliation report groups cash drawer variances, gift card activations, and voided transactions by cashier shift (C11, KAN-82, To Do). Action: None.

## Fixed
- Fixed an issue where promotional buy-one-get-one (BOGO) discounts failed to recalculate when a shopper removed an eligible item at checkout (C12, KAN-83, To Do). Action: None.
- Resolved barcode scanner timeouts when reading damaged or low-contrast GS1-128 labels on apparel hangtags (C13, KAN-84, To Do). Action: None.
- Fixed offline POS queue sync conflicts that duplicated loyalty point accruals after temporary store Wi-Fi outages (C14, KAN-85, To Do). Action: None.
