# Intent: Customer refund requests

Status: DRAFT. Drafted by an AI agent from the Northwind Goods requirements draft (P1-P8) and a 4-question interview on 2026-10-31. Later changes are logged here with a date and a reason.
Ticket: #unknown (see Open questions). Follows: none.

## Problem
Northwind Goods is a small online store. It has no agreed, written refund process for customers after an order arrives. The draft requirements conflicted on the deadline (30 days in P2, 14 days in P6), did not cover gift purchases, and did not say who decides and who pays. Without one clear process, customers get inconsistent answers and staff have no shared rules. The cost to the store is not stated.

## Evidence
- Secondhand: the owner's requirements draft and interview answers. No data on refund volume, complaints or errors was given.
- The 14-day rule in P6 is an old policy. The owner confirmed it is wrong.

## Proposed outcome
- A customer can request a refund within 30 days of delivery. The request needs an order number and a reason. Requests after 30 days are declined.
- A gift recipient can request a refund for a gift item. The refund is paid as store credit to the recipient, not to the buyer's card.
- A customer can submit a request in under 3 minutes.
- Every request is reviewed and approved by Priya (support lead). Tom (finance clerk) then issues the money in the payment system.
- A refund is issued within 5 business days of approval.
- Amounts: a defective item gets the full price back. Any other item gets the price back minus a 10 percent restocking fee. Items must be returned in reasonable condition.
- Non-gift refunds are paid to the original payment method.
- The customer gets an email when the request is received and another when the refund is issued.

## Affected users and systems
- Users: customers and gift recipients submit requests. Priya approves. Tom issues refunds.
- Systems: the online store order data, the payment system (used by Tom), email sending, and the store credit mechanism for gift refunds. The exact tools are not yet named.

## Constraints
- Everything must run free of charge.
- Refunds are issued by a person (Tom) in the existing payment system. This intent does not automate payment.
- The 30-day window counts from delivery.

## Not in scope
- Automatic approval or automatic payment of refunds.
- Any change to the old 14-day policy beyond removing it. It is declared wrong.
- Exchanges and partial order refunds, which were not discussed.

## Open questions
- What is the ticket number for this intent? (owner: the requester)
- What does "reasonable condition" mean in practice, and who judges it? (owner: Priya)
- On what basis does Priya decline a request, and what does the customer receive when declined? (owner: Priya)
- Does the 10 percent restocking fee apply to non-defective gift items refunded as store credit? (owner: the requester)
- How does a gift recipient prove the order? Do they know the order number, and which email gets the notifications? (owner: the requester)
- Who decides whether an item is defective, and what proof is needed? (owner: Priya)
- Is the 5 business days measured from Priya's approval to Tom issuing the money or credit? Is there a limit on how long approval takes? (owner: the requester)
- How are returned items sent back, and who pays shipping? (owner: the requester)
- Who accepts this intent? (owner: the requester)

## Decisions so far
- 2026-10-31: The deadline is 30 days. P6 (14 days) is removed as outdated (requester).
- 2026-10-31: Gift recipients can request refunds. Payment is store credit to the recipient (requester).
- 2026-10-31: Priya approves every request. Tom issues the money (requester).
- 2026-10-31: "Fast" means submission in under 3 minutes and issue within 5 business days of approval (requester).
