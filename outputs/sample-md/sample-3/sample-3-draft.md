# Northwind Finance Module 26.12 Release Notes

## What's New
- The consolidation engine now detects matching intercompany receivables and payables across subsidiary ledgers and generates draft elimination journal entries at month-end close. (Controllers, Senior Accountants). Action: Map intercompany account pairs in Accounting > Consolidation Setup. <!--jira:KAN-131-->
- Capitalized equipment purchases now automatically generate monthly straight-line or declining-balance depreciation journal entries upon asset activation and post directly to designated expense accounts. (Fixed Asset Accountants, Controllers). Action: Assign default asset class lifespans in Finance > Fixed Assets. <!--jira:KAN-147-->
- Employees uploading mobile photos of travel and meal receipts now have merchant names, tax amounts, and transaction dates automatically matched against imported corporate card feed lines. (Expense Auditors, Accounts Payable). Action: Enable OCR matching in Expenses > Card Feeds. <!--jira:KAN-149-->
- The tax compliance engine now tracks cumulative revenue and transaction counts across jurisdictions in real time, alerting tax managers as soon as regional nexus thresholds are approached. (Tax Managers, Controllers). Action: Review jurisdiction alerts in Finance > Tax Compliance. <!--jira:KAN-163-->
- Accounting teams can now tag recurring expense accruals to auto-reverse on the first business day of the subsequent fiscal period without manual journal duplication. (Senior Accountants, Controllers). Action: Enable auto-reversal flags in General Ledger > Journal Templates. <!--jira:KAN-172-->

## Improvements
- Accounts payable clerks now receive inline warning badges on vendor bills whenever cumulative year-to-date payments approach statutory tax reporting thresholds. (Accounts Payable). Action: None. <!--jira:KAN-132-->
- Treasury teams can now model weekly cash inflows and outflows by combining open accounts receivable aging buckets with scheduled vendor payment runs in an interactive scenario view. (Treasury Managers, CFOs). Action: None. <!--jira:KAN-150-->
- The treasury module now automatically computes daily accrued interest across internal subsidiary loan agreements using configurable benchmark rates and day-count conventions. (Treasury Analysts, Controllers). Action: None. <!--jira:KAN-173-->

## Fixed
- Resolved a calculation error where early-payment net-10 discounts were applied to freight and handling surcharges rather than strictly the eligible merchandise subtotal. (Accounts Payable). Action: None. <!--jira:KAN-148-->
- Resolved an issue where 12-month prepaid software subscription schedules left a $0.02 residual balance in the final recognition period. (General Ledger Accountants). Action: None. <!--jira:KAN-164-->

## Changes in Draft (Jira status: To Do)
## Improvements
- Accounts payable clerks now receive inline warning badges on vendor bills whenever cumulative year-to-date payments approach statutory tax reporting thresholds. (C19, KAN-132, To Do). Action: None.
