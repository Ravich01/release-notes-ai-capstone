# sample-5 In Review

## Changes in Review (Jira status: Review)
- Cold-chain telemetry logs display temperature excursion timestamps alongside carrier handover checkpoints. (C7, KAN-53). Action: None.
- Fixed inventory allocation locks that remained active after a backordered transfer request was canceled. (C10, KAN-56). Action: None.
- Dynamic port congestion rerouting suggests alternate maritime ports and inland rail hubs when vessel dwell times exceed 72 hours. (C11, KAN-58). Action: None.
- Added multi-tier supplier risk heatmaps tracking geopolitical alerts, weather disruptions, and single-source component dependencies. (C12, KAN-59). Action: None.
- Automated customs HS code validation flags missing commercial invoice fields and tariff mismatches before cross-border dispatch. (C13, KAN-60). Action: Enable HS Code Pre-Check in Compliance Settings.
- Lot traceability search now resolves backward and forward batch genealogy across raw materials, sub-assemblies, and finished goods in under 3 seconds. (C14, KAN-61). Action: None.
- Dock door appointment scheduler automatically adjusts unloading slot durations based on pallet count and hazardous material flags. (C15, KAN-62). Action: None.
- Demurrage and detention cost estimator calculates daily container storage penalties 48 hours prior to free-time expiration. (C16, KAN-63). Action: Configure carrier free-time thresholds in Freight Rules.
- Demand forecasting engine incorporates promotional lift overrides and regional holiday calendars for SKU replenishment runs. (C17, KAN-64). Action: None.
- Webhook payloads for ERP inventory syncs now include warehouse zone codes and batch expiration dates. (C18, KAN-65). Action: Update ERP webhook mapping if consuming batch metadata.
- Fixed an issue where cross-docking transfer orders failed to generate pick tickets when inbound containers arrived ahead of schedule. (C19, KAN-66). Action: None.
- Resolved timeout errors when exporting quarterly supplier on-time-in-full (OTIF) audit logs exceeding 50,000 rows. (C22, KAN-69). Action: None.
- Fixed unit-of-measure conversion mismatches when supplier Advance Shipping Notices listed cartons instead of individual eaches. (C23, KAN-70). Action: None.
- Dead-stock ageing reports excluding quarantined inventory held in bonded storage locations. (C24, KAN-71). Action: None.
- Cycle count variance workflows allow warehouse supervisors to approve or recount bin discrepancies directly from handheld RF scanners. (C25, KAN-57). Action: None.
- Introduced IoT container seal tamper alerts that immediately notify security and logistics teams when unauthorized door openings occur in transit. (C27, KAN-99). Action: None.
- Enhanced vendor onboarding portals to automatically validate ISO certifications and insurance expiration dates prior to purchase order issuance. (C28, KAN-100). Action: None.
- Fixed pallet label barcode printing misalignments on thermal printers when generating multi-SKU mixed-load manifests. (C29, KAN-101). Action: None.
- Automated Carrier Rate Shopping. (C30, KAN-106). Action: None.
- Predictive Low-Stock Reorder Alerts. (C31, KAN-107). Action: None.
- Warehouse Bin-Location Barcode Scanning. (C32, KAN-108). Action: None.
- Split-Shipment Customs Invoice Totals. (C33, KAN-109). Action: None.
- Backorder Allocation Queue. (C34, KAN-110). Action: None.
- Incoming Advance Shipping Notices (ASNs) tagged for cross-dock fulfillment now bypass standard putaway rules and route directly to outbound staging lanes, reducing dock-to-stock dwell time across regional hubs while. (C36, KAN-120). Action: None.
