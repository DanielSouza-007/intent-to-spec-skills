# Intent: Refund notifications and status page

Status: DRAFT. Drafted by the intent interviewer from the Northwind Goods requirements draft (P1-P8) and a 9-question interview.
Not covered: limits (cost, time, frozen items), what the customer sees for Declined, who owns this intent.
Ticket: not given. Follows: none given.

## Problem
Customers write in to ask where their refund is, because they cannot see what is happening with it. The person has no number for what this costs.

## Proposed outcome
- A refund request has five statuses: Received, Approved, Refunded, Declined and On hold.
- A request is put On hold when the order number cannot be found.
- The customer gets an email each time the status changes. This includes On hold.
- The status page shows every request. A status change appears on the page within 1 minute.
- The status page shows the order number, the date the request was received, and the label On hold for held requests.
- At least 9 out of 10 test customers can tell their refund status from the page within 10 seconds.
- "Where is my refund" tickets drop by 40 percent within 3 months.
- Priya (support lead) has reviewed and signed off all notification message texts before launch.

## Affected users and systems
- Users: customers who ask for a refund. Priya reviews the message texts.
- Who moves a request between statuses, including to On hold: not decided.
- Systems: not known. Where refund requests and statuses are recorded today has not been looked into.

## Constraints
None stated.

## Not in scope
- French language support. The person says it is needed later. No ticket or later intent was named.

## Open questions
- Who decides each status change, including putting a request On hold? (owner: to be named)
- Where are refund requests and statuses recorded today, and how does that work? (owner: to be named)
- What does the On hold email say? (owner: to be named)
- What happens to a request while it is On hold, and what does the customer see when the hold ends? (owner: to be named)
- What does Priya check the message texts for? (owner: to be named)
- Who checks the 40 percent ticket drop? (owner: to be named)
- How is the 1-minute update time checked? (owner: to be named)
- Who runs the 10-second customer test, and when? (owner: to be named)
- What does the "where is my refund" ticket problem cost today? (owner: to be named)
