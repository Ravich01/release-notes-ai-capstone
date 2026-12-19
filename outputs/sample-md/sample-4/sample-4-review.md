# sample-4 In Review

## Changes in Review (Jira status: Review)
- Fixed custom ticket view filters resetting to default queues whenever an agent refreshed their browser session. (C14, KAN-103). Action: None.
- Support agents can now merge duplicate customer inquiries from email, live chat, and social channels into a single chronological thread, or split multi-issue tickets into separate child cases without losing attachment history. (C23, KAN-133). Action: None.
- Ticket queues now display color-coded SLA countdown badges that turn amber 30 minutes before breach and red upon expiration. (C24, KAN-134). Action: None.
- Customers can now initiate self-service warranty exchanges directly from their order history page, generating prepaid return shipping labels and linking the RMA tracking number automatically to a support case. (C25, KAN-151). Action: Configure eligible return windows in Support > Self-Service RMA.
- Incoming email and chat replies expressing repeated frustration or urgent cancellation intent are now automatically flagged with a high-priority sentiment indicator for rapid supervisor review. (C26, KAN-152). Action: None.
- Support specialists can now request a one-click browser co-browsing session with sensitive form fields automatically masked, allowing agents to highlight UI controls directly on the customer screen. (C27, KAN-153). Action: Enable co-browsing permissions in Support > Channel Settings.
- Resolved an issue where regional public holidays configured in the support schedule were ignored when calculating automated out-of-office email replies. (C28, KAN-154). Action: None.
- Completed phone support calls now automatically attach a structured call transcript summary and extracted follow-up tasks directly to the customer ticket timeline. (C29, KAN-165). Action: Enable call transcription in Support > Voice Channels.
- Running a bulk tag-removal macro on more than 500 closed tickets simultaneously leaves up to 10% of records unchanged until the search index refreshes. Workaround: Run bulk tag edits in batches of 200 tickets or fewer. (C30, KAN-166). Action: None.
- Support and account specialists now receive automated 30-day renewal health alerts whenever customer product usage drops by more than 25% month-over-month, paired with guided outreach templates. (C31, KAN-174). Action: Configure health thresholds in Support > Retention Alerts.
