# Intent: Online refund request after delivery

Status: DRAFT. Drafted by agent from a one-sentence request: "We want customers to be able to ask for a refund online after their order arrives." Later changes are logged here with a date and a reason.
Ticket: #unknown. Follows: none known.

## Problem
Customers cannot ask for a refund online after their order arrives. The current way to ask is not stated. It may be email, phone or none. The cost to customers and to the business is not known.

## Evidence
Secondhand. One sentence from the requester. No data on refund volume, current channel, support load or lost sales.

## Proposed outcome
- A customer with a delivered order can start a refund request online.
- The request is recorded and linked to the order.
- The customer sees that the request was received and what happens next.
- Staff can see the request and act on it.

## Affected users and systems
- Users: customers who have received an order (input and result). Staff who review refunds (use the result). Their roles are not confirmed.
- Systems: the order system, the customer-facing site or account area, and the payment provider. None of these are confirmed. Possibly email notifications.

## Constraints
- Cost: everything must run free.
- Requests are only possible after the order is marked as arrived. How "arrived" is detected is unknown.
- Refund and payment data is sensitive. Handling rules are not yet known.
- Refund policy (time window, reasons, partial refunds, returns) is not defined here.
- No deadline given.

## Not in scope
- Issuing the refund money automatically. Unless confirmed, this intent covers asking and recording only.
- Changes to the refund policy itself.
- Refunds before delivery and order cancellation.
- Return shipping and stock handling.

## Open questions
- Does "refund" mean money back only, or also returns and exchanges? (owner: requester)
- How do customers ask today, and how many requests are there? (owner: requester)
- What is the refund policy: time window, allowed reasons, partial refunds? (owner: business owner)
- Does the request trigger a payment-provider refund, or does staff do that by hand? (owner: requester)
- How does the system know an order has arrived? (settled in the plan review)
- Who reviews requests, and how do they get notified? (owner: requester)
- Do guests without accounts need access, or only logged-in customers? (owner: requester)
- Which ticket number and which existing intents does this follow? (owner: requester)

## Decisions so far
None.
