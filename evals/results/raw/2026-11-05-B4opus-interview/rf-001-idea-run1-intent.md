# Intent: Online refund requests after delivery

Status: DRAFT. Drafted by the interviewing agent (business analyst) from the requester's input and a 10-question interview on 2026-11-05.
Ticket: # (not yet assigned). Follows: none known.

## Problem
Today, a customer who has received their order and wants a refund must contact the support team to ask. The requester wants customers to be able to request the refund online instead. The requester could not say in more detail how the current process works or where it breaks down. Gift purchases were described as "a bit of a headache", but the requester could not say what makes them difficult.

## Evidence (optional)
- Opinion (requester): refund requests through support are the part that should move online. No data was given on volume, handling time or cost.
- The number of refund-related support emails today, and where it is tracked, is unknown. The requester will find this out before launch.

## Proposed outcome
- A customer can submit a refund request online for an order that has been delivered.
- A request is only allowed within 30 days of delivery.
- A request is only allowed for items that are unused, with original tags and packaging. Opened electronics count as used.
- Priya (support lead) approves or rejects every request. No request is approved automatically.
- After Priya approves, Tom (finance clerk) issues the refund in the payment system.
- If the order was partly paid with store credit, that part is refunded as store credit and the rest goes back to the card.
- A gift recipient can submit a refund request, and the refund is paid to the recipient as store credit, not to the buyer's card.
- Success measure: refund-related support emails drop by half within 3 months of launch, compared with a baseline measured before launch.

## Affected users and systems
- Users: customers who received an order, including gift recipients (submit requests); Priya, support lead (approves every request); Tom, finance clerk (issues refunds); support team (currently handles refund requests by contact).
- Systems: the payment system (Tom issues refunds there); store credit; the place where order details (delivery date, items, payment method) are kept, which is unknown; the place where customers would submit requests, which is undecided; wherever support emails are counted, which is unknown.

## Constraints
- 30-day window from delivery.
- Items must be unused with original tags and packaging; opened electronics are not eligible.
- Every request needs Priya's approval; nothing is automatic.
- Refunds are issued by Tom in the payment system.
- Store-credit portions go back as store credit; gift-recipient refunds are store credit only.
- A baseline of refund-related support emails must exist before launch so the 50% drop can be measured.

## Not in scope
Not yet decided. The requester has not chosen what the first version leaves out (for example exchanges or refunds for only some items in an order).

## Open questions
No owners have been assigned; the requester will decide who to ask. Until then each question is owned by the requester.
- Where do customers make the request (website, account area, email link, other)? (owner: requester, to assign)
- Must the item be shipped back and inspected before the refund is issued? (owner: requester, to assign)
- Who pays for return shipping? (owner: requester, to assign)
- Where are order details (delivery date, items, payment method) kept today? (owner: requester, to assign)
- How many refund-related support emails arrive today, and where is that tracked? (owner: requester, to find out before launch)
- What does the first version leave out? (owner: requester)
- What is the customer told after submitting, and when (confirmation, expected decision time)? (owner: requester, to assign)
- How long may Priya take to decide, and what happens or what is the customer told if she rejects a request? (owner: requester, to assign)
- What makes gift purchases difficult today, and does the online flow need to handle anything beyond "recipient may request, paid as store credit"? (owner: requester, to assign)
- How does the system confirm that the person requesting is the gift recipient or the buyer? (owner: requester, to assign)
- Who covers requests when Priya or Tom is unavailable? (owner: requester, to assign)

## Decisions so far (optional)
- 2026-11-05: Refund window is 30 days from delivery; items must be unused with original tags and packaging, opened electronics count as used (requester).
- 2026-11-05: Priya approves every request; no automatic approvals (requester).
- 2026-11-05: Tom issues refunds in the payment system; store-credit portions return as store credit, the rest to the card (requester).
- 2026-11-05: Gift recipients may request refunds, paid to them as store credit (requester).
- 2026-11-05: Success is a 50% drop in refund-related support emails within 3 months of launch (requester).
