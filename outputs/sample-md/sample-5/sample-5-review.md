# sample-5 In Review

## Changes in Review (Jira status: Review)
- The shipping engine now compares real-time freight quotes across integrated LTL and parcel carriers before generating a bill of lading. Dispatchers can configure preferred transit-time rules or lowest-cost thresholds directly in Shipping Preferences. (C37, KAN-135). Action: Set carrier priority rules in Shipping Preferences.
- Mobile handheld scanners now validate bin-to-bin transfer scans offline and sync batch movements automatically once Wi-Fi connectivity returns, reducing manual putaway errors across high-volume distribution centers. (C38, KAN-136). Action: Update handheld app to v4.2.
- Warehouse pick lists for perishable and batch-tracked SKUs now automatically enforce First-Expired, First-Out (FEFO) bin sequencing and block scanner confirmation if an associate scans a newer lot ahead of expiring stock. (C39, KAN-155). Action: Enable FEFO rules on tracked item categories in Inventory > Lot Controls.
- Fixed an issue where canceled purchase orders were inadvertently included in vendor on-time delivery metrics, artificially skewing supplier scorecard lead-time averages. (C40, KAN-156). Action: None.
- Receiving clerks are now automatically prompted to divert a configurable percentage of incoming vendor pallets to quarantine inspection lanes based on historical supplier defect scores. (C41, KAN-157). Action: Set inspection percentages in Procurement > Vendor Quality.
- Outbound load planning now calculates three-dimensional pallet stacking volume across multi-stop delivery routes to maximize trailer cube utilization and reduce partial truckload shipments. (C42, KAN-158). Action: None.
- Fixed a validation bug that allowed receiving clerks to confirm inbound pallet quantities exceeding the open purchase order line tolerance without supervisor override. (C44, KAN-168). Action: None.
- Ocean freight tracking feeds now flag inbound container shipments facing multi-day port dwell delays and recommend alternate inland rail transshipment hubs to protect factory production schedules. (C45, KAN-175). Action: Enable port risk alerts in Transportation > Ocean Visibility.
