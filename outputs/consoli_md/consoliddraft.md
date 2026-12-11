# Northwind Admin Staff Module 26.12 Release Notes (In Draft)

## What's New
- Added role-based access control (RBAC) policy templates allowing administrators to clone permission sets across regional departments in one click (System administrators). Action: None. <!--jira:KAN-86-->

## Fixed
- Fixed crash when exporting empty reports (Analysts). Action: None. <!--jira:KAN-11-->

## Changes in Draft (Jira status: To Do)
None.

# Northwind Retail Module 26.12 Release Notes (In Draft)

## What's New
- Omnichannel buy-online-pickup-in-store (BOPIS) orchestration reserves local store inventory in real time and sends automated SMS pickup QR codes to shoppers (Store associates). Action: None. <!--jira:KAN-77-->
- Dynamic markdown optimizer recommends automated clearance price tiers based on sell-through velocity, seasonal end dates, and regional stock levels (Merchandisers). Action: None. <!--jira:KAN-78-->
- Added smart fitting room tablets allowing shoppers to request alternate sizes or colors directly from store associates on the sales floor. (Store associates). Action: None. <!--jira:KAN-96-->

## Improvements
- Planogram compliance scanner compares shelf photos against store-specific merchandising layouts to highlight missing facings and misplaced price tags (Store managers). Action: None. <!--jira:KAN-80-->
- End-of-day register reconciliation report groups cash drawer variances, gift card activations, and voided transactions by cashier shift (Store managers). Action: None. <!--jira:KAN-82-->
- Updated store transfer balancing rules to automatically redistribute slow-moving regional inventory to high-demand flagship locations. (Merchandisers). Action: None. <!--jira:KAN-97-->

## Fixed
- Fixed an issue where promotional buy-one-get-one (BOGO) discounts failed to recalculate when a shopper removed an eligible item at checkout (Store associates). Action: None. <!--jira:KAN-83-->
- Fixed offline POS queue sync conflicts that duplicated loyalty point accruals after temporary store Wi-Fi outages (Retail administrators). Action: None. <!--jira:KAN-85-->
- Fixed tax-exempt checkout overrides failing to apply when processing split cash and credit card transactions. (Store managers). Action: None. <!--jira:KAN-98-->

## Changes in Draft (Jira status: To Do)
## What's New
- Omnichannel buy-online-pickup-in-store (BOPIS) orchestration reserves local store inventory in real time and sends automated SMS pickup QR codes to shoppers (C5, KAN-77, To Do). Action: None.
- Dynamic markdown optimizer recommends automated clearance price tiers based on sell-through velocity, seasonal end dates, and regional stock levels (C7, KAN-78, To Do). Action: None.

## Improvements
- Planogram compliance scanner compares shelf photos against store-specific merchandising layouts to highlight missing facings and misplaced price tags (C9, KAN-80, To Do). Action: None.
- End-of-day register reconciliation report groups cash drawer variances, gift card activations, and voided transactions by cashier shift (C11, KAN-82, To Do). Action: None.

## Fixed
- Fixed an issue where promotional buy-one-get-one (BOGO) discounts failed to recalculate when a shopper removed an eligible item at checkout (C12, KAN-83, To Do). Action: None.

# Northwind Finance Module 26.12 Release Notes (In Draft)

## What's New
- Automated three-way invoice matching reconciles purchase orders, goods receipt notes, and vendor invoices before releasing payment approvals (Accounts payable specialists). Action: None. <!--jira:KAN-19-->
- Added multi-currency bank feed synchronization with automated daily FX rate lock-ins for intercompany settlements (Treasury analysts). Action: Connect corporate bank feeds in Treasury Settings. <!--jira:KAN-20-->
- Corporate credit card expense auto-categorization maps merchant category codes directly to general ledger cost centers and flags policy violations (Finance controllers). Action: None. <!--jira:KAN-22-->
- Launched automated vendor W-9 and tax residency form collection with direct ERP compliance status syncing. (Accounts payable specialists). Action: None. <!--jira:KAN-104-->

