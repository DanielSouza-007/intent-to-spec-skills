# Intent: Customer refund requests

Status: DRAFT. Drafted by an agent from the Northwind Goods refund requests requirements draft (P1-P8). Later changes are logged here with a date and a reason.
Ticket: #unknown. Follows: none.

<!--
Template v0 (ticket #26). Sections follow the playbook's Stage 1 intent: problem, proposed outcome,
affected users and systems, constraints, open questions. Status, ticket, not in scope, decisions and
evidence are this project's additions. Keep the whole file to about one page.
-->

## Problem
Northwind Goods is a small online store. It has no defined way for a customer to ask for a refund after an order arrives. Customers need a clear route to a refund. The store needs fixed rules for who qualifies and how much they get back. Without them, each refund is handled by guesswork.

## Evidence
Secondhand. The only source is a requirements draft written by the store. It has no data on refund volume, complaints, or current handling. The draft also contradicts itself on the deadline (see Open questions).

## Proposed outcome
- A customer can submit a refund request that includes an order number and a reason.
- A request made within the allowed window after delivery is accepted for processing. A request made after the window is declined.
- A defective item is refunded at the full price.
- Any other item is refunded at the price minus a 10 percent restocking fee.
- The refund is paid to the original payment method.
- The customer gets an email when the request is received and another when the refund is issued.
- The process feels simple and fast. This is not yet testable (see Open questions).

## Affected users and systems
- Users: customers who give the order number and reason. Store staff who process or review requests (assumed, not stated in the draft).
- Systems: the order records, the payment provider, and the email sending. Names and details are not given in the draft.

## Constraints
- Everything runs free. No paid services.
- Refunds go only to the original payment method.
- Items must be returned in reasonable condition.
- Stack, if code is needed: Python for the back end, TypeScript and Vue for the front end.

## Not in scope
- Exchanges, store credit, and partial refunds other than the restocking fee. The draft does not mention them.
- Return shipping, labels, and who pays for them. Not in the draft. Needs a later intent if wanted.
- Changes to the order, payment, or email systems beyond what refunds need.

## Open questions
- The deadline is 30 days in P2 and 14 days in P6. Which is correct? (owner: store owner)
- Does "within 30 days of delivery" count from the delivery date or the date the carrier marks delivered? (owner: store owner)
- P3 says a request is "processed" and the customer gets money back. Is every valid request approved automatically, or does a person review it? (owner: store owner)
- What counts as "reasonable condition"? Who checks it, and when: before or after the refund? (owner: store owner)
- What counts as "defective"? Who decides, and is proof needed, such as a photo? (owner: store owner)
- Is the 10 percent fee taken from the item price only, or also from shipping and tax? Is shipping refunded? (owner: store owner)
- What does "simple and fast" mean in measurable terms, for example a target time from request to refund? (owner: store owner)
- What happens if the original payment method is closed or expired? (owner: store owner)
- Does a request for several items in one order get one reason or one per item? (owner: store owner)
- Which payment provider and email service are in use, and can they be used at no cost? (owner: store owner)
- Ticket number and who accepts this intent. (owner: store owner)

## Decisions so far
- None.
