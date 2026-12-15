# Intent: Northwind Goods refund notifications and status page

Status: DRAFT. Drafted by the intent interviewer from the Northwind Goods requirements draft (P1-P8) and a 10-question interview.
Not covered: limits (cost, time, data, frozen items), evidence for the problem, and cases other than On hold (for example a Declined request, a failed email, or a second request for the same order).
Owner: the draft author, who owns the business and decides the open questions.
Ticket: not given.

## Problem
After a customer asks for a refund, they do not know where their refund is. So they contact support to ask. These "where is my refund" tickets are the cost the owner cares about. No dollar figure has been worked out.

## Proposed outcome
- "Where is my refund" tickets drop by 40 percent within 3 months. How they are counted is not decided.
- A refund request has five statuses: Received, Approved, Refunded, Declined and On hold.
- A request is put On hold when its order number cannot be found.
- The customer receives an email each time the status changes. Whether a move to On hold sends an email is not decided.
- A status change shows on the status page within 1 minute.
- The status page shows the order number and the date the request was received.
- An On hold request appears on the status page with the label On hold.
- The status page shows a customer's refund requests.
- The status page is easy to understand (P7). How this is checked is not stated.

## Affected users and systems
- Users: customers who ask for a refund. They receive the emails and use the status page. Priya, the support lead, reviews the message texts. The support team receives the "where is my refund" tickets.
- Systems: refund notification emails and the status page. The source of the status data is not known.

## Constraints
- Priya reviews and signs off all message texts before launch.
- No cost, time or data limits were stated.

## Not in scope
- French. The owner said it is needed later. No ticket or later intent was named.

## Open questions
- Where does the status of a refund request come from, and how do the emails and the status page find out about a change? (owner: draft author)
- Does a move to On hold send an email? (owner: draft author)
- What happens next to a request that is On hold? (owner: draft author)
- For an On hold request whose order number cannot be found, what does the status page show in place of the order number? (owner: draft author)
- How does the status page decide which requests one customer sees? (owner: draft author)
- How are "where is my refund" tickets counted, and from what date do the 3 months run? (owner: draft author)
- How is "easy to understand" (P7) checked? (owner: draft author)
- Which ticket does this intent belong to? (owner: draft author)
