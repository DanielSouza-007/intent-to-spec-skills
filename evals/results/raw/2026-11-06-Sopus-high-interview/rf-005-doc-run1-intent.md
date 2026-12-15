# Intent: Northwind Goods refund notifications and status page

Status: DRAFT. Drafted by the intent interviewer from the Northwind Goods requirements draft (P1-P8) and a 10-question interview.
Not covered: limits (cost, time, data, compliance rules), evidence that the problem is real, what the email contains, what "easy to understand" means, cases such as a failed email or a customer with more than one request.
Owner: the person who gave the draft (name not given). They decide all open questions below.
Ticket: not given.

## Problem
After asking for a refund, customers do not know where their refund is, so they contact support to ask. The owner has no more detail on what happens today.

## Proposed outcome
- A refund request has five statuses: Received, Approved, Refunded, Declined and On hold.
- The customer receives an email each time the status of their request changes.
- The status page shows a status change within 1 minute.
- The status page shows the order number and the date the request was received.
- A request that is On hold appears on the status page with the label On hold.
- The status page is easy to understand (P7). No check is defined yet.
- Success: "where is my refund" support tickets drop by 40 percent within 3 months.

## Affected users and systems
- Users: customers who ask for a refund (receive the emails, use the status page). Support, who get the "where is my refund" contacts today. Priya, support lead, who reviews and signs off the message texts.
- Systems: the notification emails and the status page. The source of status changes is not known.

## Constraints
- Priya reviews and signs off all message texts before launch.
- No other limits were stated.

## Not in scope
- French. The owner said it is needed later. No ticket or later intent was named.

## Open questions
- Where does a status change come from? (owner: the intent owner)
- Who puts a request On hold, and how? (owner: the intent owner)
- What happens to a request after it goes On hold? (owner: the intent owner)
- Who can see which requests on the status page? The owner's working assumption is that each customer sees only their own. This is a guess, not a decision. (owner: the intent owner)
- P3 sends an email on each status change, and On hold is now a status. Does a change to or from On hold send an email? (owner: the intent owner)
- For the 40 percent drop: what is the baseline, when do the 3 months start, and who checks it? (owner: the intent owner)
- What does "easy to understand" mean, and how is it checked? (owner: the intent owner)
- When is French needed? (owner: the intent owner)

## Decisions so far
- 2026-11-06: On hold is a fifth status. The list in P2 was incomplete (intent owner).
- 2026-11-06: "Real-time" means the status page shows a change within 1 minute (intent owner).
- 2026-11-06: Success is a 40 percent drop in "where is my refund" support tickets within 3 months (intent owner).
- 2026-11-06: Priya reviews and signs off all message texts before launch (intent owner).
