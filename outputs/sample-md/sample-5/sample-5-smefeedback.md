# sample-5 SMEFeedback

## What's New
- Automated carrier detention and demurrage fee auditing validates invoiced waiting charges against GPS gate-in and gate-out timestamps before approval. (C47, KAN-186). Action: None.

## Improvements
- Safety stock threshold alerts now factor in regional transit lead times and seasonal demand spikes. (C5, KAN-51). Action: Review and update lead-time buffers in Inventory Rules.
- Cold-chain telemetry logs display temperature excursion timestamps alongside carrier handover checkpoints. (C7, KAN-53). Action: None.
- Added automated carbon footprint calculation per shipment leg to track Scope 3 emissions across ocean, air, and road carriers. (C26, KAN-75). Action: None.

## Fixed
- Resolved EDI 856 parsing failures, due to which you can now have alphanumeric prefixes in supplier tracking numbers. (C9, KAN-55). Action: None.

## Known Issues
- Fixed partial pallet label reprint sequences that duplicated master serial shipping container codes (SSCC) when reprinting damaged thermal labels. (C48, KAN-187). Action: None.
