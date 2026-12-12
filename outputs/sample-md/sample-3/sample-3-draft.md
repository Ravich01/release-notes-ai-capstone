# Northwind Finance Module 26.12 Release Notes

## What's New
- Automated three-way invoice matching reconciles purchase orders, goods receipt notes, and vendor invoices before releasing payment approvals. (Accounts payable specialists). Action: None. <!--jira:KAN-19-->
- Added multi-currency bank feed synchronization with automated daily FX rate lock-ins for intercompany settlements. (Treasury analysts). Action: Connect corporate bank feeds in Treasury Settings. <!--jira:KAN-20-->
- Corporate credit card expense auto-categorization maps merchant category codes directly to general ledger cost centers and flags policy violations. (Finance controllers). Action: None. <!--jira:KAN-22-->
- Launched automated vendor W-9 and tax residency form collection with direct ERP compliance status syncing. (Accounts payable specialists). Action: None. <!--jira:KAN-104-->
- The consolidation engine now detects matching intercompany receivables and payables across subsidiary ledgers and generates draft elimination journal entries at month-end close. (Controllers, Senior Accountants). Action: Map intercompany account pairs in Accounting > Consolidation Setup. <!--jira:KAN-131-->
- Capitalized equipment purchases now automatically generate monthly straight-line or declining-balance depreciation journal entries upon asset activation and post directly to designated expense accounts. (Fixed Asset Accountants, Controllers). Action: Assign default asset class lifespans in Finance > Fixed Assets. <!--jira:KAN-147-->
- Employees uploading mobile photos of travel and meal receipts now have merchant names, tax amounts, and transaction dates automatically matched against imported corporate card feed lines. (Expense Auditors, Accounts Payable). Action: Enable OCR matching in Expenses > Card Feeds. <!--jira:KAN-149-->
- The tax compliance engine now tracks cumulative revenue and transaction counts across jurisdictions in real time, alerting tax managers as soon as regional nexus thresholds are approached. (Tax Managers, Controllers). Action: Review jurisdiction alerts in Finance > Tax Compliance. <!--jira:KAN-163-->
- Accounting teams can now tag recurring expense accruals to auto-reverse on the first business day of the subsequent fiscal period without manual journal duplication. (Senior Accountants, Controllers). Action: Enable auto-reversal flags in General Ledger > Journal Templates. <!--jira:KAN-172-->
- Automated Vendor W-9 & Tax Certificate Expiration Tracking. (None). Action: None. <!--jira:KAN-182-->

## Improvements
- Tax calculation engine updated to support automated e-invoicing schema validation and withholding tax rules across 18 additional jurisdictions. (Tax specialists). Action: Enable regional e-invoicing templates in Tax Configuration. <!--jira:KAN-25-->
- Fixed asset depreciation calculator supports mid-quarter convention adjustments and automated disposal gain/loss journal postings. (Staff accountants). Action: None. <!--jira:KAN-28-->
- Accounts payable clerks now receive inline warning badges on vendor bills whenever cumulative year-to-date payments approach statutory tax reporting thresholds. (Accounts Payable). Action: None. <!--jira:KAN-132-->
- Treasury teams can now model weekly cash inflows and outflows by combining open accounts receivable aging buckets with scheduled vendor payment runs in an interactive scenario view. (Treasury Managers, CFOs). Action: None. <!--jira:KAN-150-->
- The treasury module now automatically computes daily accrued interest across internal subsidiary loan agreements using configurable benchmark rates and day-count conventions. (Treasury Analysts, Controllers). Action: None. <!--jira:KAN-173-->

## Fixed
- Fixed an issue where partial customer credit memos failed to reduce open invoice balances on aged receivables summary reports. (Accounts receivable specialists). Action: None. <!--jira:KAN-29-->
- Resolved unrealized foreign exchange gain/loss miscalculations when revaluing multi-currency vendor accruals at period end. (Staff accountants). Action: None. <!--jira:KAN-30-->
- Resolved intercompany elimination entries failing to auto-balance when subsidiary entities used differing fiscal year-end calendars. (Finance controllers). Action: None. <!--jira:KAN-32-->
- Fixed multi-department budget variance reports. (Financial planners). Action: None. <!--jira:KAN-105-->
- Resolved a calculation error where early-payment net-10 discounts were applied to freight and handling surcharges rather than strictly the eligible merchandise subtotal. (Accounts Payable). Action: None. <!--jira:KAN-148-->
- Resolved an issue where 12-month prepaid software subscription schedules left a $0.02 residual balance in the final recognition period. (General Ledger Accountants). Action: None. <!--jira:KAN-164-->
- Multi-Currency Credit Memo FX Rate Lock. (None). Action: None. <!--jira:KAN-183-->

## Known Issues
- Fixed audit trail export truncating user approval timestamps for journal entries exceeding 200 line items. (Finance administrators). Action: None. <!--jira:KAN-33-->

## Changes in Draft (Jira status: To Do)
## What's New
- The consolidation engine now detects matching intercompany receivables and payables across subsidiary ledgers and generates draft elimination journal entries at month-end close. (C18, KAN-131, To Do). Action: Map intercompany account pairs in Accounting > Consolidation Setup.
- Capitalized equipment purchases now automatically generate monthly straight-line or declining-balance depreciation journal entries upon asset activation and post directly to designated expense accounts. (C20, KAN-147, To Do). Action: Assign default asset class lifespans in Finance > Fixed Assets.
- Employees uploading mobile photos of travel and meal receipts now have merchant names, tax amounts, and transaction dates automatically matched against imported corporate card feed lines. (C22, KAN-149, To Do). Action: Enable OCR matching in Expenses > Card Feeds.
- The tax compliance engine now tracks cumulative revenue and transaction counts across jurisdictions in real time, alerting tax managers as soon as regional nexus thresholds are approached. (C24, KAN-163, To Do). Action: Review jurisdiction alerts in Finance > Tax Compliance.
- Accounting teams can now tag recurring expense accruals to auto-reverse on the first business day of the subsequent fiscal period without manual journal duplication. (C26, KAN-172, To Do). Action: Enable auto-reversal flags in General Ledger > Journal Templates.

## Improvements
- Accounts payable clerks now receive inline warning badges on vendor bills whenever cumulative year-to-date payments approach statutory tax reporting thresholds. (C19, KAN-132, To Do). Action: None.
- Treasury teams can now model weekly cash inflows and outflows by combining open accounts receivable aging buckets with scheduled vendor payment runs in an interactive scenario view. (C23, KAN-150, To Do). Action: None.
- The treasury module now automatically computes daily accrued interest across internal subsidiary loan agreements using configurable benchmark rates and day-count conventions. (C27, KAN-173, To Do). Action: None.

## Fixed
- Resolved a calculation error where early-payment net-10 discounts were applied to freight and handling surcharges rather than strictly the eligible merchandise subtotal. (C21, KAN-148, To Do). Action: None.
- Resolved an issue where 12-month prepaid software subscription schedules left a $0.02 residual balance in the final recognition period. (C25, KAN-164, To Do). Action: None.
