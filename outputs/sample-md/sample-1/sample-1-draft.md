# Northwind Admin Staff Module 26.12 Release Notes

## What's New
- Added dark mode option in Settings. (All users). Action: None. <!--jira:KAN-7-->
- Added dark mode option in admin system settings. (All users). Action: None. <!--jira:KAN-8-->
- Added role-based access control (RBAC) policy templates allowing administrators to clone permission sets across regional departments in one click. (System administrators). Action: None. <!--jira:KAN-86-->
- Automated employee onboarding and offboarding workflows provision SSO accounts, assign module licenses, and revoke API tokens based on HR directory status changes. (IT administrators). Action: Connect HRIS directory sync in Identity Settings. <!--jira:KAN-87-->
- Visitor management and desk-booking portal lets office coordinators issue temporary building badges and track daily workspace occupancy. (Office administrators). Action: None. <!--jira:KAN-88-->
- System administrators can now set mandatory expiration lifespans on service account tokens and trigger automated email reminders to token owners 14 days prior to revocation. (System Admins, Security Operations). Action: Configure token policies in Security > API Keys. <!--jira:KAN-121-->
- Super administrators can now assign regional branch managers to manage user password resets, device enrollments, and group memberships strictly within their designated regional branch without exposing global tenant settings. (Super Admins, Regional IT Leads). Action: Define regional scopes in Admin > Organizational Units. <!--jira:KAN-139-->
- Administrators can now grant time-bound elevated permissions to support engineers or auditors for up to 4 hours, with automatic privilege revocation and full session transcript logging upon expiration. (Security Admins, Compliance Officers). Action: Configure approval workflows in Security > Privileged Access. <!--jira:KAN-141-->
- System administrators now receive automated dashboard warnings and email digests 30 days prior to SAML signing certificate expiration, accompanied by a guided zero-downtime key rollover wizard. (Identity Admins, IT Security). Action: Verify notification recipients in Security > SSO Certificates. <!--jira:KAN-159-->
- System administrators can now enforce a global 90-day rotation policy on machine-to-machine API credentials, automatically disabling unrotated tokens and notifying technical owners prior to deactivation. (Security Admins, DevOps Leads). Action: Enable key rotation policies in Security > Service Accounts. <!--jira:KAN-169-->
- Automated SCIM Group-to-Role Synchronization. (None). Action: None. <!--jira:KAN-188-->

## Improvements
- Faster sign in on slow networks. (Mobile users). Action: None. <!--jira:KAN-9-->
- Improved search relevance. (All users). Action: None. <!--jira:KAN-14-->
- Centralized audit log viewer supports filtering user sign in events, permission escalations, and configuration edits by IP address and date range. (Security administrators). Action: None. <!--jira:KAN-89-->
- Bulk user import wizard validates email uniqueness, department codes, and manager hierarchies before creating staff profiles. (HR administrators). Action: None. <!--jira:KAN-90-->
- Automated license utilization alerts notify department heads when inactive user seats exceed 30 days so unused licenses can be reclaimed. (System administrators). Action: Set inactivity threshold in License Management. <!--jira:KAN-91-->
- Facility maintenance ticketing routes IT hardware, HVAC, and office supply requests to designated vendor queues with SLA tracking. (Facilities coordinators). Action: None. <!--jira:KAN-92-->
- System audit trails now record before-and-after values whenever privileged administrators modify user email addresses, tax IDs, or bank routing fields across master records. (Compliance Officers, System Admins). Action: None. <!--jira:KAN-122-->
- HR and IT administrators can now schedule future deactivation timestamps for departing employees and automatically transfer ownership of their saved reports and scheduled workflows to a designated manager. (HR Operations, System Admins). Action: None. <!--jira:KAN-123-->
- Outbound system event webhooks now automatically retry failed deliveries using exponential backoff over 24 hours and preserve undelivered payloads in an inspectable dead-letter queue for one-click replay. (System Admins, Integration Engineers). Action: None. <!--jira:KAN-140-->
- The administrative storage console now displays per-department file consumption metrics alongside one-click cleanup filters for orphaned temporary exports. (System Admins). Action: None. <!--jira:KAN-160-->
- Real-time security and configuration audit events can now be streamed directly to external SIEM endpoints with sub-minute latency and built-in JSON schema validation. (Compliance Officers, Security Operations). Action: None. <!--jira:KAN-170-->
- Granular Session IP Binding for Privileged Roles. (None). Action: None. <!--jira:KAN-181-->

