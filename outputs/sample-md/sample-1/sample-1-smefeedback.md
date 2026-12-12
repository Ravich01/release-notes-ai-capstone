# sample-1 SMEFeedback

## What's New
- Added dark mode option in Settings (NW-1042). (C1, KAN-7). Action: None.
- Added dark mode option in admin system settings (NW-1042). (C2, KAN-8). Action: None.
- Added role-based access control (RBAC) policy templates allowing administrators to clone permission sets across regional departments in one click. (C9, KAN-86). Action: None.
- Automated employee onboarding and offboarding workflows provision SSO accounts, assign module licenses, and revoke API tokens based on HR directory status changes. (C10, KAN-87). Action: Connect HRIS directory sync in Identity Settings.
- Automated SCIM Group-to-Role Synchronization. (C32, KAN-188). Action: None.

## Improvements
- Faster login on slow networks. (C3, KAN-9). Action: None.
- Improved search relevance. (C8, KAN-14). Action: None.
- Centralized audit log viewer supports filtering user login events, permission escalations, and configuration edits by IP address and date range. (C12, KAN-89). Action: None.
- Bulk user import wizard validates email uniqueness, department codes, and manager hierarchies before creating staff profiles. (C13, KAN-90). Action: None.
- Automated license utilization alerts notify department heads when inactive user seats exceed 30 days so unused licenses can be reclaimed. (C14, KAN-91). Action: Set inactivity threshold in License Management.
- Facility maintenance ticketing routes IT hardware, HVAC, and office supply requests to designated vendor queues with SLA tracking. (C15, KAN-92). Action: None.
- Granular Session IP Binding for Privileged Roles. (C33, KAN-181). Action: None.

## Fixed
- Fixed crash when exporting empty reports (NW-988). (C5, KAN-11). Action: None.
- Fixed control panel not saving preferences. (C6, KAN-12). Action: None.
- Fixed an issue where SAML 2.0 single sign-on sessions expired prematurely when users switched between sub-modules in separate browser tabs. (C16, KAN-93). Action: None.
- Resolved CSV export formatting errors that dropped leading zeros from employee badge IDs and cost-center codes. (C17, KAN-94). Action: None.
- Fixed custom email notification templates reverting to default branding after system maintenance updates. (C18, KAN-95). Action: None.
- Resolved a bug causing users on secondary corporate email domains to enter an infinite redirect loop after re-authenticating via SAML single sign-on. (C22, KAN-124). Action: None.

## Known Issues
- Notifications may arrive up to 5 minutes late on Android. (C7, KAN-13). Action: Check notification settings after update.
- Exporting role-based access matrices containing more than 500 custom permission nodes to CSV format truncates column headers past row 200, leaving downstream audit spreadsheets without. (C23, KAN-125). Action: Filter the permission matrix by department group before exporting.
