# Northwind Supply Chain Module 26.12 Release Notes

## What's New
- Real-time carrier exception alerts notify logistics coordinators when a shipment is delayed at customs or misses a scheduled hub scan. (Logistics coordinators). Action: None. <!--jira:KAN-47-->
- Added vendor SLA scorecard view to track on-time delivery rates, ASN accuracy, and defect claims across suppliers. (Procurement specialists). Action: None. <!--jira:KAN-48-->
- Introducing the Purchase order discrepancy resolver to highlight quantity and unit-price mismatches between ASN manifests and warehouse receiving logs. (Warehouse operators). Action: None. <!--jira:KAN-50-->

## Improvements
- Automated RMA and reverse-logistics label generation allows warehouse teams to issue return shipping labels directly from a damaged-goods claim. (Warehouse operators). Action: Configure default carrier return accounts in Warehouse Settings. <!--jira:KAN-49-->
- Bulk CSV import for freight rate cards validates currency codes and weight brackets before committing updates. (Logistics coordinators). Action: None. <!--jira:KAN-52-->
- Resolved currency conversion rounding errors on multi-leg air freight invoices billed in EUR and settled in USD. (Procurement specialists). Action: None. <!--jira:KAN-67-->

## Fixed
- Fixed an issue where split shipments across multiple containers showed partial fulfilment as closed in the vendor portal. (Logistics coordinators). Action: None. <!--jira:KAN-54-->
