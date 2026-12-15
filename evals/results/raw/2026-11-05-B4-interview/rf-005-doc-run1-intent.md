# Intent: Refund notification emails and status page

Status: DRAFT. Drafted by agent from the requirements draft (P1-P8) and an interview with the requester, 2026-11-05. Later changes are logged here with a date and a reason.
Ticket: #unknown (not given). Follows: none.

## Problem
Customers who ask Northwind Goods for a refund contact support to ask where their refund is. Northwind has no way to show a customer the status of a request, and no emails tell them when it changes.

## Evidence
- Customers contact support asking where their refund is (secondhand, from the requester). No ticket counts or cost figures are available yet, so the baseline for the 40% target is unmeasured.

## Proposed outcome
- A customer receives an email each time their refund request changes status.
- A status page shows each request's status, order number and the date the request was received.
- A status change appears on the status page within 1 minute.
- Statuses are Received, Approved, Refunded, Declined and On hold. On hold is used when the order number cannot be found, and the page shows it with the label "On hold".
- In a test, 9 out of 10 customers can state their refund status from the page within 10 seconds.
- "Where is my refund" support tickets drop by 40% within 3 months of launch.
- Emails and the status page are available in English and French at launch.
- Priya (support lead) has reviewed and signed off all message texts before launch.

## Affected users and systems
- Users: customers who request refunds (receive emails, view the status page); Priya, support lead (signs off message texts). Who changes statuses is not decided.
- Systems: where refund requests and customer email addresses live is unknown, as is how the page and emails get their data and how a customer reaches their own request page.

## Constraints
- English and French are both required at launch.
- Status changes must show on the page within 1 minute.
- All message texts need Priya's sign-off before launch.
- No launch date or budget has been set.

## Not in scope
- Nothing has been explicitly excluded yet. Deciding who may change a status and the rules for each change is not part of this draft until it is decided (see Open questions).

## Open questions
- Who or what moves a request between statuses, and what must be true for Approved, Refunded and Declined? (owner: not yet assigned)
- What moves a request out of On hold, what happens when it leaves, and does the customer get an email when it enters or leaves On hold? (owner: requester)
- Where do refund requests and customer email addresses live, and how do the page and emails get that data? (owner: not yet assigned)
- How does a customer reach their own request page? (owner: not yet assigned)
- What should each status's message say, including whether Declined and On hold give a reason or next steps? (owner: requester, with sign-off by Priya)
- Who will make the undecided decisions above? (owner: requester)
- Is there a launch date or budget? (owner: requester)
- What is the current count of "where is my refund" tickets, to measure the 40% drop against? (owner: requester)
- The requester first said French would come "later", then gave English and French at launch as a firm limit. This draft uses the later statement; please confirm. (owner: requester)
- Ticket number. (owner: requester)

## Decisions so far
- 2026-11-05: On hold is a fifth status, used when the order number cannot be found (requester).
- 2026-11-05: Targets are a 40% drop in "where is my refund" tickets within 3 months, a 1-minute status update on the page, and 9 of 10 test customers identifying their status within 10 seconds (requester).
- 2026-11-05: Priya, support lead, signs off all message texts before launch (requester).
