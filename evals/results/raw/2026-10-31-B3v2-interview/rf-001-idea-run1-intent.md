# Intent: Online refund requests

Status: DRAFT. Drafted by an AI agent from an interview with the requester, 2026-10-31. Later changes are logged here with a date and a reason.
Ticket: #unknown (see Open questions). Follows: none.

## Problem
Customers who want a refund after their order arrives must email support. Priya, the support lead, approves every request by hand. The cost of this is not measured. No one has pulled the request volume, handling time or complaint data.

## Evidence
- Customers must email support today. Source: requester, secondhand, not checked against records.
- Volume, handling cost and complaint counts: none available yet.
- Gift purchases cause extra handling work. Source: requester, no detail given.

## Proposed outcome
- A customer can request a refund online, without email, for an order that has been delivered.
- A request is accepted only within 30 days of delivery.
- A normal refund goes back to the original card. Any part paid with store credit goes back as store credit.
- Priya can see and decide each request. Every request still needs her approval in the first version unless the open question on auto-approval is settled otherwise.
- If gifts are in scope: the gift recipient can request the refund, and it is paid as store credit to the recipient, not to the buyer's card.

## Affected users and systems
- Users: customers (and gift recipients, if in scope) submit requests. Priya (support lead) approves them.
- Systems: the order and delivery records, the payment and card refund flow, the store credit balance, and the support email process it replaces. Exact systems are not yet named.

## Constraints
- 30 days from delivery is the request window.
- Refund destination follows the payment split: card first, store credit for the credit-paid part.
- Gift refunds, if included, go only to the recipient as store credit.
- Everything must run free. No paid services.

## Not in scope
- Anything not about refunds after delivery, such as returns shipping or exchanges. These are not discussed and are not covered here.
- Gift refunds: not decided. Treated as out of scope until the requester decides.
- Automatic approval: not decided. Treated as out of scope until the requester decides.

## Open questions
- Are gift purchases part of the first version? (owner: requester)
- Should any requests be approved automatically, or does Priya approve all of them? (owner: requester)
- Which items are not refundable, such as final sale or digital goods? (owner: requester)
- What are the current refund request volume, handling time and complaint counts? (owner: requester)
- What is the ticket number? (owner: requester)
- Who is the named approver of this intent? (owner: requester)

## Decisions so far
- 2026-10-31: Request window is 30 days from delivery (requester).
- 2026-10-31: Normal refunds go to the original card; the store-credit part returns as store credit (requester).
- 2026-10-31: Gift refunds, if built, go to the recipient as store credit (requester).
- 2026-10-31: Priya approves every request today (requester).
