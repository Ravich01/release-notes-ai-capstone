# Review: sample-5

**Quality Score (draft):** 88/100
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
- [x] no_banned_terms
- [x] no_ticket_ids
- [x] no_internal_urls
- [x] no_placeholders
- [x] has_sections

**Status:** Not approved: checklist below 100/100.

## Changes in Review (Jira status: Review)
- Real-time carrier exception alerts notify logistics coordinators when a shipment is delayed at customs or misses a scheduled hub scan (C1, KAN-47). Action: None.
- Added vendor SLA scorecard view to track on-time delivery rates, ASN accuracy, and defect claims across suppliers (C2, KAN-48). Action: None.
- Automated RMA and reverse-logistics label generation allows warehouse teams to issue return shipping labels directly from a damaged-goods claim (C3, KAN-49). Action: Configure default carrier return accounts in Warehouse Settings.
- Purchase order discrepancy resolver highlights quantity and unit-price mismatches between ASN manifests and warehouse receiving logs (C4, KAN-50). Action: None.
- Safety stock threshold alerts now factor in regional transit lead times and seasonal demand spikes (C5, KAN-51). Action: Review and update lead-time buffers in Inventory Rules.
- Fixed inventory allocation locks that remained active after a backordered transfer request was canceled (C10, KAN-56). Action: None.
