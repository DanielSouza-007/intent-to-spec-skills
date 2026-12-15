# Intent: Northwind Goods refund requests

Status: DRAFT. Drafted by the intent interviewer from the Northwind Goods refund requests requirements draft and a 10-question interview.
Not covered: limits (cost, time, frozen items), boundaries (not in scope), evidence for the rules.
Ticket: to be named. Follows: none given.

## Problem
Northwind Goods is a small online store. A customer needs a way to ask for a refund after an order arrives. What goes wrong today, and what it costs the store or customers, is not known. The person has not worked it out and has no numbers.

## Proposed outcome
- A customer can request a refund within 30 days of delivery. The request includes the order number and a reason. (The 14-day rule in the draft's P6 is wrong and is dropped.)
- Items must be returned unused, with original tags and packaging. Opened electronics count as used.
- A defective item gets the full price back. Any other item gets the price back minus a 10 percent restocking fee.
- Priya (support lead) approves every request. Tom (finance clerk) then issues the money in the payment system.
- Refunds are paid to the original payment method, except gift purchases (see below).
- Gift purchases: the gift recipient can request the refund. It is paid as store credit to the recipient, not to the buyer's card.
- The customer gets an email when the request is received and another when the refund is issued.
- Success measure: a customer can submit a request in under 3 minutes. The refund is issued within 5 business days of approval.

## Affected users and systems
- Users: customers (including gift recipients) submit requests. Priya approves. Tom issues the refund.
- Systems: the payment system (Tom issues refunds there). Email for notifications. Where requests are submitted and where they go is not known.

## Constraints
None stated beyond the rules above.

## Not in scope
Not stated.

## Open questions
- Who checks the 3-minute and 5-business-day measures, and when? (owner: to be named)
- How is an item judged defective, and who decides? (owner: the person who wrote the draft)
- What are the steps between the customer sending the item back and Tom issuing the refund, such as who receives the package and who checks the item? (owner: the person who wrote the draft)
- Where does a customer submit a request, and where does it go after that? (owner: the person who wrote the draft)
- What happens to a request when Priya does not approve it? (owner: the person who wrote the draft)
- Does the 10 percent restocking fee apply to gift refunds? Who gets the emails for a gift purchase? The person said gift purchases are "a bit of a headache" and gave only the store credit rule. (owner: the person who wrote the draft)
- What goes wrong today with refund requests, and what does it cost? (owner: the person who wrote the draft)

## Decisions so far
- 2026-11-03: The request window is 30 days from delivery. P6 (14 days) is an old policy and wrong (the person).
