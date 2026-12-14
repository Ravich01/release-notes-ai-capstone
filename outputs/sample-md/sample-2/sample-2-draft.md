# Northwind Retail Module 26.12 Release Notes

## Breaking Changes
- Removed legacy v1 export API; use the v2 export endpoint instead. (Integration developers). Action: Migrate to v2 export endpoint before upgrading. <!--jira:KAN-15-->

## What's New
- Added scheduled exports. (Team admins). Action: None. <!--jira:KAN-16-->
- Omnichannel buy-online-pickup-in-store (BOPIS) orchestration reserves local store inventory in real time and sends automated SMS pickup QR codes to shoppers. (Store associates). Action: None. <!--jira:KAN-77-->
- Added mobile point-of-sale (mPOS) contactless tap-to-pay checkout so floor staff can process split-tender payments anywhere in the store. (Store associates). Action: Pair NFC card readers in POS Device Settings. <!--jira:KAN-76-->
- Dynamic markdown optimizer recommends automated clearance price tiers based on sell-through velocity, seasonal end dates, and regional stock levels. (Merchandisers). Action: None. <!--jira:KAN-78-->
- Added smart fitting room tablets allowing shoppers to request alternate sizes or colors directly from store associates on the sales floor. (Store associates). Action: None. <!--jira:KAN-96-->
- Store cashiers now submit end-of-shift till counts without viewing expected system totals beforehand, reducing reconciliation bias and automatically flagging variance discrepancies above regional thresholds. (Cashiers, Store Managers). Action: Enable blind close mode in Store Settings > Cash Management. <!--jira:KAN-126-->
- When a requested size or SKU is unavailable on the sales floor, store associates can place an instant ship-to-home order directly from aisle tablets using the customer's existing loyalty profile, which captures lost store demand while. (Sales Associates, Store Supervisors). Action: None. <!--jira:KAN-127-->
- Customers completing in-store checkouts can now scan a terminal QR code to receive an itemized digital receipt and automatically register serialized electronics for manufacturer warranty tracking without sharing personal email addresses at the counter. (Cashiers, Store Managers). Action: Enable QR receipt prompts in POS Terminal Settings > Customer Receipts. <!--jira:KAN-143-->
- Regional merchandisers can now trigger automated inter-branch transfer orders to move slow-moving apparel sizes from overstocked suburban branches to high-velocity flagship locations. (Regional Merchandisers, Store Managers). Action: Enable transfer thresholds in Store Inventory > Rebalancing. <!--jira:KAN-145-->
- Store associates can now look up customer event registries directly at the POS register and automatically mark purchased items as fulfilled across online and mobile channels. (Sales Associates, Store Managers). Action: None. <!--jira:KAN-161-->
- Customers scanning garment tags inside store fitting rooms can request alternate sizes or colors directly to associate wristwatches and aisle tablets without leaving the booth. (Sales Associates, Store Supervisors). Action: Pair fitting room beacons in Store Operations > Floor Devices. <!--jira:KAN-171-->
- Dynamic Curbside Arrival Geofencing. (None). Action: None. <!--jira:KAN-179-->

## Improvements
- Sign in now remembers device for 30 days. (All users). Action: None. <!--jira:KAN-18-->
- End-of-day register reconciliation report groups cash drawer variances, gift card activations, and voided transactions by cashier shift. (Store managers). Action: None. <!--jira:KAN-82-->
- Updated store transfer balancing rules to automatically redistribute slow-moving regional inventory to high-demand flagship locations. (Merchandisers). Action: None. <!--jira:KAN-97-->
- Price updates published in the central merchandising catalog now push to store electronic shelf labels within 5 minutes instead of waiting for overnight batch windows, ensuring promotional tags remain accurate during. (Merchandising Teams, Store Operations). Action: None. <!--jira:KAN-128-->
- Store fulfillment tablets now trigger an audible chime and pin customer order details to the top of the dispatch queue the moment a shopper enters the store parking geofence. (Fulfillment Associates, Store Supervisors). Action: None. <!--jira:KAN-144-->
- When an associate processes an undamaged in-store return, the POS terminal prints a bin-location restock slip so floor staff can replenish high-demand shelves before. (Store Associates, Inventory Leads). Action: None. <!--jira:KAN-162-->
- Real-Time Multi-Store Inventory Lookup at POS. (None). Action: None. <!--jira:KAN-180-->

