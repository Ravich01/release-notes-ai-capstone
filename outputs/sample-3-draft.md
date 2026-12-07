# Northwind Finance Module 26.12 Release Notes

## What's New
- SFDC:Label locator type learns native SFDC objects using Salesforce labels, which supports UI changes more reliably. Applies to the recorder and Chrome Object Spy (Automation testers). Action: None.
- New set of SFDC actions for different SFDC objects (Automation testers). Action: None.
- Web Recorder supports OpenURL, NavigateBack, NavigateForward, Refresh, and Delete Cookies browser actions (Automation testers). Action: None.

## Improvements
- Chrome Object Spy UI can be detached from the application under test page and can learn child-window objects, either in a separate Object Spy instance or by switching between parent and child windows in one UI (Automation testers). Action: None.
- Locator preference is saved locally and kept across all Object Spy sessions for a user (Automation testers). Action: None.
- Mandatory status of custom action parameters can be edited even after the action is added to a task or test case (Automation testers). Action: None.
- Database query timeout can be raised above 30 seconds by setting DatabaseQueryTimeout in the Northwind Server Settings file (Automation testers). Action: Edit the Northwind Server Settings file to set DatabaseQueryTimeout.
- Chrome Object Spy shows a message explaining how to restore the database connection when an MS SQL connection fails (Automation testers). Action: None.
- Git integration workflow updated to stop repeated incorrect Task modification notifications (Automation testers). Action: None.

## Fixed
- Saving test cases with large test data attached with filters (Automation testers). Action: None.
- Aborted scheduler executions show the correct execution time and end after a set period if no progress response arrives (Automation testers). Action: None.
- Northwind Server refreshes the database connection when it goes stale after a temporary connectivity issue (Automation testers). Action: None.
- Reports and Dashboard access failed when the Northwind Server URL contained blank spaces (Automation testers). Action: None.
- Reports and Dashboard sign in failed when the Active Directory domain differed from the email domain (Automation testers). Action: None.
- Work was lost when a Remote Desktop Connection reset triggered an automatic reload (Automation testers). Action: None.

## Changes in Draft (Jira status: To Do)
## What's New
- SFDC:Label locator type learns native SFDC objects using Salesforce labels, which supports UI changes more reliably. Applies to the recorder and Chrome Object Spy (C1, KAN-19, To Do). Action: None.
- New set of SFDC actions for different SFDC objects (C2, KAN-20, To Do). Action: None.
- Web Recorder supports OpenURL, NavigateBack, NavigateForward, Refresh, and Delete Cookies browser actions (C3, KAN-21, To Do). Action: None.

## Improvements
- Chrome Object Spy UI can be detached from the application under test page and can learn child-window objects, either in a separate Object Spy instance or by switching between parent and child windows in one UI (C4, KAN-22, To Do). Action: None.
- Database query timeout can be raised above 30 seconds by setting DatabaseQueryTimeout in the Northwind Server Settings file (C7, KAN-25, To Do). Action: Edit the Northwind Server Settings file to set DatabaseQueryTimeout.

## Fixed
- Saving test cases with large test data attached with filters (C10, KAN-28, To Do). Action: None.
- Aborted scheduler executions show the correct execution time and end after a set period if no progress response arrives (C11, KAN-29, To Do). Action: None.
- Northwind Server refreshes the database connection when it goes stale after a temporary connectivity issue (C12, KAN-30, To Do). Action: None.
- Reports and Dashboard login failed when the Active Directory domain differed from the email domain (C14, KAN-32, To Do). Action: None.
