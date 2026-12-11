# Northwind Customer Support Module 26.12 Release Notes

## What's New
- AI-assisted ticket routing automatically classifies incoming customer emails by urgency and assigns them to the right tier-1 or tier-2 queue (Support agents). Action: None. <!--jira:KAN-37-->
- Added multi-channel conversation merging so agents can combine live chat, email, and phone logs from the same customer into one timeline (Support agents). Action: None. <!--jira:KAN-38-->
- New self-service Knowledge Base widget allows customers to search troubleshooting articles directly inside the support portal before submitting a ticket (Support administrators). Action: Enable the Knowledge Base widget in Portal Settings. <!--jira:KAN-39-->
- Added real-time sentiment analysis indicators on incoming chat transcripts to flag frustrated customers for priority supervisor escalation (Support agents). Action: None. <!--jira:KAN-73-->
- Added automated post-call transcript summarization that populates CRM case notes and follow-up action items within 10 seconds of call completion. (Support agents). Action: None. <!--jira:KAN-102-->

## Improvements
- SLA countdown timer now pauses automatically when a ticket status is set to Awaiting Customer Response and resumes upon reply (Support agents). Action: None. <!--jira:KAN-40-->
- Canned response templates support dynamic customer variables such as account tier, open order ID, and regional support hours (Support agents). Action: None. <!--jira:KAN-41-->
- CSAT survey triggers can be configured to send after a custom delay window rather than immediately upon ticket closure (Support administrators). Action: Configure the CSAT delay timer in Notification Settings. <!--jira:KAN-42-->
- Agent collision detection displays a live banner when two agents open or type in the same customer ticket simultaneously (Support agents). Action: None. <!--jira:KAN-43-->
- Added automatic language detection and inline machine translation for incoming customer chat and email messages across 25 supported languages (Support agents). Action: None. <!--jira:KAN-74-->

## Fixed
- Fixed an issue where inline screenshots pasted into ticket replies failed to render for customers using desktop email clients (Support agents). Action: None. <!--jira:KAN-44-->
- Resolved duplicate webhook notifications triggered when a support supervisor reassigned a ticket across regional queues (Support administrators). Action: None. <!--jira:KAN-45-->
- Fixed filter pagination on the Escalated Tickets dashboard when viewing more than 500 open records (Support agents). Action: None. <!--jira:KAN-46-->
