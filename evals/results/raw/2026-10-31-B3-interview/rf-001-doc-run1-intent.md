# Intent: Refund requests

Status: DRAFT. Drafted by interviewer agent from the Northwind Goods refund requirements draft (P1-P8) and a 4-question interview, 2026-10-31. Later changes are logged here with a date and a reason.
Ticket: unknown (see Open questions). Follows: none.

## Problem
Northwind Goods is a small online store. Customers can ask for a refund after an order arrives. Today a customer asks, Priya (support lead) approves each request, and Tom (finance clerk) issues the money in the payment system.

The requester could not say what goes wrong with this process today, for whom, or what it costs. The problem is not yet defined. This intent cannot be accepted until it is.

## Evidence
None given. The only source is the requirements draft and the requester's answers. There is no data on volume, delays, errors or complaints.

## Proposed outcome
The requester has not decided what to build (a request form, a staff review screen, both, or something else). They have also not decided whether the process changes or is only put into a system as it works now. So no build outcome can be set yet.

These rules are stated and settled. Any solution must meet them:
- A customer can request a refund within 30 days of delivery. The request includes the order number and a reason.
- Requests made after 30 days are declined.
- Priya approves every request. Tom then issues the money.
- A defective item is refunded at full price. Any other item is refunded at price minus a 10 percent restocking fee.
- The refund goes to the original payment method.
- The customer gets one email when the request is received and one when the refund is issued.

## Affected users and systems
- Users: customers (give the request, receive the refund and emails), Priya (approves), Tom (issues payment).
- Systems: the payment system Tom uses today. Other systems are unknown.

## Constraints
- Everything must run free of charge.
- Items must be returned in reasonable condition. The meaning of this is not defined.
- P5 asks for a refund experience that feels "simple and fast". This is not measurable as written.

## Not in scope
Nothing has been excluded yet. Gift purchases were raised and not explained, so they are neither in nor out. See Open questions.

## Open questions
- What goes wrong today with refunds, and what does it cost? (owner: requester)
- What is being built: request form, staff review screen, both, or other? (owner: requester)
- Does the process change, or is the current process only put into a system? If it changes, what is the one change that matters most? (owner: requester)
- What is the rule for gift purchases? Who is the customer, and who gets the refund? (owner: requester)
- What does "reasonable condition" mean, and who judges it? (owner: requester, with Priya)
- Who decides that an item is defective, and on what proof? (owner: requester, with Priya)
- What does "simple and fast" mean in numbers, for example days from request to refund? (owner: requester)
- What is the ticket number, and who accepts this intent? (owner: requester)

## Decisions so far
- 2026-10-31: The 30-day window in P2 is correct. The 14-day rule in P6 is left over from an old policy and is dropped (requester).
- 2026-10-31: Priya approves every request and Tom issues the money. This is the current process as stated (requester).
