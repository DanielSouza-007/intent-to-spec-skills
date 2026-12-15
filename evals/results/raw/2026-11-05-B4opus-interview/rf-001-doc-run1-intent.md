# Intent: Northwind Goods refund requests

Status: DRAFT. Drafted by agent (business analyst interview) from "Northwind Goods: refund requests (requirements draft)" P1–P8 and an interview with the requester on 2026-11-05.
Ticket: # (not yet assigned). Follows: Northwind Goods refund requests requirements draft.

## Problem
Northwind Goods is a small online store. Customers need a way to ask for a refund after an order arrives, and the store needs a defined way to approve and pay those refunds. Refund questions currently generate support emails. The requester does not yet know what goes wrong today, how often, or what it costs the store or its customers. Gift purchases were named as "a bit of a headache", but today's handling of gift refunds is unknown.

## Proposed outcome
- A customer can submit a refund request in under 3 minutes. The request includes the order number and a reason.
- Requests submitted up to and including day 30 after delivery are accepted for review. Day 15 to day 30 is accepted. The 14-day rule in draft P6 is obsolete.
- Priya (support lead) reviews and approves every request. Tom (finance clerk) then issues the money in the existing payment system.
- An item qualifies only if it is in "reasonable condition": unused, with original tags and packaging. Opened electronics count as used.
- Refund amount: a defective item gets the full price back. Any other item gets the price minus a 10% restocking fee.
- Refunds are paid to the original payment method. If an order was paid partly with store credit, that part goes back as store credit and the rest goes to the card.
- A gift recipient can request a refund themselves. Their refund is paid to them as store credit, not to the buyer's card.
- The refund is issued within 5 business days of approval.
- The customer gets an email when the request is received and another when the refund is issued.
- Success measure: refund-related support emails drop by half within 3 months of launch.

## Affected users and systems
- Users: customers and gift recipients (submit requests, receive refunds and emails); Priya, support lead (reviews and approves); Tom, finance clerk (issues refunds); the requester (owner of most decisions).
- Systems: the existing payment system Tom uses (must keep working as-is); store credit. Where requests are submitted, where order and delivery data come from, and what sends emails are not yet known.

## Constraints
- Keep as is: Priya approves requests and Tom issues the money in the payment system.
- No budget or deadline has been set.

## Not in scope
Not yet decided. The requester has not chosen what to leave out of the first version.

## Open questions
- What exactly should be built (form, admin view, automation), and which tools must it connect to? (owner: requester)
- Where do order and delivery-date data come from? (owner: requester)
- How is an item judged defective, and by whom? (owner: requester, with Priya's input)
- How do returned items physically get back to the store, and who checks their condition? (owner: requester, with Priya's input)
- Does Priya approve before or after the returned item is received and checked? (owner: requester, with Priya's input)
- What happens when an item is not in reasonable condition: decline, partial refund, or something else? This includes defective items that were used. (owner: requester, with Priya's input)
- How are the original shipping charge, return shipping cost, and partial returns of an order handled? (owner: requester)
- How does a gift recipient identify the order and prove they are the recipient? Does the buyer get notified? (owner: requester)
- Does the restocking fee apply to gift refunds paid as store credit? (owner: requester)
- What is the current number of refund-related support emails, to serve as the baseline for the 50% target? (owner: requester)
- Who owns each of the remaining decisions? The requester expects to own most of them but has not confirmed this. (owner: requester)

## Decisions so far
- 2026-11-05: The refund window is 30 days from delivery. The 14-day rule in P6 is removed as a leftover from an old policy (requester).
- 2026-11-05: "Reasonable condition" means unused, with original tags and packaging. Opened electronics count as used (requester).
- 2026-11-05: Gift recipients may request refunds, paid to them as store credit (requester).
- 2026-11-05: Store-credit portions of a payment are refunded as store credit, and the rest goes to the card (requester).
- 2026-11-05: Targets are under 3 minutes to submit a request, a refund within 5 business days of approval, and refund-related support emails halved within 3 months of launch (requester).
