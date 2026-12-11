# Northwind Admin Staff Module 26.12 Release Notes

## What's New
- Added dark mode option in Settings. (All users). Action: None. <!--jira:KAN-7-->
- Added dark mode option in admin system settings. (All users). Action: None. <!--jira:KAN-8-->
- Added role-based access control (RBAC) policy templates allowing administrators to clone permission sets across regional departments in one click. (System administrators). Action: None. <!--jira:KAN-86-->
- Automated employee onboarding and offboarding workflows provision SSO accounts, assign module licenses, and revoke API tokens based on HR directory status changes. (IT administrators). Action: Connect HRIS directory sync in Identity Settings. <!--jira:KAN-87-->
- Visitor management and desk-booking portal lets office coordinators issue temporary building badges and track daily workspace occupancy. (Office administrators). Action: None. <!--jira:KAN-88-->

## Improvements
- Faster sign in on slow networks. (Mobile users). Action: None. <!--jira:KAN-9-->
- Dashboard loads 40% faster for large teams. (Team admins). Action: None. <!--jira:KAN-10-->
- Improved search relevance. (All users). Action: None. <!--jira:KAN-14-->
- Centralized audit log viewer supports filtering user sign in events, permission escalations, and configuration edits by IP address and date range. (Security administrators). Action: None. <!--jira:KAN-89-->

## Fixed
- Fixed crash when exporting empty reports. (Analysts). Action: None. <!--jira:KAN-11-->
- Fixed dashboard not saving preferences. (All users). Action: None. <!--jira:KAN-12-->
- Fixed an issue where SAML 2.0 single sign-on sessions expired prematurely when users switched between sub-modules in separate browser tabs. (IT administrators). Action: None. <!--jira:KAN-93-->

## Known Issues
- Notifications may arrive up to 5 minutes late on Android. (Android users). Action: Check notification settings after update. <!--jira:KAN-13-->

# Northwind Retail Module 26.12 Release Notes

## Breaking Changes
- Removed legacy v1 export API; use the v2 export endpoint instead. (Integration developers). Action: Migrate to v2 export endpoint before upgrading. <!--jira:KAN-15-->

## What's New
- Added scheduled exports. (Team admins). Action: None. <!--jira:KAN-16-->
- Added mobile point-of-sale (mPOS) contactless tap-to-pay checkout so floor staff can process split-tender payments anywhere in the store. (Store associates). Action: Pair NFC card readers in POS Device Settings. <!--jira:KAN-76-->
- Dynamic markdown optimizer recommends automated clearance price tiers based on sell-through velocity, seasonal end dates, and regional stock levels. (Merchandisers). Action: None. <!--jira:KAN-78-->

## Improvements
- Sign in now remembers device for 30 days. (All users). Action: None. <!--jira:KAN-18-->
- Loyalty rewards engine now applies tiered birthday multipliers and instant point redemptions across both e-commerce carts and in-store registers. (Marketing specialists). Action: None. <!--jira:KAN-79-->
- Planogram compliance scanner compares shelf photos against store-specific merchandising layouts to highlight missing facings and misplaced price tags. (Store managers). Action: None. <!--jira:KAN-80-->
- End-of-day register reconciliation report groups cash drawer variances, gift card activations, and voided transactions by cashier shift. (Store managers). Action: None. <!--jira:KAN-82-->

## Fixed
- Fixed incorrect time zone on weekly reports. (Analysts). Action: None. <!--jira:KAN-17-->
- Endless-aisle kiosk mode allows out-of-stock sizes or colors to be ordered at the register with free ship-to-home fulfillment. (Store associates). Action: Enable Ship-to-Home Routing in Store Fulfillment Settings. <!--jira:KAN-81-->
- Resolved barcode scanner timeouts when reading damaged or low-contrast GS1-128 labels on apparel hangtags. (Store associates). Action: None. <!--jira:KAN-84-->

# Northwind Finance Module 26.12 Release Notes

## What's New
- ASC 606 and IFRS 15 revenue recognition engine automates deferred revenue amortization schedules for multi-year subscription contracts. (Revenue accountants). Action: None. <!--jira:KAN-21-->
- Real-time cash flow forecasting dashboard models 13-week liquidity projections using open receivables, scheduled payables, and payroll commitments. (Financial planners). Action: None. <!--jira:KAN-23-->

## Improvements
- Accounts receivable dunning workflows allow customizable escalation cadences and automated payment link generation based on customer risk scores. (Accounts receivable specialists). Action: None. <!--jira:KAN-26-->
- General ledger journal entry bulk uploader validates balanced debit and credit totals and active account codes prior to posting. (Staff accountants). Action: None. <!--jira:KAN-27-->

