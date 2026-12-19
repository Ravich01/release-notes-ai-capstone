# Northwind Finance Module 26.12 Release Notes

## What's New
- Automated three-way invoice matching reconciles purchase orders, goods receipt notes, and vendor invoices before releasing payment approvals. (Accounts payable specialists). Action: None. <!--jira:KAN-19-->
- Added multi-currency bank feed synchronization with automated daily FX rate lock-ins for intercompany settlements. (Treasury analysts). Action: Connect corporate bank feeds in Treasury Settings. <!--jira:KAN-20-->
- ASC 606 and IFRS 15 revenue recognition engine automates deferred revenue amortization schedules for multi-year subscription contracts. (Revenue accountants). Action: None. <!--jira:KAN-21-->
- Corporate credit card expense auto-categorization maps merchant category codes directly to general ledger cost centers and flags policy violations. (Finance controllers). Action: None. <!--jira:KAN-22-->
- Real-time cash flow forecasting dashboard models 13-week liquidity projections using open receivables, scheduled payables, and payroll commitments. (Financial planners). Action: None. <!--jira:KAN-23-->
- Launched automated vendor W-9 and tax residency form collection with direct ERP compliance status syncing. (Accounts payable specialists). Action: None. <!--jira:KAN-104-->
- Automated Vendor W-9 & Tax Certificate Expiration Tracking. (None). Action: None. <!--jira:KAN-182-->

## Improvements
- Tax calculation engine updated to support automated e-invoicing schema validation and withholding tax rules across 18 additional jurisdictions. (Tax specialists). Action: Enable regional e-invoicing templates in Tax Configuration. <!--jira:KAN-25-->
- Accounts receivable dunning workflows allow customizable escalation cadences and automated payment link generation based on customer risk scores. (Accounts receivable specialists). Action: None. <!--jira:KAN-26-->
- General ledger journal entry bulk uploader validates balanced debit and credit totals and active account codes prior to posting. (Staff accountants). Action: None. <!--jira:KAN-27-->
- Fixed asset depreciation calculator supports mid-quarter convention adjustments and automated disposal gain/loss journal postings. (Staff accountants). Action: None. <!--jira:KAN-28-->

## Fixed
- Month-end close checklist tracks sub-ledger lock dependencies across accounts receivable, accounts payable, and fixed assets with automated sign-off alerts. (Finance controllers). Action: None. <!--jira:KAN-24-->
- Fixed an issue where partial customer credit memos failed to reduce open invoice balances on aged receivables summary reports. (Accounts receivable specialists). Action: None. <!--jira:KAN-29-->
- Resolved unrealized foreign exchange gain/loss miscalculations when revaluing multi-currency vendor accruals at period end. (Staff accountants). Action: None. <!--jira:KAN-30-->
- Fixed duplicate ACH payment batch submissions when a treasury approver clicked Submit twice during slow gateway responses. (Treasury analysts). Action: None. <!--jira:KAN-31-->
- Resolved intercompany elimination entries failing to auto-balance when subsidiary entities used differing fiscal year-end calendars. (Finance controllers). Action: None. <!--jira:KAN-32-->
- Fixed multi-department budget variance reports. (Financial planners). Action: None. <!--jira:KAN-105-->
- Multi-Currency Credit Memo FX Rate Lock. (None). Action: None. <!--jira:KAN-183-->

## Known Issues
- Fixed audit trail export truncating user approval timestamps for journal entries exceeding 200 line items. (Finance administrators). Action: None. <!--jira:KAN-33-->
