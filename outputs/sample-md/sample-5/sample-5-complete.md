# Northwind Supply Chain Module 26.12 Release Notes

## What's New
- Real-time carrier exception alerts notify logistics coordinators when a shipment is delayed at customs or misses a scheduled hub scan. (Logistics coordinators). Action: None. <!--jira:KAN-47-->
- Added vendor SLA scorecard view to track on-time delivery rates, ASN accuracy, and defect claims across suppliers. (Procurement specialists). Action: None. <!--jira:KAN-48-->
- Introducing the Purchase order discrepancy resolver to highlight quantity and unit-price mismatches between ASN manifests and warehouse receiving logs. (Warehouse operators). Action: None. <!--jira:KAN-50-->
- Dynamic port congestion rerouting suggests alternate maritime ports and inland rail hubs when vessel dwell times exceed 72 hours. (Logistics coordinators). Action: None. <!--jira:KAN-58-->
- Added multi-tier supplier risk heatmaps tracking geopolitical alerts, weather disruptions, and single-source component dependencies. (Procurement specialists). Action: None. <!--jira:KAN-59-->
- Automated customs HS code validation flags missing commercial invoice fields and tariff mismatches before cross-border dispatch. (Trade compliance specialists). Action: Enable HS Code Pre-Check in Compliance Settings. <!--jira:KAN-60-->
- Demand forecasting engine incorporates promotional lift overrides and regional holiday calendars for SKU replenishment runs. (Inventory planners). Action: None. <!--jira:KAN-64-->
- Cycle count variance workflows allow warehouse supervisors to approve or recount bin discrepancies directly from handheld RF scanners. (Warehouse operators). Action: None. <!--jira:KAN-57-->
- Introduced IoT container seal tamper alerts that immediately notify security and logistics teams when unauthorized door openings occur in transit. (Logistics coordinators). Action: None. <!--jira:KAN-99-->
- Automated carrier rate shopping compares real-time LTL and FTL freight quotes across contracted carriers prior to shipment tender. (None). Action: None. <!--jira:KAN-106-->
- Predictive low-stock reorder alerts calculate replenishment triggers using rolling 30-day consumption velocity and supplier lead times. (None). Action: None. <!--jira:KAN-107-->
- Carriers and freight brokers can now self-book inbound receiving slots through an external portal synced with live warehouse bay capacity and unloading crew shifts. (Receiving Clerks, Logistics Coordinators). Action: Publish dock availability windows in Warehouse Settings > Dock Schedule. <!--jira:KAN-119-->
- IoT pallet telemetry integrations now trigger instant quarantine holds and quality assurance notifications whenever refrigerated transit temperatures breach configured tolerances during cold-chain transport. (Cold-Chain Logistics, Quality Assurance). Action: Set temperature thresholds in Warehouse > Telemetry Rules. <!--jira:KAN-167-->
- Automated carrier detention and demurrage fee auditing validates invoiced waiting charges against GPS gate-in and gate-out timestamps before approval. (None). Action: None. <!--jira:KAN-186-->