## Fixed
- Fixed crash when exporting empty reports. (Analysts). Action: None. <!--jira:KAN-11-->
- Fixed dashboard not saving preferences. (All users). Action: None. <!--jira:KAN-12-->
- Fixed an issue where SAML 2.0 single sign-on sessions expired prematurely when users switched between sub-modules in separate browser tabs. (IT administrators). Action: None. <!--jira:KAN-93-->
- Resolved CSV export formatting errors that dropped leading zeros from employee badge IDs and cost-center codes. (HR administrators). Action: None. <!--jira:KAN-94-->
- Fixed custom email notification templates reverting to default branding after system maintenance updates. (System administrators). Action: None. <!--jira:KAN-95-->
- Resolved a bug causing users on secondary corporate email domains to enter an infinite redirect loop after re-authenticating via SAML single sign-on. (None). Action: None. <!--jira:KAN-124-->
- Fixed an issue where nested identity provider groups took up to 30 minutes to propagate newly added members into downstream application role assignments. (System Admins, IT Operations). Action: None. <!--jira:KAN-142-->

## Known Issues
- Notifications may arrive up to 5 minutes late on Android. (Android users). Action: Check notification settings after update. <!--jira:KAN-13-->
- Exporting role-based access matrices containing more than 500 custom permission nodes to CSV format truncates column headers past row 200, leaving downstream audit spreadsheets without headers. (None). Action: Filter the permission matrix by department group before exporting. <!--jira:KAN-125-->

## Changes in Draft (Jira status: To Do)
## What's New
- System administrators can now set mandatory expiration lifespans on service account tokens and trigger automated email reminders to token owners 14 days prior to revocation. (C19, KAN-121, To Do). Action: Configure token policies in Security > API Keys.
- Super administrators can now assign regional branch managers to manage user password resets, device enrollments, and group memberships strictly within their designated regional branch without exposing global tenant settings. (C24, KAN-139, To Do). Action: Define regional scopes in Admin > Organizational Units.
- Administrators can now grant time-bound elevated permissions to support engineers or auditors for up to 4 hours, with automatic privilege revocation and full session transcript logging upon expiration. (C26, KAN-141, To Do). Action: Configure approval workflows in Security > Privileged Access.
- System administrators now receive automated dashboard warnings and email digests 30 days prior to SAML signing certificate expiration, accompanied by a guided zero-downtime key rollover wizard. (C28, KAN-159, To Do). Action: Verify notification recipients in Security > SSO Certificates.
- System administrators can now enforce a global 90-day rotation policy on machine-to-machine API credentials, automatically disabling unrotated tokens and notifying technical owners prior to deactivation. (C30, KAN-169, To Do). Action: Enable key rotation policies in Security > Service Accounts.

## Improvements
- System audit trails now record before-and-after values whenever privileged administrators modify user email addresses, tax IDs, or bank routing fields across master records. (C20, KAN-122, To Do). Action: None.
- HR and IT administrators can now schedule future deactivation timestamps for departing employees and automatically transfer ownership of their saved reports and scheduled workflows to a designated manager. (C21, KAN-123, To Do). Action: None.
- Outbound system event webhooks now automatically retry failed deliveries using exponential backoff over 24 hours and preserve undelivered payloads in an inspectable dead-letter queue for one-click replay. (C25, KAN-140, To Do). Action: None.
- The administrative storage console now displays per-department file consumption metrics alongside one-click cleanup filters for orphaned temporary exports. (C29, KAN-160, To Do). Action: None.
- Real-time security and configuration audit events can now be streamed directly to external SIEM endpoints with sub-minute latency and built-in JSON schema validation. (C31, KAN-170, To Do). Action: None.

## Fixed
- Fixed an issue where nested identity provider groups took up to 30 minutes to propagate newly added members into downstream application role assignments. (C27, KAN-142, To Do). Action: None.
