# Northwind Supply Chain Module 26.12 Release Notes

## What's New
- Real-time carrier exception alerts notify logistics coordinators when a shipment is delayed at customs or misses a scheduled hub scan (Logistics coordinators). Action: None.
- Added vendor SLA scorecard view to track on-time delivery rates, ASN accuracy, and defect claims across suppliers (Procurement specialists). Action: None.
- Automated RMA and reverse-logistics label generation allows warehouse teams to issue return shipping labels directly from a damaged-goods claim (Warehouse operators). Action: Configure default carrier return accounts in Warehouse Settings.
- Cycle count variance workflows allow warehouse supervisors to approve or recount bin discrepancies directly from handheld RF scanners (Warehouse operators). Action: None.

## Improvements
- Bulk CSV import for freight rate cards validates currency codes and weight brackets before committing updates (Logistics coordinators). Action: None.
- Added automated carbon footprint calculation per shipment leg to track Scope 3 emissions across ocean, air, and road carriers (Logistics coordinators). Action: None.

## Fixed
- Fixed an issue where split shipments across multiple containers showed partial fulfillment as closed in the vendor portal (Logistics coordinators). Action: None. <!--jira:KAN-54-->
- Resolved EDI 856 parsing failures when supplier tracking numbers contained alphanumeric prefixes (Supply chain administrators). Action: None. <!--jira:KAN-55-->
- Fixed inventory allocation locks that remained active after a backordered transfer request was canceled (Inventory planners). Action: None. <!--jira:KAN-56-->
- Resolved currency conversion rounding errors on multi-leg air freight invoices billed in EUR and settled in USD (Procurement specialists). Action: None. <!--jira:KAN-67-->
- Fixed duplicate carrier webhook status updates that caused delivered pallets to revert to In Transit on the Control Tower map (Logistics coordinators). Action: None. <!--jira:KAN-68-->
- Resolved timeout errors when exporting quarterly supplier on-time-in-full (OTIF) audit logs exceeding 50,000 rows (Supply chain administrators). Action: None. <!--jira:KAN-69-->
- Fixed unit-of-measure conversion mismatches when supplier Advance Shipping Notices listed cartons instead of individual eaches (Warehouse operators). Action: None. <!--jira:KAN-70-->
- Fixed dead-stock aging reports excluding quarantined inventory held in bonded storage locations (Inventory planners). Action: None. <!--jira:KAN-71-->
