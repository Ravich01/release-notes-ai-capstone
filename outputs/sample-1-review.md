# Review: sample-1

**Quality Score (draft):** 50/100
**Quality Score (after fix):** 88/100

## Checklist (after fix)
- [x] version_present
- [ ] date_present
- [x] breaking_change_flagged
- [x] no_banned_terms
- [x] no_ticket_ids
- [x] no_internal_urls
- [x] no_placeholders
- [x] has_sections

## Draft checklist (before fix)
- [x] version_present
- [ ] date_present
- [x] breaking_change_flagged
- [ ] no_banned_terms
- [ ] no_ticket_ids
- [ ] no_internal_urls
- [x] no_placeholders
- [x] has_sections

**Status:** Not approved: checklist below 100/100.

## Changes in Review (Jira status: Review)
- Fixed crash when exporting empty reports (NW-988) (C5, KAN-11). Action: None.
- Added role-based access control (RBAC) policy templates allowing administrators to clone permission sets across regional departments in one click (C9, KAN-86). Action: None.
- Automated employee onboarding and offboarding workflows provision SSO accounts, assign module licenses, and revoke API tokens based on HR directory status changes (C10, KAN-87). Action: Connect HRIS directory sync in Identity Settings.
- Visitor management and desk-booking portal lets office coordinators issue temporary building badges and track daily workspace occupancy (C11, KAN-88). Action: None.
- Centralized audit log viewer supports filtering user login events, permission escalations, and configuration edits by IP address and date range (C12, KAN-89). Action: None.
- Bulk user import wizard validates email uniqueness, department codes, and manager hierarchies before creating staff profiles (C13, KAN-90). Action: None.
- Automated license utilization alerts notify department heads when inactive user seats exceed 30 days so unused licenses can be reclaimed (C14, KAN-91). Action: Set inactivity threshold in License Management.
- Facility maintenance ticketing routes IT hardware, HVAC, and office supply requests to designated vendor queues with SLA tracking (C15, KAN-92). Action: None.
- Fixed an issue where SAML 2.0 single sign-on sessions expired prematurely when users switched between sub-modules in separate browser tabs (C16, KAN-93). Action: None.
- Resolved CSV export formatting errors that dropped leading zeros from employee badge IDs and cost-center codes (C17, KAN-94). Action: None.
- Fixed custom email notification templates reverting to default branding after system maintenance updates (C18, KAN-95). Action: None.
