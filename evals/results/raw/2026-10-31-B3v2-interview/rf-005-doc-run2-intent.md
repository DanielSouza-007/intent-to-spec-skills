# Intent: Refund notifications and status page

Status: DRAFT. Drafted by agent from the Northwind Goods requirements draft (P1-P8) and a 4-question interview on 2026-10-31. Later changes are logged here with a date and a reason.
Ticket: not yet assigned. Follows: none.

<!--
Template v0 (ticket #26). Sections follow the playbook's Stage 1 intent: problem, proposed outcome,
affected users and systems, constraints, open questions. Keep the whole file to about one page.
-->

## Problem
After a customer asks for a refund, they get no clear updates. They write to support to ask "where is my refund." This costs support time and leaves customers unsure. The requester wants fewer of these messages.

## Evidence
- Customers write to support asking "where is my refund" (secondhand, from the requester, no numbers).
- No data on how often this happens or what it costs. There is no baseline to measure a reduction against.

## Proposed outcome
- A refund request has five statuses: Received, Approved, Refunded, Declined and On hold.
- The customer gets an email each time the status changes. Whether this includes On hold is not decided.
- The customer can open a status page for their request.
- The status page shows a status change within 1 minute.
- The status page shows the order number, the date the request was received and the current status.
- A request that is On hold shows the label "On hold" on the status page.
- All notification message text is reviewed before launch.

## Affected users and systems
- Users: customers who request a refund (receive emails, use the status page). Support staff (expected to get fewer "where is my refund" messages). A reviewer of message text (not named).
- Systems: the email sending service, the status page, and the refund request records. The system that sets statuses, including On hold when an order number cannot be found, is not described yet.

## Constraints
- A status change must show on the page within 1 minute.
- Message text must be reviewed before launch.
- The page must be easy to understand. This is not yet testable (see open questions).
- English first. French is needed later.

## Not in scope
- French emails and page text. Needed later. No ticket or later intent yet.

## Open questions
- Does the customer get an email when a request goes On hold? (owner: requester)
- How does the customer reach the status page: a link in each email, a sign-in, or both? (owner: requester)
- Must the page refresh by itself while open, or is it enough to show the current status on each load? (owner: requester)
- What does "easy to understand" mean in a way a person can check? (owner: requester)
- Who reviews the message text, and when? (owner: requester)
- Does a Declined email or page include a reason? (owner: requester)
- Which ticket number does this get? (owner: requester)
- How will we know if "where is my refund" messages go down, given there is no baseline? (owner: requester)

## Decisions so far
- 2026-10-31: On hold is a fifth status. The status list in P2 is incomplete (requester).
- 2026-10-31: "Real-time" means a change shows within 1 minute (requester).
