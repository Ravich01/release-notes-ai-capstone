## Admin Staff

### What's New

#### Automated Service Account Key Expiry Enforcement

System administrators can now enforce a global 90-day rotation policy on machine-to-machine API credentials, automatically disabling unrotated tokens and notifying technical owners prior to deactivation. (**Audience:** Security Admins, DevOps Leads | **Action:** Enable key rotation policies in *Security > Service Accounts*.)

### Enhancements

#### Multi-Region Audit Log Streaming to SIEM

Real-time security and configuration audit events can now be streamed directly to external SIEM endpoints with sub-minute latency and built-in JSON schema validation. (**Audience:** Compliance Officers, Security Operations | **Action:** None.)

---

## Retail

### What's New

#### Smart Fitting Room Stock & Size Request Alerts

Customers scanning garment tags inside store fitting rooms can request alternate sizes or colors directly to associate wristwatches and aisle tablets without leaving the booth. (**Audience:** Sales Associates, Store Supervisors | **Action:** Pair fitting room beacons in *Store Operations > Floor Devices*.)

### Bug Fixes

**Split-Shipment Loyalty Tier Upgrade Delay:** Fixed an issue where customers crossing an annual spend threshold via multi-package online orders did not receive their upgraded VIP loyalty tier badge until 48 hours after final delivery. (**Action:** None.)

---

## Finance

### What's New

#### Automated Accrual Reversal Scheduling for Month-End Close

Accounting teams can now tag recurring expense accruals to auto-reverse on the first business day of the subsequent fiscal period without manual journal duplication. (**Audience:** Senior Accountants, Controllers | **Action:** Enable auto-reversal flags in *General Ledger > Journal Templates*.)

### Enhancements

#### Multi-Entity Intercompany Loan Interest Calculator

The treasury module now automatically computes daily accrued interest across internal subsidiary loan agreements using configurable benchmark rates and day-count conventions. (**Audience:** Treasury Analysts, Controllers | **Action:** None.)

---

## Supply Chain Management (SCM)

### What's New

#### Predictive Port Congestion & Vessel Delay Rerouting

Ocean freight tracking feeds now flag inbound container shipments facing multi-day port dwell delays and recommend alternate inland rail transshipment hubs to protect factory production schedules. (**Audience:** Global Logistics Managers, Import Planners | **Action:** Enable port risk alerts in *Transportation > Ocean Visibility*.)

### Known Issues

#### Hazardous Material SDS Sheet Auto-Print on Parcel Labels

When shipping mixed orders containing both standard items and regulated lithium-battery SKUs, the thermal pack station prints only the primary carrier label and omits the mandatory safety data sheet. **Workaround:** Reprint the hazardous material manifest manually from the *Compliance Documents* tab.

---

## Customer Support

### What's New

#### Proactive Subscription Renewal Risk Playbooks

Support and account specialists now receive automated 30-day renewal health alerts whenever customer product usage drops by more than 25% month-over-month, paired with guided outreach templates. (**Audience:** Customer Success Managers, Senior Support Agents | **Action:** Configure health thresholds in *Support > Retention Alerts*.)

### Bug Fixes

**Merged Ticket Internal Note Visibility:** Resolved a bug where private agent whisper notes from a secondary merged ticket temporarily appeared in the public customer portal timeline. (**Action:** None.)
