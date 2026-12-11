# Northwind Supply Chain Module 26.12 Release Notes

## What's New
- Real-time carrier exception alerts notify logistics coordinators when a shipment is delayed at customs or misses a scheduled hub scan. (Logistics coordinators). Action: None. <!--jira:KAN-47-->
- Added vendor SLA scorecard view to track on-time delivery rates, ASN accuracy, and defect claims across suppliers. (Procurement specialists). Action: None. <!--jira:KAN-48-->
- Introducing the Purchase order discrepancy resolver to highlight quantity and unit-price mismatches between ASN manifests and warehouse receiving logs. (Warehouse operators). Action: None. <!--jira:KAN-50-->
- IoT pallet telemetry integrations now trigger instant quarantine holds and quality assurance notifications whenever refrigerated transit temperatures breach configured tolerances during. (Cold-Chain Logistics, Quality Assurance). Action: Set temperature thresholds in Warehouse > Telemetry Rules. <!--jira:KAN-167-->

## Improvements
- Automated RMA and reverse-logistics label generation allows warehouse teams to issue return shipping labels directly from a damaged-goods claim. (Warehouse operators). Action: Configure default carrier return accounts in Warehouse Settings. <!--jira:KAN-49-->
- Safety stock threshold alerts now factor in regional transit lead times and seasonal demand spikes. (Inventory planners). Action: Review and update lead-time buffers in Inventory Rules. <!--jira:KAN-51-->
- Bulk CSV import for freight rate cards validates currency codes and weight brackets before committing updates. (Logistics coordinators). Action: None. <!--jira:KAN-52-->
- Added automated carbon footprint calculation per shipment leg to track Scope 3 emissions across ocean, air, and road carriers. (Logistics coordinators). Action: None. <!--jira:KAN-75-->

## Fixed
- Fixed an issue where split shipments across multiple containers showed partial fulfilment as closed in the vendor portal. (Logistics coordinators). Action: None. <!--jira:KAN-54-->
- Resolved EDI 856 parsing failures, due to which you can now have alphanumeric prefixes in supplier tracking numbers. (Supply chain administrators). Action: None. <!--jira:KAN-55-->
