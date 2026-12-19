# Northwind Admin Staff Module 26.12 Release Notes

## What's New
- Added dark mode option in Settings. (All users). Action: None. <!--jira:KAN-7-->
- Added dark mode option in admin system settings. (All users). Action: None. <!--jira:KAN-8-->
- Added role-based access control (RBAC) policy templates allowing administrators to clone permission sets across regional departments in one click. (System administrators). Action: None. <!--jira:KAN-86-->
- Automated employee onboarding and offboarding workflows provision SSO accounts, assign module licenses, and revoke API tokens based on HR directory status changes. (IT administrators). Action: Connect HRIS directory sync in Identity Settings. <!--jira:KAN-87-->
- Visitor management and desk-booking portal lets office coordinators issue temporary building badges and track daily workspace occupancy. (Office administrators). Action: None. <!--jira:KAN-88-->
- Automated SCIM Group-to-Role Synchronization. (None). Action: None. <!--jira:KAN-188-->

## Improvements
- Faster sign in on slow networks. (Mobile users). Action: None. <!--jira:KAN-9-->
- Dashboard loads 40% faster for large teams. (Team admins). Action: None. <!--jira:KAN-10-->
- Improved search relevance. (All users). Action: None. <!--jira:KAN-14-->
- Centralized audit log viewer supports filtering user sign in events, permission escalations, and configuration edits by IP address and date range. (Security administrators). Action: None. <!--jira:KAN-89-->
- Bulk user import wizard validates email uniqueness, department codes, and manager hierarchies before creating staff profiles. (HR administrators). Action: None. <!--jira:KAN-90-->
- Automated license utilization alerts notify department heads when inactive user seats exceed 30 days so unused licenses can be reclaimed. (System administrators). Action: Set inactivity threshold in License Management. <!--jira:KAN-91-->
- Facility maintenance ticketing routes IT hardware, HVAC, and office supply requests to designated vendor queues with SLA tracking. (Facilities coordinators). Action: None. <!--jira:KAN-92-->
- Granular Session IP Binding for Privileged Roles. (None). Action: None. <!--jira:KAN-181-->

## Fixed
- Fixed crash when exporting empty reports. (Analysts). Action: None. <!--jira:KAN-11-->
- Fixed dashboard not saving preferences. (All users). Action: None. <!--jira:KAN-12-->
- Fixed an issue where SAML 2.0 single sign-on sessions expired prematurely when users switched between sub-modules in separate browser tabs. (IT administrators). Action: None. <!--jira:KAN-93-->
- Resolved CSV export formatting errors that dropped leading zeros from employee badge IDs and cost-center codes. (HR administrators). Action: None. <!--jira:KAN-94-->
- Fixed custom email notification templates reverting to default branding after system maintenance updates. (System administrators). Action: None. <!--jira:KAN-95-->
- Resolved a bug causing users on secondary corporate email domains to enter an infinite redirect loop after re-authenticating via SAML single sign-on. (None). Action: None. <!--jira:KAN-124-->

## Known Issues
- Notifications may arrive up to 5 minutes late on Android. (Android users). Action: Check notification settings after update. <!--jira:KAN-13-->
- Exporting role-based access matrices containing more than 500 custom permission nodes to CSV format truncates column headers past row 200, leaving downstream audit spreadsheets without headers. (None). Action: Filter the permission matrix by department group before exporting. <!--jira:KAN-125-->
