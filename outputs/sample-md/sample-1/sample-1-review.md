# sample-1 In Review

## Changes in Review (Jira status: Review)
- Bulk user import wizard validates email uniqueness, department codes, and manager hierarchies before creating staff profiles. (C13, KAN-90). Action: None.
- Automated license utilization alerts notify department heads when inactive user seats exceed 30 days so unused licenses can be reclaimed. (C14, KAN-91). Action: Set inactivity threshold in License Management.
- Facility maintenance ticketing routes IT hardware, HVAC, and office supply requests to designated vendor queues with SLA tracking. (C15, KAN-92). Action: None.
- Resolved CSV export formatting errors that dropped leading zeros from employee badge IDs and cost-center codes. (C17, KAN-94). Action: None.
- Fixed custom email notification templates reverting to default branding after system maintenance updates. (C18, KAN-95). Action: None.
- Resolved a bug causing users on secondary corporate email domains to enter an infinite redirect loop after re-authenticating via SAML single sign-on. (C22, KAN-124). Action: None.
- Exporting role-based access matrices containing more than 500 custom permission nodes to CSV format truncates column headers past row 200, leaving downstream audit spreadsheets without. (C23, KAN-125). Action: Filter the permission matrix by department group before exporting.
