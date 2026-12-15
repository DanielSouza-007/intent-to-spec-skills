# Intent: Refund notifications and status page

Status: DRAFT. Drafted by the intent interviewer from the Northwind Goods requirements draft (P1-P8) and a 9-question interview. Not covered: limits (cost, time, data rules), the Declined case, how a customer submits a refund request.
Ticket: not given. Follows: none.

## Problem
Customers write to support asking where their refund is. The requester has not worked out what this costs in money or time.

## Evidence
- Customers write to support asking where their refund is. Source: the requester's statement. No count was given.

## Proposed outcome
- A refund request has five statuses: Received, Approved, Refunded, Declined and On hold. P2 lists only four; On hold (P6) is a fifth status.
- The customer receives an email each time the status changes (P3). Whether a move to On hold sends an email is not decided.
- A request goes On hold when its order number cannot be found. It shows on the status page with the label On hold.
- The status page shows a status change within 1 minute.
- The status page shows the order number and the date the request was received.
- The status page is easy to understand. Check: in a test with customers, 9 out of 10 can tell their refund status within 10 seconds.
- Success measure: "where is my refund" support tickets drop by 40 percent within 3 months of launch.

## Affected users and systems
- Users: customers who ask for a refund. Support staff. Priya (support lead) reviews the message texts.
- Systems: not known. Which tools hold the refund requests, and where the emails and the status page get their data, is not decided.

## Constraints
- Priya reviews and signs off the notification message texts before launch.

## Not in scope
- French. The requester said it is needed later. No ticket yet.

## Open questions
- Who changes the status of a request, and how is the change recorded? (owner: the requester)
- Which tools hold the refund requests, and where do the emails and the status page get their data? (owner: the requester)
- Does a move to On hold send an email? (owner: the requester)
- What happens to an On hold request next? (owner: the requester)
- How does a customer get to their own request on the status page? (owner: the requester)
- What does Priya check in the message texts, beyond sign-off? (owner: the requester)
- What do the refund questions cost in money and time today? (owner: the requester)
- Who measures the 40 percent drop in tickets, and from what starting count? (owner: to be named)
- Who runs the customer test of the status page? (owner: to be named)
