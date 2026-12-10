# Northwind Retail Module 26.12 Release Notes

## Breaking Changes
- Removed legacy v1 export API; use the v2 export endpoint instead (Integration developers). Action: Migrate to v2 export endpoint before upgrading.

## What's New
- Added scheduled exports (Team admins). Action: None.

## Improvements
- Sign in now remembers device for 30 days (All users). Action: None.

## Fixed
- Fixed incorrect time zone on weekly reports (Analysts). Action: None. <!--jira:KAN-17-->
- Endless-aisle kiosk mode allows out-of-stock sizes or colors to be ordered at the register with free ship-to-home fulfillment (Store associates). Action: Enable Ship-to-Home Routing in Store Fulfillment Settings. <!--jira:KAN-81-->
