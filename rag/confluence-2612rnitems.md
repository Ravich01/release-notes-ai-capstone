Heading: Automated SCIM Group-to-Role Synchronization
Category Type: New feature
Module: Admin staff
Description: System administrators can now map identity provider security groups directly to application permission roles via SCIM 2.0, automatically granting or revoking access when employees join, transfer, or leave the organization. (Audience: System Admins, IT Security | Action: Configure SCIM mappings in *Admin > Identity Provider*.)
Summary: System administrators can now map identity provider security groups directly to application permission roles via SCIM 2.0, automatically granting or revoking access when employees join, transfer, or leave the organization.

Heading: Granular Session IP Binding for Privileged Roles
Category Type: Improvement
Module: Admin staff
Description: Active administrator sessions can now be bound to the originating client IP address, automatically invalidating session cookies if a sudden network location change is detected mid-session. (Audience: Security Admins, Compliance Officers | Action: Enable IP binding in *Security > Session Policies*.)
Summary: Active administrator sessions can now be bound to the originating client IP address, automatically invalidating session cookies if a sudden network location change is detected mid-session.

Heading: Dynamic Curbside Arrival Geofencing
Category Type: New feature
Module: Retail
Description: Mobile app check-ins now trigger automated arrival alerts on store fulfillment tablets when a customer enters a 200-meter store geofence, allowing associates to stage orders at the curb before the vehicle parks. (Audience: Store Associates, Fulfillment Leads | Action: Configure geofence radii in *Store Operations > Curbside Pickup*.)
Summary: Mobile app check-ins now trigger automated arrival alerts on store fulfillment tablets when a customer enters a 200-meter store geofence, allowing associates to stage orders at the curb before the vehicle parks.

Heading: Real-Time Multi-Store Inventory Lookup at POS
Category Type: Improvement
Module: Retail
Description: Cashiers can now check live stock availability across neighboring branch locations directly from the register screen and reserve items for same-day customer pickup. (Audience: Cashiers, Sales Associates | Action: None.)
Summary: Cashiers can now check live stock availability across neighboring branch locations directly from the register screen and reserve items for same-day customer pickup.

Heading: Automated Vendor W-9 & Tax Certificate Expiration Tracking
Category Type: New feature
Module: Finance
Description: The accounts payable portal now tracks expiration dates on uploaded vendor tax compliance documents and automatically places payment holds on profiles with overdue renewals. (Audience: Accounts Payable, Tax Compliance | Action: Enable document hold rules in *Finance > Vendor Compliance*.)
Summary: The accounts payable portal now tracks expiration dates on uploaded vendor tax compliance documents and automatically places payment holds on profiles with overdue renewals.

Heading: Multi-Currency Credit Memo FX Rate Lock
Category Type: Fixed issue
Module: Finance
Description: Fixed an issue where applying a credit memo to an open foreign-currency invoice recalculated the exchange rate using the settlement date instead of the original invoice date. (Action: None.)
Summary: Fixed an issue where applying a credit memo to an open foreign-currency invoice recalculated the exchange rate using the settlement date instead of the original invoice date.

Heading: Automated Carrier Detention & Demurrage Fee Auditing
Category Type: New feature
Module: Supply Chain
Description: Freight audit workflows now cross-reference dock arrival timestamps against carrier detention invoices, flagging invalid dwell-time surcharges prior to payment approval. (Audience: Freight Auditors, Logistics Managers | Action: Configure free-time rules in *Transportation > Carrier Contracts*.)
Summary: Freight audit workflows now cross-reference dock arrival timestamps against carrier detention invoices, flagging invalid dwell-time surcharges prior to payment approval.

Heading: Partial Pallet Label Reprint Sequence
Category Type: Known issue
Module: Supply Chain
Description: When reprinting a damaged license plate number (LPN) label for a mixed-SKU pallet during staging, the thermal printer resets the carton sequence counter to `01` instead of retaining the original pallet index. Workaround: Reprint the full pallet manifest from the *Outbound Staging* screen rather than individual carton labels.
Summary: When reprinting a damaged license plate number (LPN) label for a mixed-SKU pallet during staging, the thermal printer resets the carton sequence counter to `01` instead of retaining the original pallet index.

Heading: Automated Sentiment-Driven Escalation Routing
Category Type: New feature
Module: Customer Support
Description: Live chat and email intake pipelines now detect elevated customer frustration signals in real time and automatically prioritize affected tickets into senior retention queues. (Audience: Support Supervisors, Retention Specialists | Action: Enable sentiment routing in *Support > Queue Rules*.)
Summary: Live chat and email intake pipelines now detect elevated customer frustration signals in real time and automatically prioritize affected tickets into senior retention queues.

Heading: Custom SLA Holiday Calendar Override
Category Type: Fixed issue
Module: Customer Support
Description: Resolved a bug where regional public holidays configured in secondary business-hour schedules were ignored during weekend ticket aging calculations. (Action: None.)
Summary: Resolved a bug where regional public holidays configured in secondary business-hour schedules were ignored during weekend ticket aging calculations.