## Improvements
- Tax calculation engine updated to support automated e-invoicing schema validation and withholding tax rules across 18 additional jurisdictions (Tax specialists). Action: Enable regional e-invoicing templates in Tax Configuration. <!--jira:KAN-25-->
- Fixed asset depreciation calculator supports mid-quarter convention adjustments and automated disposal gain/loss journal postings (Staff accountants). Action: None. <!--jira:KAN-28-->

## Fixed
- Fixed an issue where partial customer credit memos failed to reduce open invoice balances on aged receivables summary reports (Accounts receivable specialists). Action: None. <!--jira:KAN-29-->
- Resolved unrealized foreign exchange gain/loss miscalculations when revaluing multi-currency vendor accruals at period end (Staff accountants). Action: None. <!--jira:KAN-30-->
- Resolved intercompany elimination entries failing to auto-balance when subsidiary entities used differing fiscal year-end calendars (Finance controllers). Action: None. <!--jira:KAN-32-->
- Fixed multi-department budget variance reports (Financial planners). Action: None. <!--jira:KAN-105-->

## Changes in Draft (Jira status: To Do)
## What's New
- Automated three-way invoice matching reconciles purchase orders, goods receipt notes, and vendor invoices before releasing payment approvals (C1, KAN-19, To Do). Action: None.
- Added multi-currency bank feed synchronization with automated daily FX rate lock-ins for intercompany settlements (C2, KAN-20, To Do). Action: Connect corporate bank feeds in Treasury Settings.
- Corporate credit card expense auto-categorization maps merchant category codes directly to general ledger cost centers and flags policy violations (C4, KAN-22, To Do). Action: None.

## Improvements
- Tax calculation engine updated to support automated e-invoicing schema validation and withholding tax rules across 18 additional jurisdictions (C7, KAN-25, To Do). Action: Enable regional e-invoicing templates in Tax Configuration.
- Fixed asset depreciation calculator supports mid-quarter convention adjustments and automated disposal gain/loss journal postings (C10, KAN-28, To Do). Action: None.

## Fixed
- Fixed an issue where partial customer credit memos failed to reduce open invoice balances on aged receivables summary reports (C11, KAN-29, To Do). Action: None.
- Resolved unrealized foreign exchange gain/loss miscalculations when revaluing multi-currency vendor accruals at period end (C12, KAN-30, To Do). Action: None.
- Resolved intercompany elimination entries failing to auto-balance when subsidiary entities used differing fiscal year-end calendars (C14, KAN-32, To Do). Action: None.

# Northwind Customer Support Module 26.12 Release Notes (In Draft)

## Fixed
- Fixed custom ticket view filters resetting to default queues whenever an agent refreshed their browser session. (Support agents). Action: None. <!--jira:KAN-103-->

## Changes in Draft (Jira status: To Do)
## Fixed
- Fixed custom ticket view filters resetting to default queues whenever an agent refreshed their browser session. (C14, KAN-103, To Do). Action: None.

# Northwind Supply Chain Module 26.12 Release Notes (In Draft)

## What's New
- Introduced IoT container seal tamper alerts that immediately notify security and logistics teams when unauthorized door openings occur in transit. (Logistics coordinators). Action: None. <!--jira:KAN-99-->

## Improvements
- Cold-chain telemetry logs display temperature excursion timestamps alongside carrier handover checkpoints (Logistics coordinators). Action: None. <!--jira:KAN-53-->
- Enhanced vendor onboarding portals to automatically validate ISO certifications and insurance expiration dates prior to purchase order issuance. (Procurement specialists). Action: None. <!--jira:KAN-100-->

## Fixed
- Fixed an issue where cross-docking transfer orders failed to generate pick tickets when inbound containers arrived ahead of schedule (Warehouse operators). Action: None. <!--jira:KAN-66-->
- Fixed pallet label barcode printing misalignments on thermal printers when generating multi-SKU mixed-load manifests. (Warehouse operators). Action: None. <!--jira:KAN-101-->

## Changes in Draft (Jira status: To Do)
None.
