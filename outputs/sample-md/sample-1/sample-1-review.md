# sample-1 In Review

## Changes in Review (Jira status: Review)
- System administrators can now set mandatory expiration lifespans on service account tokens and trigger automated email reminders to token owners 14 days prior to revocation. (C19, KAN-121). Action: Configure token policies in Security > API Keys.
- System audit trails now record before-and-after values whenever privileged administrators modify user email addresses, tax IDs, or bank routing fields across master records. (C20, KAN-122). Action: None.
- HR and IT administrators can now schedule future deactivation timestamps for departing employees and automatically transfer ownership of their saved reports and scheduled workflows to a designated manager. (C21, KAN-123). Action: None.
- Super administrators can now assign regional branch managers to manage user password resets, device enrollments, and group memberships strictly within their designated regional branch without exposing global tenant settings. (C24, KAN-139). Action: Define regional scopes in Admin > Organizational Units.
- Outbound system event webhooks now automatically retry failed deliveries using exponential backoff over 24 hours and preserve undelivered payloads in an inspectable dead-letter queue for one-click replay. (C25, KAN-140). Action: None.
- Administrators can now grant time-bound elevated permissions to support engineers or auditors for up to 4 hours, with automatic privilege revocation and full session transcript logging upon expiration. (C26, KAN-141). Action: Configure approval workflows in Security > Privileged Access.
- Fixed an issue where nested identity provider groups took up to 30 minutes to propagate newly added members into downstream application role assignments. (C27, KAN-142). Action: None.
- System administrators now receive automated dashboard warnings and email digests 30 days prior to SAML signing certificate expiration, accompanied by a guided zero-downtime key rollover wizard. (C28, KAN-159). Action: Verify notification recipients in Security > SSO Certificates.
- The administrative storage console now displays per-department file consumption metrics alongside one-click cleanup filters for orphaned temporary exports. (C29, KAN-160). Action: None.
- System administrators can now enforce a global 90-day rotation policy on machine-to-machine API credentials, automatically disabling unrotated tokens and notifying technical owners prior to deactivation. (C30, KAN-169). Action: Enable key rotation policies in Security > Service Accounts.
- Real-time security and configuration audit events can now be streamed directly to external SIEM endpoints with sub-minute latency and built-in JSON schema validation. (C31, KAN-170). Action: None.