## Improvements
- Automated RMA and reverse-logistics label generation allows warehouse teams to issue return shipping labels directly from a damaged-goods claim. (Warehouse operators). Action: Configure default carrier return accounts in Warehouse Settings. <!--jira:KAN-49-->
- Safety stock threshold alerts now factor in regional transit lead times and seasonal demand spikes. (Inventory planners). Action: Review and update lead-time buffers in Inventory Rules. <!--jira:KAN-51-->
- Bulk CSV import for freight rate cards validates currency codes and weight brackets before committing updates. (Logistics coordinators). Action: None. <!--jira:KAN-52-->
- Cold-chain telemetry logs display temperature excursion timestamps alongside carrier handover checkpoints. (Logistics coordinators). Action: None. <!--jira:KAN-53-->
- The Lot Traceability search now resolves backward and forward batch genealogy across raw materials, sub-assemblies, and finished goods in under 3 seconds. (Quality assurance teams). Action: None. <!--jira:KAN-61-->
- Dock door appointment scheduler automatically adjusts unloading slot durations based on pallet count and hazardous material flags. (Warehouse operators). Action: None. <!--jira:KAN-62-->
- Demurrage and detention cost estimator calculates daily container storage penalties 48 hours prior to free-time expiration. (Logistics coordinators). Action: Configure carrier free-time thresholds in Freight Rules. <!--jira:KAN-63-->
- Webhook payloads for ERP inventory syncs now include warehouse zone codes and batch expiration dates. (Supply chain administrators). Action: Update ERP webhook mapping if consuming batch metadata. <!--jira:KAN-65-->
- Resolved currency conversion rounding errors on multi-leg air freight invoices billed in EUR and settled in USD. (Procurement specialists). Action: None. <!--jira:KAN-67-->
- Fixed duplicate carrier webhook status updates that caused delivered pallets to revert to In Transit on the Control Tower map. (Logistics coordinators). Action: None. <!--jira:KAN-68-->
- Added automated carbon footprint calculation per shipment leg to track Scope 3 emissions across ocean, air, and road carriers. (Logistics coordinators). Action: None. <!--jira:KAN-75-->
- Enhanced vendor onboarding portals to automatically validate ISO certifications and insurance expiration dates prior to purchase order issuance. (Procurement specialists). Action: None. <!--jira:KAN-100-->
- Warehouse Bin-Location Barcode Scanning. (None). Action: None. <!--jira:KAN-108-->
- Incoming Advance Shipping Notices (ASNs) tagged for cross-dock fulfillment now bypass standard putaway rules and route directly to outbound staging lanes, reducing dock-to-stock dwell time across regional hubs. (Warehouse Supervisors, Dispatchers). Action: None. <!--jira:KAN-120-->

## Fixed
- Fixed an issue where split shipments across multiple containers showed partial fulfilment as closed in the vendor portal. (Logistics coordinators). Action: None. <!--jira:KAN-54-->
- Resolved EDI 856 parsing failures, due to which you can now have alphanumeric prefixes in supplier tracking numbers. (Supply chain administrators). Action: None. <!--jira:KAN-55-->
- Fixed inventory allocation locks that remained active after a backordered transfer request was canceled. (Inventory planners). Action: None. <!--jira:KAN-56-->
- Fixed an issue where cross-docking transfer orders failed to generate pick tickets when inbound containers arrived ahead of schedule. (Warehouse operators). Action: None. <!--jira:KAN-66-->
- Resolved timeout errors when exporting quarterly supplier on-time-in-full (OTIF) audit logs exceeding 50,000 rows. (Supply chain administrators). Action: None. <!--jira:KAN-69-->
- Fixed unit-of-measure conversion mismatches when supplier Advance Shipping Notices listed cartons instead of individual eaches. (Warehouse operators). Action: None. <!--jira:KAN-70-->
- Fixed pallet label barcode printing misalignments on thermal printers when generating multi-SKU mixed-load manifests. (Warehouse operators). Action: None. <!--jira:KAN-101-->
- Split-Shipment Customs Invoice Totals. (None). Action: None. <!--jira:KAN-109-->

## Known Issues
- Dead-stock ageing reports excluding quarantined inventory held in bonded storage locations. (Inventory planners). Action: None. <!--jira:KAN-71-->
- Backorder Allocation Queue. (None). Action: None. <!--jira:KAN-110-->
- When shipping mixed orders containing both standard items and regulated lithium-battery SKUs, the thermal pack station prints only the primary carrier label and omits the mandatory safety data sheet. (None). Action: Reprint the hazardous material manifest manually from the Compliance Documents tab. <!--jira:KAN-178-->
- Fixed partial pallet label reprint sequences that duplicated master serial shipping container codes (SSCC) when reprinting damaged thermal labels. (None). Action: None. <!--jira:KAN-187-->