## Fixed
- Month-end close checklist tracks sub-ledger lock dependencies across accounts receivable, accounts payable, and fixed assets with automated sign-off alerts. (Finance controllers). Action: None. <!--jira:KAN-24-->
- Fixed duplicate ACH payment batch submissions when a treasury approver clicked Submit twice during slow gateway responses. (Treasury analysts). Action: None. <!--jira:KAN-31-->

# Northwind Customer Support Module 26.12 Release Notes

## What's New
- AI-assisted ticket routing automatically classifies incoming customer emails by urgency and assigns them to the right tier-1 or tier-2 queue. (Support agents). Action: None. <!--jira:KAN-37-->
- Added multi-channel conversation merging so agents can combine live chat, email, and phone logs from the same customer into one timeline. (Support agents). Action: None. <!--jira:KAN-38-->
- New self-service Knowledge Base widget allows customers to search troubleshooting articles directly inside the support portal before submitting a ticket. (Support administrators). Action: Enable the Knowledge Base widget in Portal Settings. <!--jira:KAN-39-->
- Added automated post-call transcript summarization that populates CRM case notes and follow-up action items within 10 seconds of call completion. (Support agents). Action: None. <!--jira:KAN-102-->

## Improvements
- SLA countdown timer now pauses automatically when a ticket status is set to Awaiting Customer Response and resumes upon reply. (Support agents). Action: None. <!--jira:KAN-40-->
- Canned response templates support dynamic customer variables such as account tier, open order ID, and regional support hours. (Support agents). Action: None. <!--jira:KAN-41-->
- CSAT survey triggers can be configured to send after a custom delay window rather than immediately upon ticket closure. (Support administrators). Action: Configure the CSAT delay timer in Notification Settings. <!--jira:KAN-42-->
- Agent collision detection displays a live banner when two agents open or type in the same customer ticket simultaneously. (Support agents). Action: None. <!--jira:KAN-43-->
- Added automatic language detection and inline machine translation for incoming customer chat and email messages across 25 supported languages. (Support agents). Action: None. <!--jira:KAN-74-->

## Fixed
- Fixed an issue where inline screenshots pasted into ticket replies failed to render for customers using desktop email clients. (Support agents). Action: None. <!--jira:KAN-44-->
- Resolved duplicate webhook notifications triggered when a support supervisor reassigned a ticket across regional queues. (Support administrators). Action: None. <!--jira:KAN-45-->

# Northwind Supply Chain Module 26.12 Release Notes

## What's New
- Real-time carrier exception alerts notify logistics coordinators when a shipment is delayed at customs or misses a scheduled hub scan. (Logistics coordinators). Action: None. <!--jira:KAN-47-->
- Added vendor SLA scorecard view to track on-time delivery rates, ASN accuracy, and defect claims across suppliers. (Procurement specialists). Action: None. <!--jira:KAN-48-->
- Introducing the Purchase order discrepancy resolver to highlight quantity and unit-price mismatches between ASN manifests and warehouse receiving logs. (Warehouse operators). Action: None. <!--jira:KAN-50-->
- Added multi-tier supplier risk heatmaps tracking geopolitical alerts, weather disruptions, and single-source component dependencies. (Procurement specialists). Action: None. <!--jira:KAN-59-->

## Improvements
- Automated RMA and reverse-logistics label generation allows warehouse teams to issue return shipping labels directly from a damaged-goods claim. (Warehouse operators). Action: Configure default carrier return accounts in Warehouse Settings. <!--jira:KAN-49-->
- Safety stock threshold alerts now factor in regional transit lead times and seasonal demand spikes. (Inventory planners). Action: Review and update lead-time buffers in Inventory Rules. <!--jira:KAN-51-->
- Bulk CSV import for freight rate cards validates currency codes and weight brackets before committing updates. (Logistics coordinators). Action: None. <!--jira:KAN-52-->
- Added automated carbon footprint calculation per shipment leg to track Scope 3 emissions across ocean, air, and road carriers. (Logistics coordinators). Action: None. <!--jira:KAN-75-->

## Fixed
- Fixed an issue where split shipments across multiple containers showed partial fulfilment as closed in the vendor portal. (Logistics coordinators). Action: None. <!--jira:KAN-54-->
- Resolved EDI 856 parsing failures, due to which you can now have alphanumeric prefixes in supplier tracking numbers. (Supply chain administrators). Action: None. <!--jira:KAN-55-->
