# Northwind Admin Staff Module 26.12 Release Notes

## What's New
- Added role-based access control (RBAC) policy templates allowing administrators to clone permission sets across regional departments in one click (System administrators). Action: None.
- Automated employee onboarding and offboarding workflows provision SSO accounts, assign module licenses, and revoke API tokens based on HR directory status changes (IT administrators). Action: Connect HRIS directory sync in Identity Settings.
- Visitor management and desk-booking portal lets office coordinators issue temporary building badges and track daily workspace occupancy (Office administrators). Action: None.

## Improvements
- Centralized audit log viewer supports filtering user sign in events, permission escalations, and configuration edits by IP address and date range (Security administrators). Action: None.
- Bulk user import wizard validates email uniqueness, department codes, and manager hierarchies before creating staff profiles (HR administrators). Action: None.
- Automated license utilization alerts notify department heads when inactive user seats exceed 30 days so unused licenses can be reclaimed (System administrators). Action: Set inactivity threshold in License Management.
- Facility maintenance ticketing routes IT hardware, HVAC, and office supply requests to designated vendor queues with SLA tracking (Facilities coordinators). Action: None.

## Fixed
- Fixed crash when exporting empty reports (Analysts). Action: None.
- Fixed an issue where SAML 2.0 single sign-on sessions expired prematurely when users switched between sub-modules in separate browser tabs (IT administrators). Action: None.
- Resolved CSV export formatting errors that dropped leading zeros from employee badge IDs and cost-center codes (HR administrators). Action: None.
- Fixed custom email notification templates reverting to default branding after system maintenance updates (System administrators). Action: None.

## Changes in Draft (Jira status: To Do)
None.
