# Northwind Finance Module 26.12 Release Notes

## What's New
- ASC 606 and IFRS 15 revenue recognition engine automates deferred revenue amortization schedules for multi-year subscription contracts (Revenue accountants). Action: None.
- Real-time cash flow forecasting dashboard models 13-week liquidity projections using open receivables, scheduled payables, and payroll commitments (Financial planners). Action: None.

## Improvements
- Accounts receivable dunning workflows allow customizable escalation cadences and automated payment link generation based on customer risk scores (Accounts receivable specialists). Action: None.
- General ledger journal entry bulk uploader validates balanced debit and credit totals and active account codes prior to posting (Staff accountants). Action: None.

## Fixed
- Month-end close checklist tracks sub-ledger lock dependencies across accounts receivable, accounts payable, and fixed assets with automated sign-off alerts (Finance controllers). Action: None. <!--jira:KAN-24-->
- Fixed duplicate ACH payment batch submissions when a treasury approver clicked Submit twice during slow gateway responses (Treasury analysts). Action: None. <!--jira:KAN-31-->

## Known Issues
- Audit trail export may truncate user approval timestamps for journal entries exceeding 200 line items (Finance administrators). Action: None. <!--jira:KAN-33-->
