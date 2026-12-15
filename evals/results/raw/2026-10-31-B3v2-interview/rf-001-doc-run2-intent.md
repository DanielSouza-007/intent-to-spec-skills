# Intent: Customer refund requests

Status: DRAFT. Drafted by an interviewing agent from the Northwind Goods requirements draft (P1-P8) and a 5-question interview, 2026-10-31. Later changes are logged here with a date and a reason.
Ticket: not assigned. Follows: none.

## Problem
Northwind Goods has no single, consistent description of how a customer gets a refund after an order arrives. The draft contradicts itself on the time limit (30 days vs 14 days). It also says refunds go to the original payment method, which is wrong for gifts. The owner has not measured what goes wrong today or what it costs. The problem is stated as a need for clear rules, not as a measured failure.

## Evidence
None gathered. The owner said they have no written record and have not pulled numbers on slow payouts, lost requests, or cost. Strength: opinion only. The 14-day figure in P6 was confirmed by the owner as left over from an old policy.

## Proposed outcome
- A customer can request a refund up to 30 days after delivery. The request needs an order number and a reason.
- For a gift, the recipient (not the buyer) can request the refund.
- Every request is reviewed and approved by Priya (support lead). No request is paid without her approval.
- After approval, Tom (finance) issues the refund within 5 business days.
- A defective item gets the full price back. Any other item gets the price back minus a 10 percent restocking fee. Items must be returned in reasonable condition.
- Refunds for gifts are paid as store credit to the recipient. Other refunds are paid to the original payment method.
- The customer gets an email when the request is received and another when the refund is issued.
- Requests received after 30 days are declined.

## Affected users and systems
- Users: customers and gift recipients (submit requests, receive refunds). Priya (approves). Tom (issues payment).
- Systems: the store's order records, the refund request intake, the email sender, the payment method used for refunds, and the store credit balance. Exact tools are not yet named.

## Constraints
- 5 business days from approval to payout is the only time limit set.
- All work must run at no cost.
- The 14-day rule in P6 is void and must not be built.

## Not in scope
- Exchanges and replacement orders. Not discussed. Needs a later intent if wanted.
- Measuring current refund problems and costs. Needs its own ticket if the owner wants a baseline.

## Open questions
- How long may Priya's approval take, from submission to decision? No limit is set. (owner: store owner)
- How is the 5 business days split between Priya and Tom, if at all? (owner: store owner)
- What does "simple and fast" (P5) mean in checkable terms? (owner: store owner)
- Is store credit used only for gifts, or for all refunds? P7 says original payment method. (owner: store owner)
- Does the 10 percent restocking fee apply to gift refunds? (owner: store owner)
- Who decides an item is defective, and on what proof? (owner: Priya)
- What counts as "reasonable condition", and who pays return shipping? (owner: store owner)
- Does the 30 days run from delivery to the buyer or to the recipient for a gift? (owner: store owner)
- What happens when Priya rejects a request? Is the customer emailed, and can they appeal? (owner: store owner)
- Which emails go to the gift recipient, and does the buyer get any? (owner: store owner)
- What goes wrong with refunds today, and what does it cost? Needed to judge whether this change worked. (owner: store owner)

## Decisions so far
- 2026-10-31: The limit is 30 days from delivery. The 14-day rule is wrong (store owner).
- 2026-10-31: The gift recipient requests the refund, not the buyer. Payment is store credit to the recipient (store owner).
- 2026-10-31: Priya approves every request. Tom issues the money after approval (store owner).
- 2026-10-31: Payout is due within 5 business days of approval (store owner).
