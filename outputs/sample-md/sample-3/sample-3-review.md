# sample-3 In Review

## Changes in Review (Jira status: Review)
- Automated three-way invoice matching reconciles purchase orders, goods receipt notes, and vendor invoices before releasing payment approvals. (C1, KAN-19). Action: None.
- Added multi-currency bank feed synchronization with automated daily FX rate lock-ins for intercompany settlements. (C2, KAN-20). Action: Connect corporate bank feeds in Treasury Settings.
- Corporate credit card expense auto-categorization maps merchant category codes directly to general ledger cost centers and flags policy violations. (C4, KAN-22). Action: None.
- Tax calculation engine updated to support automated e-invoicing schema validation and withholding tax rules across 18 additional jurisdictions. (C7, KAN-25). Action: Enable regional e-invoicing templates in Tax Configuration.
- Fixed asset depreciation calculator supports mid-quarter convention adjustments and automated disposal gain/loss journal postings. (C10, KAN-28). Action: None.
- Fixed an issue where partial customer credit memos failed to reduce open invoice balances on aged receivables summary reports. (C11, KAN-29). Action: None.
- Resolved unrealized foreign exchange gain/loss miscalculations when revaluing multi-currency vendor accruals at period end. (C12, KAN-30). Action: None.
- Resolved intercompany elimination entries failing to auto-balance when subsidiary entities used differing fiscal year-end calendars. (C14, KAN-32). Action: None.
- Fixed audit trail export truncating user approval timestamps for journal entries exceeding 200 line items. (C15, KAN-33). Action: None.
- Launched automated vendor W-9 and tax residency form collection with direct ERP compliance status syncing. (C16, KAN-104). Action: None.
- Fixed multi-department budget variance reports. (C17, KAN-105). Action: None.
- Automated Vendor W-9 & Tax Certificate Expiration Tracking. (C28, KAN-182). Action: None.
- Multi-Currency Credit Memo FX Rate Lock. (C29, KAN-183). Action: None.
