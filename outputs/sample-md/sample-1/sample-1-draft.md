# Northwind Admin Staff Module 26.12 Release Notes

## What's New
- System administrators can now set mandatory expiration lifespans on service account tokens and trigger automated email reminders to token owners 14 days prior to revocation. (System Admins, Security Operations). Action: Configure token policies in Security > API Keys. <!--jira:KAN-121-->
- Super administrators can now assign regional branch managers to manage user password resets, device enrollments, and group memberships strictly within their designated regional branch without exposing global tenant settings. (Super Admins, Regional IT Leads). Action: Define regional scopes in Admin > Organizational Units. <!--jira:KAN-139-->
- Administrators can now grant time-bound elevated permissions to support engineers or auditors for up to 4 hours, with automatic privilege revocation and full session transcript logging upon expiration. (Security Admins, Compliance Officers). Action: Configure approval workflows in Security > Privileged Access. <!--jira:KAN-141-->
- System administrators now receive automated dashboard warnings and email digests 30 days prior to SAML signing certificate expiration, accompanied by a guided zero-downtime key rollover wizard. (Identity Admins, IT Security). Action: Verify notification recipients in Security > SSO Certificates. <!--jira:KAN-159-->
- System administrators can now enforce a global 90-day rotation policy on machine-to-machine API credentials, automatically disabling unrotated tokens and notifying technical owners prior to deactivation. (Security Admins, DevOps Leads). Action: Enable key rotation policies in Security > Service Accounts. <!--jira:KAN-169-->

## Improvements
- System audit trails now record before-and-after values whenever privileged administrators modify user email addresses, tax IDs, or bank routing fields across master records. (Compliance Officers, System Admins). Action: None. <!--jira:KAN-122-->
- HR and IT administrators can now schedule future deactivation timestamps for departing employees and automatically transfer ownership of their saved reports and scheduled workflows to a designated manager. (HR Operations, System Admins). Action: None. <!--jira:KAN-123-->
- Outbound system event webhooks now automatically retry failed deliveries using exponential backoff over 24 hours and preserve undelivered payloads in an inspectable dead-letter queue for one-click replay. (System Admins, Integration Engineers). Action: None. <!--jira:KAN-140-->
- The administrative storage console now displays per-department file consumption metrics alongside one-click cleanup filters for orphaned temporary exports. (System Admins). Action: None. <!--jira:KAN-160-->
- Real-time security and configuration audit events can now be streamed directly to external SIEM endpoints with sub-minute latency and built-in JSON schema validation. (Compliance Officers, Security Operations). Action: None. <!--jira:KAN-170-->

## Fixed
- Fixed an issue where nested identity provider groups took up to 30 minutes to propagate newly added members into downstream application role assignments. (System Admins, IT Operations). Action: None. <!--jira:KAN-142-->

## Changes in Draft (Jira status: To Do)
None.
