# Intent: Northwind Goods refund requests

Status: DRAFT. Drafted by the intent interviewer from "Northwind Goods: refund requests (requirements draft)" and a 10-question interview.
Not covered: evidence and assumptions, limits, scope boundaries, owner of this intent, who checks the success measures and when.
Ticket: not given.

## Problem
Not described yet. The author does not know what goes wrong today with refunds and has not described it in detail (see Open questions). The draft describes how a customer of Northwind Goods, a small online store, asks for a refund after an order arrives.

## Proposed outcome
- A customer can request a refund within 30 days of delivery. Requests received more than 30 days after delivery are declined.
- A request includes the order number and a reason.
- Priya, the support lead, approves every refund request. Tom, the finance clerk, then issues the money in the payment system.
- Items must be returned in reasonable condition. Reasonable condition means unused, with original tags and packaging. Opened electronics count as used.
- A defective item is refunded at full price. Any other item is refunded at the price minus a 10 percent restocking fee.
- A refund is paid to the original payment method, except for gift purchases.
- For a gift purchase, the person who got the gift, not the buyer, can request the refund. It is paid to them as store credit, not to the buyer's card.
- The customer receives an email when the request is received, and another when the refund is issued.
- A customer can submit a request in under 3 minutes.
- The refund is issued within 5 business days of approval.

## Affected users and systems
- Users: customers who request refunds; gift recipients who request refunds and receive store credit; Priya (support lead), who approves requests; Tom (finance clerk), who issues the money.
- Systems: the payment system Tom uses to issue refunds; customer email; store credit. The source of the delivery date is not decided.

## Constraints
None stated.

## Not in scope
None stated.

## Open questions
- What goes wrong today when a customer asks for a refund, for whom, and what does it cost? (owner: the requirements author)
- Who judges whether a returned item is in reasonable condition, and how is it decided whether an item is defective? (owner: the requirements author)
- What happens when Priya does not approve a request? (owner: the requirements author)
- Where does the delivery date for an order come from? (owner: the requirements author)
- When does the returned item come back, relative to Priya's approval and Tom issuing the money? (owner: the requirements author)
- How does Northwind Goods tell that a request is for a gift purchase? (owner: the requirements author)
- Who checks the 3-minute and 5-business-day measures, and when? (owner: the requirements author)
- Who owns this intent? (owner: to be named)

## Decisions so far
- 2026-11-06: The refund request limit is 30 days from delivery. The 14 days in P6 is left over from an old policy and is wrong (the requirements author).
- 2026-11-06: Gift refunds go to the gift recipient as store credit. This replaces P7 for gift purchases (the requirements author).
