## What’s New?

### Scoped API Token Expiration & Rotation Alerts - admin staff
System administrators can now set mandatory expiration lifespans on service account tokens and trigger automated email reminders to token owners 14 days prior to revocation. (**Audience:** System Admins, Security Operations | **Action:** Configure token policies in Security > API Keys.)

### Automated POS Cash Drawer Blind Close - retail
Store cashiers now submit end-of-shift till counts without viewing expected system totals beforehand, reducing reconciliation bias and automatically flagging variance discrepancies above regional thresholds. (**Audience:** Cashiers, Store Managers | **Action:** Enable blind close mode in Store Settings > Cash Management.)

### Automated Intercompany Elimination Entries - finance
The consolidation engine now detects matching intercompany receivables and payables across subsidiary ledgers and generates draft elimination journal entries at month-end close. (**Audience:** Controllers, Senior Accountants | **Action:** Map intercompany account pairs in Accounting > Consolidation Setup.)

### Automated Carrier Rate Shopping - supply chain
The shipping engine now compares real-time freight quotes across integrated LTL and parcel carriers before generating a bill of lading. Dispatchers can configure preferred transit-time rules or lowest-cost thresholds directly in Shipping Preferences. (**Audience:** Logistics Coordinators, Warehouse Leads | **Action:** Set carrier priority rules in Shipping Preferences.)

### Omnichannel Ticket Merge & Split - customer support
Support agents can now merge duplicate customer inquiries from email, live chat, and social channels into a single chronological thread, or split multi-issue tickets into separate child cases without losing attachment history. (**Audience:** Support Agents, Team Leads | **Action:** None.)

## Enhancements

### Granular Field-Level Audit Logging - admin staff
System audit trails now record before-and-after values whenever privileged administrators modify user email addresses, tax IDs, or bank routing fields across master records. (**Audience:** Compliance Officers, System Admins | **Action:** None.)

### Granular 1099 Vendor Payment Threshold Alerts - finance
Accounts payable clerks now receive inline warning badges on vendor bills whenever cumulative year-to-date payments approach statutory tax reporting thresholds. (**Audience:** Accounts Payable | **Action:** None.)

### Warehouse Bin-Location Barcode Scanning - supply chain
Mobile handheld scanners now validate bin-to-bin transfer scans offline and sync batch movements automatically once Wi-Fi connectivity returns, reducing manual putaway errors across high-volume distribution centers. (**Audience:** Warehouse Operators | **Action:** Update handheld app to v4.2.)

### Live SLA Countdown Indicators - customer support
Ticket queues now display color-coded SLA countdown badges that turn amber 30 minutes before breach and red upon expiration. (**Audience:** Support Agents, Supervisors | **Action:** None.)

## Bug Fixes

### Promotional BOGO Bundle Discount Rounding - retail
Fixed an issue where Buy-One-Get-One promotional discounts applied unevenly across split-tax apparel items during POS checkout. (**Audience:** Store Associates, Cashiers | **Action:** None.)
