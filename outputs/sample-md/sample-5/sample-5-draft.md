# Northwind Supply Chain Module 26.12 Release Notes

## What's New
- Dynamic port congestion rerouting suggests alternate maritime ports and inland rail hubs when vessel dwell times exceed 72 hours (Logistics coordinators). Action: None.
- Added multi-tier supplier risk heatmaps tracking geopolitical alerts, weather disruptions, and single-source component dependencies (Procurement specialists). Action: None.
- Automated customs HS code validation flags missing commercial invoice fields and tariff mismatches before cross-border dispatch (Trade compliance specialists). Action: Enable HS Code Pre-Check in Compliance Settings.
- Demand forecasting engine incorporates promotional lift overrides and regional holiday calendars for SKU replenishment runs (Inventory planners). Action: None.
- Cycle count variance workflows allow warehouse supervisors to approve or recount bin discrepancies directly from handheld RF scanners (Warehouse operators). Action: None.
- Introduced IoT container seal tamper alerts that immediately notify security and logistics teams when unauthorized door openings occur in transit. (Logistics coordinators). Action: None. <!--jira:KAN-99-->
- Automated Carrier Rate Shopping (None). Action: None.
- Predictive Low-Stock Reorder Alerts (None). Action: None.
- Carriers and freight brokers can now self-book inbound receiving slots through an external portal synced with live warehouse bay capacity and unloading crew shifts. (Receiving Clerks, Logistics Coordinators). Action: None. <!--jira:KAN-119-->

## Improvements
- Cold-chain telemetry logs display temperature excursion timestamps alongside carrier handover checkpoints (Logistics coordinators). Action: None.
- Lot traceability search now resolves backward and forward batch genealogy across raw materials, sub-assemblies, and finished goods in under 3 seconds (Quality assurance teams). Action: None.
- Dock door appointment scheduler automatically adjusts unloading slot durations based on pallet count and hazardous material flags (Warehouse operators). Action: None.
- Demurrage and detention cost estimator calculates daily container storage penalties 48 hours prior to free-time expiration (Logistics coordinators). Action: Configure carrier free-time thresholds in Freight Rules.
- Webhook payloads for ERP inventory syncs now include warehouse zone codes and batch expiration dates (Supply chain administrators). Action: Update ERP webhook mapping if consuming batch metadata.
- Enhanced vendor onboarding portals to automatically validate ISO certifications and insurance expiration dates prior to purchase order issuance. (Procurement specialists). Action: None. <!--jira:KAN-100-->
- Warehouse Bin-Location Barcode Scanning (None). Action: None.
- Incoming Advance Shipping Notices (ASNs) tagged for cross-dock fulfillment now bypass standard putaway rules and route directly to outbound staging lanes, reducing dock-to-stock dwell time across regional hubs while. (Warehouse Supervisors, Dispatchers). Action: None. <!--jira:KAN-120-->

## Fixed
- Fixed inventory allocation locks that remained active after a backordered transfer request was canceled (Inventory planners). Action: None.
- Fixed an issue where cross-docking transfer orders failed to generate pick tickets when inbound containers arrived ahead of schedule (Warehouse operators). Action: None.
- Resolved timeout errors when exporting quarterly supplier on-time-in-full (OTIF) audit logs exceeding 50,000 rows (Supply chain administrators). Action: None.
- Fixed unit-of-measure conversion mismatches when supplier Advance Shipping Notices listed cartons instead of individual eaches (Warehouse operators). Action: None.
- Fixed pallet label barcode printing misalignments on thermal printers when generating multi-SKU mixed-load manifests. (Warehouse operators). Action: None. <!--jira:KAN-101-->
- Split-Shipment Customs Invoice Totals (None). Action: None.

## Known Issues
- Dead-stock ageing reports excluding quarantined inventory held in bonded storage locations. (Inventory planners). Action: None. <!--jira:KAN-71-->
- Backorder Allocation Queue (None). Action: None.

## Changes in Draft (Jira status: To Do)
## What's New
- Carriers and freight brokers can now self-book inbound receiving slots through an external portal synced with live warehouse bay capacity and unloading crew shifts. (C35, KAN-119, To Do). Action: None.
