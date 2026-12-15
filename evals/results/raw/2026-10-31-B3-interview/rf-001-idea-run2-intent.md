# Intent: Online refund requests after delivery

Status: DRAFT. Drafted by Claude from the requester's input and a 5-question interview, 2026-10-31. Later changes are logged here with a date and a reason.
Ticket: #unknown (to be assigned). Follows: none known.

## Problem
Customers ask for refunds by emailing support. The requester reports a high volume of refund-related emails and wants them handled online instead. The exact steps of today's process are not mapped, and it is not known where the process breaks down. Gift purchases add extra difficulty. The cost of the problem is not measured.

## Evidence
- Refund-related support emails are described as "a lot" (secondhand, from the requester, no counts pulled).
- Gift purchases are described as "a bit of a headache" (secondhand, no detail).
- No ticket counts, refund volumes or handling times have been checked.

## Proposed outcome
- A customer can submit a refund request online after their order is delivered, without emailing support.
- The request is checked against the refund rules: within 30 days of delivery, and the item is unused with original tags and packaging. Opened electronics count as used.
- For a gift order, the recipient can submit the request, and any refund is paid to the recipient as store credit, not to the buyer's card.
- Priya (support lead) can see each request and its status. Tom (finance clerk) can see which approved requests need payment.
- The customer can see the status of their request.

## Affected users and systems
- Users: customers and gift recipients submit requests. Priya approves. Tom issues the money.
- Systems: the online store and order data (delivery date, gift flag), the support email inbox, and the payment system where Tom issues refunds. Exact systems and any store-credit mechanism are not yet confirmed.

## Constraints
- 30-day window from delivery.
- Item condition rules as above.
- Gift refunds go to the recipient as store credit only.
- Everything runs free. No paid services.
- Refund policy may not be written in one place. The rules above come from the requester.

## Not in scope
- Changing the refund policy itself.
- Refunds before the order arrives (cancellations).
- Automating the payout in the payment system, unless decided otherwise (owner: requester).

## Open questions
- Should online requests still be approved by Priya, or auto-approved when they meet the rules? (owner: requester)
- Where does today's process break down, and how many refund emails arrive per week? (owner: requester, pull the ticket counts)
- Is the refund policy written down anywhere? Which text is authoritative? (owner: requester)
- Where do refunds for non-gift orders go: original payment method or store credit? (owner: requester)
- How is store credit issued today, and does the store support it? (owner: Tom)
- How is "unused, original tags and packaging" checked without seeing the item: customer statement, photos, or return inspection? (owner: Priya)
- Can a buyer also request a refund on a gift order, or only the recipient? (owner: requester)
- Who is the intent's accepter, and what is the ticket number? (owner: requester)

## Decisions so far
- 2026-10-31: Gift refunds can be requested by the recipient and are paid as store credit (requester).
- 2026-10-31: Refund window is 30 days from delivery, item must be unused with original tags and packaging (requester).
