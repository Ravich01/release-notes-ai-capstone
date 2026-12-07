# Northwind Customer Support Module 26.12 Release Notes

## What's New
- AI-assisted ticket routing automatically classifies incoming customer emails by urgency and assigns them to the right tier-1 or tier-2 queue (Support agents). Action: None.
- Added multi-channel conversation merging so agents can combine live chat, email, and phone logs from the same customer into one timeline (Support agents). Action: None.
- New self-service Knowledge Base widget allows customers to search troubleshooting articles directly inside the support portal before submitting a ticket (Support administrators). Action: Enable the Knowledge Base widget in Portal Settings.
- Added real-time sentiment analysis indicators on incoming chat transcripts to flag frustrated customers for priority supervisor escalation (Support agents). Action: None.

## Improvements
- SLA countdown timer now pauses automatically when a ticket status is set to Awaiting Customer Response and resumes upon reply (Support agents). Action: None.
- Canned response templates support dynamic customer variables such as account tier, open order ID, and regional support hours (Support agents). Action: None.
- CSAT survey triggers can be configured to send after a custom delay window rather than immediately upon ticket closure (Support administrators). Action: Configure the CSAT delay timer in Notification Settings.
- Agent collision detection displays a live banner when two agents open or type in the same customer ticket simultaneously (Support agents). Action: None.
- Added automatic language detection and inline machine translation for incoming customer chat and email messages across 25 supported languages (Support agents). Action: None.

## Fixed
- Fixed an issue where inline screenshots pasted into ticket replies failed to render for customers using desktop email clients (Support agents). Action: None.
- Resolved duplicate webhook notifications triggered when a support supervisor reassigned a ticket across regional queues (Support administrators). Action: None.
- Fixed filter pagination on the Escalated Tickets dashboard when viewing more than 500 open records (Support agents). Action: None.

## Changes in Draft (Jira status: To Do)
## Improvements
- Added automatic language detection and inline machine translation for incoming customer chat and email messages across 25 supported languages (C12, KAN-74, To Do). Action: None.
