# Intent: Northwind Goods refund requests

Status: DRAFT. Drafted by the intent interviewer from "Northwind Goods: refund requests (requirements draft)" and a 10-question interview.
Not covered: limits, boundaries (not in scope), owner of the intent, assumptions, who checks the success measures and when.
Ticket: not given.

## Problem
Northwind Goods is a small online store. This intent describes how a customer asks for a refund after an order arrives. What goes wrong today with refunds is not known. The author has not written it down or tracked it.

## Proposed outcome
- A customer can request a refund within 30 days of delivery.
- A request must include the order number and a reason.
- For a gift purchase, the gift recipient requests the refund, not the buyer. The refund is paid as store credit to the recipient, not to the buyer's card.
- Items must be returned in reasonable condition. Reasonable condition means unused, with the original tags and packaging. Opened electronics count as used.
- A defective item is refunded at full price.
- Any other item is refunded at the price minus a 10 percent restocking fee.
- Refunds are paid to the original payment method (see the gift rule above and the open question on it).
- The customer gets an email when the request is received, and another when the refund is issued.
- A customer can submit a request in under 3 minutes.
- The refund is issued within 5 business days of approval.

## Affected users and systems
- Users: the customer, or the gift recipient for a gift purchase, submits the request. Priya, support lead, approves every refund request. Tom, finance clerk, issues the money in the payment system.
- Systems: the payment system (used by Tom). Email to the customer. The source of the delivery date is not decided.

## Constraints
None stated beyond the rules in Proposed outcome.

## Not in scope
Not stated in the draft or the interview.

## Open questions
- What goes wrong today with refunds, and what does it cost? (owner: draft author)
- What happens to a request when the returned item is not in reasonable condition? (owner: draft author)
- Who inspects the returned item and decides whether it is defective or in reasonable condition? (owner: draft author)
- Where does the delivery date for an order come from? (owner: draft author)
- When does the item come back, relative to Priya's approval and Tom issuing the money? (owner: draft author)
- The gift rule (store credit to the recipient) conflicts with P7 (original payment method). How does P7 apply to gift purchases? (owner: draft author)
- An opened defective electronic item: is it refunded in full as defective, or treated as used? (owner: draft author)
- Who checks the 3-minute and 5-business-day measures, and when? (owner: draft author)
- What is out of scope for this intent? (owner: draft author)
- Who owns this intent and accepts it? (owner: to be named)

## Decisions so far
- 2026-11-06: The refund limit is 30 days from delivery. The 14 days in P6 is from an old policy and is wrong (draft author).
