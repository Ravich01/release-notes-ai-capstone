# Northwind Retail Module 26.12 Release Notes

## What's New
- Store cashiers now submit end-of-shift till counts without viewing expected system totals beforehand, reducing reconciliation bias and automatically flagging variance discrepancies above regional thresholds. (Cashiers, Store Managers). Action: Enable blind close mode in Store Settings > Cash Management. <!--jira:KAN-126-->
- Customers completing in-store checkouts can now scan a terminal QR code to receive an itemized digital receipt and automatically register serialized electronics for manufacturer warranty tracking without sharing personal email addresses at the counter. (Cashiers, Store Managers). Action: Enable QR receipt prompts in POS Terminal Settings > Customer Receipts. <!--jira:KAN-143-->
- Regional merchandisers can now trigger automated inter-branch transfer orders to move slow-moving apparel sizes from overstocked suburban branches to high-velocity flagship locations. (Regional Merchandisers, Store Managers). Action: Enable transfer thresholds in Store Inventory > Rebalancing. <!--jira:KAN-145-->
- Store associates can now look up customer event registries directly at the POS register and automatically mark purchased items as fulfilled across online and mobile channels. (Sales Associates, Store Managers). Action: None. <!--jira:KAN-161-->
- Customers scanning garment tags inside store fitting rooms can request alternate sizes or colors directly to associate wristwatches and aisle tablets without leaving the booth. (Sales Associates, Store Supervisors). Action: Pair fitting room beacons in Store Operations > Floor Devices. <!--jira:KAN-171-->

## Improvements
- Store fulfillment tablets now trigger an audible chime and pin customer order details to the top of the dispatch queue the moment a shopper enters the store parking geofence. (Fulfillment Associates, Store Supervisors). Action: None. <!--jira:KAN-144-->

## Known Issues
- When a customer pays with two separate physical gift cards in a single transaction, the thermal receipt footer displays the remaining balance for only the second card. Workaround: Verify the first card balance via the POS balance inquiry shortcut. (Cashiers, Store Supervisors). Action: None. <!--jira:KAN-146-->

## Changes in Draft (Jira status: To Do)
None.
