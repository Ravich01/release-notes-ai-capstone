## What’s New?

### Automated Certificate & SSO Metadata Rotation Alerts - admin staff
System administrators now receive automated dashboard warnings and email digests 30 days prior to SAML signing certificate expiration, accompanied by a guided zero-downtime key rollover wizard. (**Audience:** Identity Admins, IT Security | **Action:** Verify notification recipients in Security > SSO Certificates.)

### Omnichannel Gift Registry & Wish-List In-Store Lookup - retail
Store associates can now look up customer event registries directly at the POS register and automatically mark purchased items as fulfilled across online and mobile channels. (**Audience:** Sales Associates, Store Managers | **Action:** None.)

### Automated Sales Tax Nexus Threshold Monitoring - finance
The tax compliance engine now tracks cumulative revenue and transaction counts across jurisdictions in real time, alerting tax managers as soon as regional nexus thresholds are approached. (**Audience:** Tax Managers, Controllers | **Action:** Review jurisdiction alerts in Finance > Tax Compliance.)

### Cold-Chain Temperature Excursion Webhook Alerts - supply chain
IoT pallet telemetry integrations now trigger instant quarantine holds and quality assurance notifications whenever refrigerated transit temperatures breach configured tolerances during. (**Audience:** Cold-Chain Logistics, Quality Assurance | **Action:** Set temperature thresholds in Warehouse > Telemetry Rules.)

### Voice-to-Ticket Automated Call Summary & Action Items - customer support
Completed phone support calls now automatically attach a structured call transcript summary and extracted follow-up tasks directly to the customer ticket timeline. (**Audience:** Support Agents, Team Leads | **Action:** Enable call transcription in Support > Voice Channels.)

## Enhancements

### Tenant Storage Quota & Attachment Usage Breakdown - admin staff
The administrative storage console now displays per-department file consumption metrics alongside one-click cleanup filters for orphaned temporary exports. (**Audience:** System Admins | **Action:** None.)

### Automated Return-to-Shelf Restock Routing - retail
When an associate processes an undamaged in-store return, the POS terminal prints a bin-location restock slip so floor staff can replenish high-demand shelves before. (**Audience:** Store Associates, Inventory Leads | **Action:** None.)

## Bug Fixes

### Prepaid Expense Amortization Schedule Rounding - finance
Resolved an issue where 12-month prepaid software subscription schedules left a $0.02 residual balance in the final recognition period. (**Audience:** General Ledger Accountants | **Action:** None.)

### Partial ASN Receipt Over-Allocation Warning - supply chain
Fixed a validation bug that allowed receiving clerks to confirm inbound pallet quantities exceeding the open purchase order line tolerance without supervisor override. (**Audience:** Receiving Clerks, Warehouse Supervisors | **Action:** None.)

## Known Issues

### Bulk Ticket Tag Removal Across Archived Cases - customer support
Running a bulk tag-removal macro on more than 500 closed tickets simultaneously leaves up to 10% of records unchanged until the search index refreshes. Workaround: Run bulk tag edits in batches of 200 tickets or fewer. (**Audience:** Support Supervisors | **Action:** None.)
