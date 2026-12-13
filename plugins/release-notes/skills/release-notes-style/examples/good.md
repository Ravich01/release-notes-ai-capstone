# Northwind ERP App 2.4 Release Notes 

## What's New
- Dark mode is available in Settings (All users). Action: None.

## Fixed
- Exporting an empty report no longer crashes (Analysts). Action: None.

## What’s New?

### Innovations in Automated Invoice & Expense Matching
The platform now supports three-way automated matching across purchase orders, goods receipts, and vendor invoices. An integrated **Auto-Reconcile Engine** automatically clears matching line items and flags discrepancies exceeding a 2% variance threshold. When uploading vendor bills, you can now batch-import multi-currency PDF invoices with automatic OCR field extraction, and customize variance limits per vendor category using the new **Tolerance Rules**. For more information, refer to *Automated Reconciliation Guide*.

**Audience:** Finance Managers, Accounts Payable | **Action:** Configure thresholds in *Settings > Tolerance Rules*.

### Innovations in Role-Based Access & Bulk Provisioning
Administrators can now manage large user groups and temporary access changes without manual one-by-one edits. This release introduces bulk CSV user onboarding, temporary role delegation, department permission templates, and automated license reclamation.

**Audience:** System Admins, HR Operations | **Action:** None.

### Fiscal Year Lock Protection
Closed accounting periods are now strictly locked against backdated entries unless unlocked by a Controller with two-factor authentication (2FA) verification.

**Audience:** Controllers, Senior Accountants | **Action:** Assign Controller unlock rights in *User Roles*.

## Enhancements

### Audit Trail Export
System activity logs can now be filtered by specific user ID, action type, or date range. Filtered logs export directly as standard CSV files for spreadsheet auditing or as tamper-evident signed PDFs for compliance reviews. (**Audience:** System Admins, Auditors | **Action:** None.)

### Custom Approval Chains
Multi-tier sign-offs now route dynamically based on department cost centers rather than flat dollar amounts. (**Audience:** Finance Managers | **Action:** Review existing approval workflows before month-end.)

### Session Timeout Controls
You can now configure custom inactivity timeouts between 15 and 120 minutes per user role by opening *Security Settings* and specifying the `InactivityTimeout` value. Additionally, when an Active Directory sync fails due to an expired token, the system displays an actionable alert banner to re-authenticate immediately. (**Audience:** System Admins | **Action:** Update policy in *Security Settings*.)

### Automated Bank Feed Synchronization
Bank feed synchronization now runs every 2 hours instead of once daily, and aged receivables reports include a dedicated breakdown column for unapplied customer credits. (**Audience:** Accounting Teams | **Action:** None.)

## Bug Fixes

**Recurring Journal Duplication:** Fixed the issue with saving recurring monthly journal entries when a fiscal period is reopened. (**Action:** None.)

**2FA Reset Permissions:** Fixed a permissions bug preventing junior admins from resetting two-factor authentication tokens for locked-out users. (**Action:** None.)

**Multi-Currency Tax Rounding:** Resolved a rounding discrepancy of $0.01 on split-tax line items in multi-currency reports. (**Action:** None.)

**Timezone Inheritance on User Creation:** Fixed an issue where newly created user profiles did not inherit default timezone settings. (**Action:** None.)

## Known Issues

### General Ledger Exports
General Ledger exports exceeding 50,000 rows may time out in the browser. To avoid browser timeouts, split the export by quarter or schedule it as a background email delivery.

### Bulk User CSV Uploads
Bulk user CSV uploads fail silently if the `Department_Code` column contains trailing spaces. Ensure you trim whitespace in your spreadsheet before uploading.

### Custom Password Reset Templates
Custom email templates revert to the system default if saved without a `{reset_link}` placeholder tag. Ensure the tag is present before saving.