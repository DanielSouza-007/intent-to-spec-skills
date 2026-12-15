# Intent: Customer refund requests

Status: DRAFT. Drafted by an interviewing agent from the Northwind Goods refund requirements draft (P1-P8) and a 4-question interview, 2026-10-31. Later changes are logged here with a date and a reason.
Ticket: #unknown. Follows: none known.

## Problem
Customers email Northwind Goods often to ask about refunds. The owner wants fewer of these emails. The cause is not stated. The draft does not say how refunds are requested or tracked today. Gift purchases are also a known pain point, but the owner gave no details on what goes wrong.

## Evidence
- Secondhand: the owner says refund emails are frequent. No count, time per request, or cost has been measured.
- Not verified: how the current process works.

## Proposed outcome
- A customer can request a refund up to 30 days after delivery. The request needs an order number and a reason.
- Every request is reviewed by Priya (support lead), who approves it. Tom (finance clerk) then issues the money in the payment system.
- Items must be returned in reasonable condition.
- A defective item gets the full price back. Any other item gets the price back minus a 10 percent restocking fee.
- Refunds go to the original payment method.
- A gift recipient who requests a refund gets store credit, not money to the buyer's card.
- The customer gets one email when the request is received and one when the refund is issued.
- Target: refund-related emails to support drop by 50 percent within 3 months of launch.

## Affected users and systems
- Users: customers and gift recipients (give input, get the refund). Priya (approves). Tom (issues payment).
- Systems: the online store order data, the payment system, the email sender. Store credit system: unknown.

## Constraints
- The refund window is 30 days from delivery. The 14-day rule in P6 is void.
- Refunds are not automatic. Two people are in the path.
- Cost and time limits: not stated.

## Not in scope
- Anything beyond refund requests after delivery (for example cancellations before shipping, exchanges). Not discussed.

## Open questions
- What is the ticket number? (owner: person)
- How many refund emails arrive per week today? The 50 percent target needs a baseline. (owner: person)
- How do customers request refunds today, and what do they ask in the emails? (owner: person)
- What does "reasonable condition" mean, and who decides? (owner: Priya)
- Who decides an item is defective, and on what proof? (owner: Priya)
- What happens when a request is declined? Is the customer told, and how? (owner: person)
- For gifts: how is the recipient identified, is the 10 percent fee applied, and does store credit expire? (owner: person)
- What does "simple and fast" (P5) mean in a measurable form, for example a maximum time to approval? (owner: person)
- Who bears return shipping cost? (owner: person)

## Decisions so far
- 2026-10-31: The deadline is 30 days. P6 (14 days) is a leftover from an old policy and is wrong (person).
- 2026-10-31: Staff review every request. Priya approves, Tom issues payment (person).
- 2026-10-31: Gift recipients ask for the refund and receive store credit (person).
