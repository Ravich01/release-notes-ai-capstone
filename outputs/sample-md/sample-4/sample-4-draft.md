# Northwind Customer Support Module 26.12 Release Notes

## What's New
- Added real-time sentiment analysis indicators on incoming chat transcripts to flag frustrated customers for priority supervisor escalation. (Support agents). Action: None. <!--jira:KAN-73-->
- Omnichannel Ticket Merge & Split. (None). Action: None. <!--jira:KAN-111-->
- During active ticket triage, the agent workspace now surfaces the top three matching help center articles based on customer intent and inserts trackable article links in one click. (Support Agents, Knowledge Managers). Action: None. <!--jira:KAN-116-->
- Support agents can now merge duplicate customer inquiries from email, live chat, and social channels into a single chronological thread, or split multi-issue tickets into separate child cases without losing attachment history. (Support Agents, Team Leads). Action: None. <!--jira:KAN-133-->
- Customers can now initiate self-service warranty exchanges directly from their order history page, generating prepaid return shipping labels and linking the RMA tracking number automatically to a support case. (Support Agents, Returns Coordinators). Action: Configure eligible return windows in Support > Self-Service RMA. <!--jira:KAN-151-->
- Support specialists can now request a one-click browser co-browsing session with sensitive form fields automatically masked, allowing agents to highlight UI controls directly on the customer screen. (Tier-2 Support Agents, Technical Specialists). Action: Enable co-browsing permissions in Support > Channel Settings. <!--jira:KAN-153-->
- Completed phone support calls now automatically attach a structured call transcript summary and extracted follow-up tasks directly to the customer ticket timeline. (Support Agents, Team Leads). Action: Enable call transcription in Support > Voice Channels. <!--jira:KAN-165-->
- Support and account specialists now receive automated 30-day renewal health alerts whenever customer product usage drops by more than 25% month-over-month, paired with guided outreach templates. (Customer Success Managers, Senior Support Agents). Action: Configure health thresholds in Support > Retention Alerts. <!--jira:KAN-174-->
- Automated Sentiment-Driven Escalation Routing. (None). Action: None. <!--jira:KAN-184-->

## Improvements
- Added automatic language detection and inline machine translation for incoming customer chat and email messages across 25 supported languages. (Support agents). Action: None. <!--jira:KAN-74-->
- Live SLA Countdown Indicators. (None). Action: None. <!--jira:KAN-112-->
- Canned Response Macro Variables. (None). Action: None. <!--jira:KAN-113-->
- When an active service incident is declared, the customer chat widget automatically displays a localized status notice and suppresses duplicate incident ticket creation until. (Support Supervisors, Incident Managers). Action: Configure incident triggers in Chat Widget > Status Rules. <!--jira:KAN-118-->
- Ticket queues now display color-coded SLA countdown badges that turn amber 30 minutes before breach and red upon expiration. (Support Agents, Supervisors). Action: None. <!--jira:KAN-134-->
- Incoming email and chat replies expressing repeated frustration or urgent cancellation intent are now automatically flagged with a high-priority sentiment indicator for rapid supervisor review. (Support Supervisors, Senior Agents). Action: None. <!--jira:KAN-152-->

## Fixed
- The filter pagination on the Escalated Tickets dashboard when viewing more than 500 open records. (Support agents). Action: None. <!--jira:KAN-46-->
- Fixed custom ticket view filters resetting to default queues whenever an agent refreshed their browser session. (Support agents). Action: None. <!--jira:KAN-103-->
- CSAT Survey Link Expiration. (None). Action: None. <!--jira:KAN-114-->
- Fixed an issue where multi-page PDF screenshots uploaded by customers failed to render inline inside the agent ticket timeline. (None). Action: None. <!--jira:KAN-117-->
- Resolved an issue where regional public holidays configured in the support schedule were ignored when calculating automated out-of-office email replies. (Support Operations, Team Leads). Action: None. <!--jira:KAN-154-->
- Resolved a bug where private agent whisper notes from a secondary merged ticket temporarily appeared in the public customer portal timeline. (None). Action: None. <!--jira:KAN-177-->
- Custom SLA Holiday Calendar Override. (None). Action: None. <!--jira:KAN-185-->

## Known Issues
- Escalation Tier Routing. (None). Action: None. <!--jira:KAN-115-->
- Running a bulk tag-removal macro on more than 500 closed tickets simultaneously leaves up to 10% of records unchanged until the search index refreshes. Workaround: Run bulk tag edits in batches of 200 tickets or fewer. (Support Supervisors). Action: None. <!--jira:KAN-166-->

## Changes in Draft (Jira status: To Do)
## What's New
- Support agents can now merge duplicate customer inquiries from email, live chat, and social channels into a single chronological thread, or split multi-issue tickets into separate child cases without losing attachment history. (C23, KAN-133, To Do). Action: None.
- Customers can now initiate self-service warranty exchanges directly from their order history page, generating prepaid return shipping labels and linking the RMA tracking number automatically to a support case. (C25, KAN-151, To Do). Action: Configure eligible return windows in Support > Self-Service RMA.
- Support specialists can now request a one-click browser co-browsing session with sensitive form fields automatically masked, allowing agents to highlight UI controls directly on the customer screen. (C27, KAN-153, To Do). Action: Enable co-browsing permissions in Support > Channel Settings.
- Completed phone support calls now automatically attach a structured call transcript summary and extracted follow-up tasks directly to the customer ticket timeline. (C29, KAN-165, To Do). Action: Enable call transcription in Support > Voice Channels.
- Support and account specialists now receive automated 30-day renewal health alerts whenever customer product usage drops by more than 25% month-over-month, paired with guided outreach templates. (C31, KAN-174, To Do). Action: Configure health thresholds in Support > Retention Alerts.

## Improvements
- Ticket queues now display color-coded SLA countdown badges that turn amber 30 minutes before breach and red upon expiration. (C24, KAN-134, To Do). Action: None.
- Incoming email and chat replies expressing repeated frustration or urgent cancellation intent are now automatically flagged with a high-priority sentiment indicator for rapid supervisor review. (C26, KAN-152, To Do). Action: None.

## Fixed
- Fixed custom ticket view filters resetting to default queues whenever an agent refreshed their browser session. (C14, KAN-103, To Do). Action: None.
- Resolved an issue where regional public holidays configured in the support schedule were ignored when calculating automated out-of-office email replies. (C28, KAN-154, To Do). Action: None.

## Known Issues
- Running a bulk tag-removal macro on more than 500 closed tickets simultaneously leaves up to 10% of records unchanged until the search index refreshes. Workaround: Run bulk tag edits in batches of 200 tickets or fewer. (C30, KAN-166, To Do). Action: None.
