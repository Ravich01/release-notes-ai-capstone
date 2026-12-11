# Northwind Finance Module 26.12 Release Notes

## What's New
- Automated three-way invoice matching reconciles purchase orders, goods receipt notes, and vendor invoices before releasing payment approvals (Accounts payable specialists). Action: None.
- Added multi-currency bank feed synchronization with automated daily FX rate lock-ins for intercompany settlements (Treasury analysts). Action: Connect corporate bank feeds in Treasury Settings.
- Corporate credit card expense auto-categorization maps merchant category codes directly to general ledger cost centers and flags policy violations (Finance controllers). Action: None.
- Launched automated vendor W-9 and tax residency form collection with direct ERP compliance status syncing. (Accounts payable specialists). Action: None. <!--jira:KAN-104-->

## Improvements
- Tax calculation engine updated to support automated e-invoicing schema validation and withholding tax rules across 18 additional jurisdictions (Tax specialists). Action: Enable regional e-invoicing templates in Tax Configuration.
- Fixed asset depreciation calculator supports mid-quarter convention adjustments and automated disposal gain/loss journal postings (Staff accountants). Action: None.

## Fixed
- Fixed an issue where partial customer credit memos failed to reduce open invoice balances on aged receivables summary reports (Accounts receivable specialists). Action: None.
- Resolved unrealized foreign exchange gain/loss miscalculations when revaluing multi-currency vendor accruals at period end (Staff accountants). Action: None.
- Resolved intercompany elimination entries failing to auto-balance when subsidiary entities used differing fiscal year-end calendars (Finance controllers). Action: None.
- Fixed multi-department budget variance reports (Financial planners). Action: None.

## Known Issues
- Audit trail export may truncate user approval timestamps for journal entries exceeding 200 line items (Finance administrators). Action: None.

## Changes in Draft (Jira status: To Do)
None.
