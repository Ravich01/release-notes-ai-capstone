# Northwind Supply Chain Module 26.12 Release Notes

## What's New
- The shipping engine now compares real-time freight quotes across integrated LTL and parcel carriers before generating a bill of lading. Dispatchers can configure preferred transit-time rules or lowest-cost thresholds directly in Shipping Preferences. (Logistics Coordinators, Warehouse Leads). Action: Set carrier priority rules in Shipping Preferences. <!--jira:KAN-135-->
- Warehouse pick lists for perishable and batch-tracked SKUs now automatically enforce First-Expired, First-Out (FEFO) bin sequencing and block scanner confirmation if an associate scans a newer lot ahead of expiring stock. (Warehouse Pickers, Quality Assurance Leads). Action: Enable FEFO rules on tracked item categories in Inventory > Lot Controls. <!--jira:KAN-155-->
- Receiving clerks are now automatically prompted to divert a configurable percentage of incoming vendor pallets to quarantine inspection lanes based on historical supplier defect scores. (Receiving Supervisors, Quality Engineers). Action: Set inspection percentages in Procurement > Vendor Quality. <!--jira:KAN-157-->
- Ocean freight tracking feeds now flag inbound container shipments facing multi-day port dwell delays and recommend alternate inland rail transshipment hubs to protect factory production schedules. (Global Logistics Managers, Import Planners). Action: Enable port risk alerts in Transportation > Ocean Visibility. <!--jira:KAN-175-->
- Automated Carrier Detention & Demurrage Fee Auditing (None). Action: None.

## Improvements
- Mobile handheld scanners now validate bin-to-bin transfer scans offline and sync batch movements automatically once Wi-Fi connectivity returns, reducing manual putaway errors across high-volume distribution centers. (Warehouse Operators). Action: Update handheld app to v4.2. <!--jira:KAN-136-->
- Outbound load planning now calculates three-dimensional pallet stacking volume across multi-stop delivery routes to maximize trailer cube utilization and reduce partial truckload shipments. (Transportation Planners, Dispatchers). Action: None. <!--jira:KAN-158-->

## Fixed
- Fixed an issue where canceled purchase orders were inadvertently included in vendor on-time delivery metrics, artificially skewing supplier scorecard lead-time averages. (Procurement Specialists, Buyers). Action: None. <!--jira:KAN-156-->
- Fixed a validation bug that allowed receiving clerks to confirm inbound pallet quantities exceeding the open purchase order line tolerance without supervisor override. (Receiving Clerks, Warehouse Supervisors). Action: None. <!--jira:KAN-168-->

## Known Issues
- Partial Pallet Label Reprint Sequence (None). Action: None.

## Changes in Draft (Jira status: To Do)
None.
