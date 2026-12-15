# Intent: Northwind Goods refund requests

Status: DRAFT. Drafted by interview agent from the requester's "Northwind Goods: refund requests (requirements draft)" and a follow-up interview on 2026-11-05. Later changes are logged here with a date and a reason.
Ticket: #TBD (not yet assigned). Follows: "Northwind Goods: refund requests (requirements draft)".

## Problem
Northwind Goods, a small online store, has no clearly defined way for a customer to ask for a refund after an order arrives. Refunds generate support email traffic that Northwind wants to reduce. The written policy also contradicts itself: P2 allows 30 days, but P6 declines requests after 14 days. Gift purchases make this harder, because the recipient, not the buyer, may want the refund. What specifically goes wrong today (slow, lost or inconsistent requests) has not been described.

## Evidence (optional)
- Refund-related support emails are a recognised burden. Strength: opinion. No counts are available.
- The 14-day rule in P6 is left over from an old policy. Strength: verified by the requester.
- No data exists yet on the number of refund requests per month.

## Proposed outcome
- A customer, or a gift recipient, can submit a refund request in under 3 minutes. The request includes the order number and a reason.
- Requests are accepted for 30 days from delivery for every item. Requests after 30 days are declined.
- Every request is reviewed and approved or declined by Priya (support lead).
- After approval, Tom (finance) issues the refund within 5 business days.
- Defective items are refunded at full price. Other items are refunded at the price minus a 10% restocking fee.
- Non-gift refunds go to the original payment method. Gift refunds go to the recipient as store credit.
- The customer gets an email when the request is received and another when the refund is issued.
- Refund-related support emails drop by half within 3 months of launch, measured against a pre-launch baseline.

## Affected users and systems
- Users: customers and gift recipients submit requests. Priya approves or declines them. Tom issues the money or store credit.
- Systems: Northwind's payment system (refunds to the original method), the store credit system, the email used for customer notifications, and the submission channel (not yet decided). Technical details of these systems are unknown.

## Constraints
- Refund window: 30 days from delivery, for all items.
- Every request needs human approval by Priya before any money moves.
- Refund issued within 5 business days of approval.
- Restocking fee: 10% for non-defective items. 0% for defective items.
- Items must be returned in "reasonable condition".

## Not in scope
- Exchanges and replacements (not mentioned. Raise a separate intent if needed).
- Refunds before delivery or order cancellations.
- Changes to how Tom's payment system or the store credit system work internally.

## Open questions
- Must the customer ship the item back, and must it be inspected before the refund is issued? (owner: requester)
- Where do customers submit requests: web form, email or order account? (owner: requester)
- What counts as "reasonable condition", and who decides whether an item is defective? (owner: requester, with Priya)
- Does the 10% restocking fee apply to gift refunds paid as store credit? (owner: requester)
- How does a gift recipient prove the order was a gift to them, without the buyer's account? (owner: requester)
- What is the current baseline of refund-related support emails, and how is it counted? (owner: requester, with Priya)
- Who covers approvals and refund issuing when Priya or Tom is unavailable? (owner: requester)
- Ticket number for this intent. (owner: requester)

## Decisions so far (optional)
- 2026-11-05: The refund window is 30 days from delivery for every item. P6's 14-day rule is obsolete and removed (requester).
- 2026-11-05: Gift recipients may request refunds, paid as store credit to the recipient (requester).
- 2026-11-05: Priya approves every request. Tom issues refunds after approval (requester).
- 2026-11-05: "Fast" means submission in under 3 minutes and refund within 5 business days of approval (requester).
