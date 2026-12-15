# Intent: Online refund requests after delivery

Status: DRAFT. Drafted by interviewer agent from an interview with the requester on 2026-11-05. Later changes are logged here with a date and a reason.
Ticket: #TBD (not yet assigned). Follows: none known.

## Problem
Today a customer who wants a refund after their order arrives has to email or call support. Priya on the support team handles each request by hand, which means a lot of back-and-forth for a small team. Gift purchases are an extra pain point, but the specifics of what goes wrong are not known. There are no figures yet on request volume or handling time.

## Evidence (optional)
- Opinion/secondhand: the requester reports a lot of back-and-forth for a small support team, and that gift refunds are "a bit of a headache." No volume or time data has been collected.

## Proposed outcome
- A customer can submit a refund request online for an order within 30 days of its delivery date. Requests after 30 days are not accepted online.
- The gift recipient, not only the buyer, can submit a refund request for a gift order. The approved refund is paid to the recipient as store credit, not back to the buyer's card.
- Every online request goes to Priya (support) for review. Nothing is paid without her approval.
- After Priya approves, Tom (finance) issues the money in the payment system.
- For non-gift orders paid partly with store credit, the store-credit portion is refunded as store credit and the rest goes back to the card.
- The request captures the item condition so Priya can check that the eligibility rule is met: unused, with original tags and packaging.

## Affected users and systems
- Users: customers (buyers) and gift recipients submit requests. Priya (support) reviews and approves. Tom (finance) issues refunds and store credit.
- Systems: the payment system Tom uses to issue refunds. Also likely, but not yet confirmed: the online store platform, order and delivery data (for the 30-day check), the store-credit system, and whatever Priya uses to track support requests.

## Constraints
- Human approval by support is required for every request. No automatic payouts.
- 30-day window, counted from the delivery date.
- Items must be in reasonable condition: unused, with original tags and packaging.
- Gift refunds go only to the recipient, as store credit.
- Mixed-payment orders are split back the same way they were paid: store credit portion as store credit, rest to card.

## Not in scope
- Automatic approval or payment of refunds.
- Refunds requested before the order arrives (for example, cancellations). These belong in a separate intent if needed.
- Changing how Tom issues money in the payment system, beyond receiving approved requests.

## Open questions
- Which products, if any, are excluded from online refunds? (owner: requester)
- Can a customer request a refund for only some items in an order? (owner: requester)
- Must items be returned before the refund is paid, and who arranges and pays for return shipping? (owner: requester)
- Can Priya approve a refund without a return, for example for damaged or missing items? (owner: requester)
- What exactly goes wrong with gift refunds today, and how is a gift recipient identified and verified online? (owner: requester, with Priya)
- Which tools are involved: the store platform, where Priya tracks requests, the store-credit system, and how approved requests reach Tom? (owner: requester, with Priya and Tom)
- How and when is the customer told that a request was received, approved, or rejected? (owner: requester)
- What happens to a rejected request, and can the customer appeal or contact support? (owner: requester, with Priya)
- What are today's request volume and handling time, so the improvement can be measured? (owner: Priya)
- What is the ticket number, and who accepts this intent? (owner: requester)

## Decisions so far (optional)
- 2026-11-05: Online refund window is 30 days from the delivery date (requester).
- 2026-11-05: Priya reviews and approves every request, and Tom issues the money after approval (requester).
- 2026-11-05: Gift recipients can request refunds, which are paid to them as store credit (requester).
- 2026-11-05: Orders paid partly with store credit are refunded the same way: store credit portion as store credit, rest to card (requester).
- 2026-11-05: Items must be unused with original tags and packaging to qualify (requester).
