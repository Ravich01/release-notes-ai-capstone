# Northwind Customer Support Module 26.12 Release Notes

## What's New
- Support agents can now merge duplicate customer inquiries from email, live chat, and social channels into a single chronological thread, or split multi-issue tickets into separate child cases without losing attachment history. (Support Agents, Team Leads). Action: None. <!--jira:KAN-133-->
- Customers can now initiate self-service warranty exchanges directly from their order history page, generating prepaid return shipping labels and linking the RMA tracking number automatically to a support case. (Support Agents, Returns Coordinators). Action: Configure eligible return windows in Support > Self-Service RMA. <!--jira:KAN-151-->
- Support specialists can now request a one-click browser co-browsing session with sensitive form fields automatically masked, allowing agents to highlight UI controls directly on the customer screen. (Tier-2 Support Agents, Technical Specialists). Action: Enable co-browsing permissions in Support > Channel Settings. <!--jira:KAN-153-->
- Completed phone support calls now automatically attach a structured call transcript summary and extracted follow-up tasks directly to the customer ticket timeline. (Support Agents, Team Leads). Action: Enable call transcription in Support > Voice Channels. <!--jira:KAN-165-->
- Support and account specialists now receive automated 30-day renewal health alerts whenever customer product usage drops by more than 25% month-over-month, paired with guided outreach templates. (Customer Success Managers, Senior Support Agents). Action: Configure health thresholds in Support > Retention Alerts. <!--jira:KAN-174-->

## Improvements
- Ticket queues now display color-coded SLA countdown badges that turn amber 30 minutes before breach and red upon expiration. (Support Agents, Supervisors). Action: None. <!--jira:KAN-134-->
- Incoming email and chat replies expressing repeated frustration or urgent cancellation intent are now automatically flagged with a high-priority sentiment indicator for rapid supervisor review. (Support Supervisors, Senior Agents). Action: None. <!--jira:KAN-152-->

## Fixed
- Fixed custom ticket view filters resetting to default queues whenever an agent refreshed their browser session. (Support agents). Action: None. <!--jira:KAN-103-->
- Resolved an issue where regional public holidays configured in the support schedule were ignored when calculating automated out-of-office email replies. (Support Operations, Team Leads). Action: None. <!--jira:KAN-154-->

## Known Issues
- Running a bulk tag-removal macro on more than 500 closed tickets simultaneously leaves up to 10% of records unchanged until the search index refreshes. Workaround: Run bulk tag edits in batches of 200 tickets or fewer. (Support Supervisors). Action: None. <!--jira:KAN-166-->

## Changes in Draft (Jira status: To Do)
None.
