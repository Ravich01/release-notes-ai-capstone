## What’s New

### Delegated Sub-Admin Organizational Scopes - admin staff
Super administrators can now assign regional branch managers to manage user password resets, device enrollments, and group memberships strictly within their designated regional branch without exposing global tenant settings. (**Audience:** Super Admins, Regional IT Leads | **Action:** Define regional scopes in Admin > Organizational Units.)

### Instant Digital Receipt & E-Warranty Opt-In at POS - retail
Customers completing in-store checkouts can now scan a terminal QR code to receive an itemized digital receipt and automatically register serialized electronics for manufacturer warranty tracking without sharing personal email addresses at the counter. (**Audience:** Cashiers, Store Managers | **Action:** Enable QR receipt prompts in POS Terminal Settings > Customer Receipts.)

### Automated Fixed-Asset Depreciation Schedules - finance
Capitalized equipment purchases now automatically generate monthly straight-line or declining-balance depreciation journal entries upon asset activation and post directly to designated expense accounts. (**Audience:** Fixed Asset Accountants, Controllers | **Action:** Assign default asset class lifespans in Finance > Fixed Assets.)

### Lot & Expiration Date FEFO Picking Enforcement - supply chain
Warehouse pick lists for perishable and batch-tracked SKUs now automatically enforce First-Expired, First-Out (FEFO) bin sequencing and block scanner confirmation if an associate scans a newer lot ahead of expiring stock. (**Audience:** Warehouse Pickers, Quality Assurance Leads | **Action:** Enable FEFO rules on tracked item categories in Inventory > Lot Controls.)

### Automated Return Merchandise Authorization (RMA) Portal - customer support
Customers can now initiate self-service warranty exchanges directly from their order history page, generating prepaid return shipping labels and linking the RMA tracking number automatically to a support case. (**Audience:** Support Agents, Returns Coordinators | **Action:** Configure eligible return windows in Support > Self-Service RMA.)

## Enhancements

### Automated Webhook Failure Retry & Dead-Letter Queue - admin staff
Outbound system event webhooks now automatically retry failed deliveries using exponential backoff over 24 hours and preserve undelivered payloads in an inspectable dead-letter queue for one-click replay. (**Audience:** System Admins, Integration Engineers | **Action:** None.)

### Real-Time Curbside Arrival Geofence Alerts - retail
Store fulfillment tablets now trigger an audible chime and pin customer order details to the top of the dispatch queue the moment a shopper enters the store parking geofence. (**Audience:** Fulfillment Associates, Store Supervisors | **Action:** None.)

### Sentiment-Based Escalation Priority Tagging - customer support
Incoming email and chat replies expressing repeated frustration or urgent cancellation intent are now automatically flagged with a high-priority sentiment indicator for rapid supervisor review. (**Audience:** Support Supervisors, Senior Agents | **Action:** None.)

## Bug Fixes

### Early-Payment Vendor Discount Proration - finance
Resolved a calculation error where early-payment net-10 discounts were applied to freight and handling surcharges rather than strictly the eligible merchandise subtotal. (**Audience:** Accounts Payable | **Action:** None.)

### Vendor Lead-Time Rolling Average Recalculation - supply chain
Fixed an issue where canceled purchase orders were inadvertently included in vendor on-time delivery metrics, artificially skewing supplier scorecard lead-time averages. (**Audience:** Procurement Specialists, Buyers | **Action:** None.)
