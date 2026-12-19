# sample-3 In Review

## Changes in Review (Jira status: Review)
- The consolidation engine now detects matching intercompany receivables and payables across subsidiary ledgers and generates draft elimination journal entries at month-end close. (C18, KAN-131). Action: Map intercompany account pairs in Accounting > Consolidation Setup.
- Capitalized equipment purchases now automatically generate monthly straight-line or declining-balance depreciation journal entries upon asset activation and post directly to designated expense accounts. (C20, KAN-147). Action: Assign default asset class lifespans in Finance > Fixed Assets.
- Resolved a calculation error where early-payment net-10 discounts were applied to freight and handling surcharges rather than strictly the eligible merchandise subtotal. (C21, KAN-148). Action: None.
- Employees uploading mobile photos of travel and meal receipts now have merchant names, tax amounts, and transaction dates automatically matched against imported corporate card feed lines. (C22, KAN-149). Action: Enable OCR matching in Expenses > Card Feeds.
- Treasury teams can now model weekly cash inflows and outflows by combining open accounts receivable aging buckets with scheduled vendor payment runs in an interactive scenario view. (C23, KAN-150). Action: None.
- The tax compliance engine now tracks cumulative revenue and transaction counts across jurisdictions in real time, alerting tax managers as soon as regional nexus thresholds are approached. (C24, KAN-163). Action: Review jurisdiction alerts in Finance > Tax Compliance.
- Resolved an issue where 12-month prepaid software subscription schedules left a $0.02 residual balance in the final recognition period. (C25, KAN-164). Action: None.
- Accounting teams can now tag recurring expense accruals to auto-reverse on the first business day of the subsequent fiscal period without manual journal duplication. (C26, KAN-172). Action: Enable auto-reversal flags in General Ledger > Journal Templates.
- The treasury module now automatically computes daily accrued interest across internal subsidiary loan agreements using configurable benchmark rates and day-count conventions. (C27, KAN-173). Action: None.
