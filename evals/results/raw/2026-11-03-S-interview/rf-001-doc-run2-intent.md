# Intent: Northwind Goods refund requests

Status: DRAFT. Drafted by the intent interviewer from the Northwind Goods refund requests requirements draft and a 9-question interview.
Not covered: what goes wrong today and what it costs, evidence, limits (cost, time, legal), and boundaries.
Ticket: not given. Follows: none given.

## Problem
Northwind Goods is a small online store. A customer needs a way to ask for a refund after an order arrives. What goes wrong today, and what it costs, is unknown (see Open questions).

## Proposed outcome
- A customer can request a refund within 30 days of delivery. The request includes the order number and a reason.
- Items must be returned unused, with the original tags and packaging. Opened electronics count as used.
- A defective item gets the full price back. Any other item gets the price back minus a 10 percent restocking fee.
- Refunds are paid to the original payment method. For a gift purchase, the gift recipient can request the refund, and it is paid as store credit to the recipient, not to the buyer's card.
- Priya approves every request. Tom then issues the money in the payment system.
- The customer gets an email when the request is received and another when the refund is issued.
- Success measures (the person's words: the experience must feel "simple and fast"):
  - A customer can submit a request in under 3 minutes.
  - The refund is issued within 5 business days of approval.
  - Refund-related support emails drop by half within 3 months of launch.

## Affected users and systems
- Users: customers who request refunds. Gift recipients, who can request refunds on gift purchases. Priya (support lead), who approves. Tom (finance clerk), who issues the money.
- Systems: the payment system where Tom issues refunds. An email notification step. Other systems were not named.

## Constraints
- The 30-day window counts from delivery.
- No other limits (cost, time, legal) were stated.

## Not in scope
Not stated by the person.

## Open questions
- What goes wrong today when a customer asks for a refund, and what does it cost? (owner: to be named)
- How is an item judged to be defective, by whom, and what counts as proof? (owner: to be named)
- Where does the return of the item fit relative to Priya's approval and Tom issuing the money? (owner: to be named)
- What does Priya check before she approves or declines a request? (owner: to be named)
- Who checks the success measures, and when? (owner: to be named)
- What is not in scope for this intent? (owner: to be named)

## Decisions so far
- 2026-11-03: The refund window is 30 days from delivery. The 14-day rule in P6 is left over from an old policy and is wrong (the person).