## Fixed
- Fixed incorrect time zone on weekly reports. (Analysts). Action: None. <!--jira:KAN-17-->
- Fixed an issue where promotional buy-one-get-one (BOGO) discounts failed to recalculate when a shopper removed an eligible item at checkout. (Store associates). Action: None. <!--jira:KAN-83-->
- Fixed offline POS queue sync conflicts that duplicated loyalty point accruals after temporary store Wi-Fi outages. (Retail administrators). Action: None. <!--jira:KAN-85-->
- Fixed tax-exempt checkout overrides failing to apply when processing split cash and credit card transactions. (Store managers). Action: None. <!--jira:KAN-98-->
- Fixed an issue where Buy-One-Get-One promotional discounts applied unevenly across split-tax apparel items during POS checkout. (Store Associates, Cashiers). Action: None. <!--jira:KAN-129-->
- Fixed an issue where customers crossing an annual spend threshold via multi-package online orders did not receive their upgraded VIP loyalty tier badge until 48 hours after final delivery. (None). Action: None. <!--jira:KAN-176-->

## Known Issues
- When a store register processes loyalty redemptions in offline mode for more than 6 consecutive hours, duplicate point deductions occasionally. (None). Action: Run the Loyalty Sync Reconciliation utility from the back-office terminal once internet connectivity stabilizes. <!--jira:KAN-130-->
- When a customer pays with two separate physical gift cards in a single transaction, the thermal receipt footer displays the remaining balance for only the second card. Workaround: Verify the first card balance via the POS balance inquiry shortcut. (Cashiers, Store Supervisors). Action: None. <!--jira:KAN-146-->

## Changes in Draft (Jira status: To Do)
## What's New
- Store cashiers now submit end-of-shift till counts without viewing expected system totals beforehand, reducing reconciliation bias and automatically flagging variance discrepancies above regional thresholds. (C18, KAN-126, To Do). Action: Enable blind close mode in Store Settings > Cash Management.
- Customers completing in-store checkouts can now scan a terminal QR code to receive an itemized digital receipt and automatically register serialized electronics for manufacturer warranty tracking without sharing personal email addresses at the counter. (C23, KAN-143, To Do). Action: Enable QR receipt prompts in POS Terminal Settings > Customer Receipts.
- Regional merchandisers can now trigger automated inter-branch transfer orders to move slow-moving apparel sizes from overstocked suburban branches to high-velocity flagship locations. (C25, KAN-145, To Do). Action: Enable transfer thresholds in Store Inventory > Rebalancing.
- Store associates can now look up customer event registries directly at the POS register and automatically mark purchased items as fulfilled across online and mobile channels. (C27, KAN-161, To Do). Action: None.
- Customers scanning garment tags inside store fitting rooms can request alternate sizes or colors directly to associate wristwatches and aisle tablets without leaving the booth. (C29, KAN-171, To Do). Action: Pair fitting room beacons in Store Operations > Floor Devices.

## Improvements
- Store fulfillment tablets now trigger an audible chime and pin customer order details to the top of the dispatch queue the moment a shopper enters the store parking geofence. (C24, KAN-144, To Do). Action: None.

## Known Issues
- When a customer pays with two separate physical gift cards in a single transaction, the thermal receipt footer displays the remaining balance for only the second card. Workaround: Verify the first card balance via the POS balance inquiry shortcut. (C26, KAN-146, To Do). Action: None.
