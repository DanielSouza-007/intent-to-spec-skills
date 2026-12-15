# Intent: Customer refund requests

Status: DRAFT. Drafted by an agent (business analyst interview) from the Northwind Goods requirements draft (P1–P8) and the owner's interview answers. Later changes are logged here with a date and a reason.
Ticket: #unknown. Follows: none.

## Problem
Northwind Goods is a small online store. Customers who want a refund after an order arrives have no documented, consistent process. The requirements draft contradicted itself on the request deadline (30 vs 14 days). Refund-related support emails are currently a burden on the team (volume not measured in the input).

## Evidence
- Secondhand: the requirements draft and the owner's answers. No data on current refund volume, support email counts or processing times was provided.

## Proposed outcome
- A customer can request a refund within 30 days of delivery by giving an order number and a reason.
- Requests made more than 30 days after delivery are declined. (The 14-day rule in P6 is wrong and must not be built.)
- A gift recipient can submit a refund request; the refund is paid as store credit to the recipient, not to the buyer's card.
- For non-gift orders, the refund is paid to the original payment method.
- Every request is approved by Priya (support lead) before any money is issued.
- After approval, Tom (finance clerk) issues the refund in the payment system within 5 business days of approval.
- Refund amount: full price for a defective item; for any other item, price minus a 10 percent restocking fee.
- Returned items must be in reasonable condition: unused, with original tags and packaging. Opened electronics count as used.
- The customer receives an email when the request is received and another when the refund is issued.
- Success measure: refund-related support emails drop by half within 3 months of launch.
- The process should feel simple and fast for customers (no measurable target set beyond the 5-business-day issue time and the support-email measure).

## Affected users and systems
- Users: customers and gift recipients (submit requests); Priya, support lead (approves); Tom, finance clerk (issues refunds).
- Systems: the payment system (Tom issues refunds there); email for customer notifications. How requests are submitted today and which systems hold order, delivery and payment data are unknown.

## Constraints
- Deadline is 30 days from delivery.
- Refund within 5 business days of approval.
- Gift refunds are store credit only.
- No launch date, budget or tool limits were given.

## Not in scope
- Nothing has been decided as out of scope. Exchanges, partial-order refunds and international orders have not been considered (see Open questions).

## Open questions
- Is there a different deadline for defective items or any other case? None has been decided. (owner: Northwind Goods owner)
- For gift orders, what do the order number and delivery date mean (buyer's order, recipient's delivery)? (owner: Northwind Goods owner)
- What happens when a request is rejected (customer notice, reasons, appeal)? (owner: Northwind Goods owner, with Priya)
- Who checks an item's condition, and does the refund depend on that check? (owner: Northwind Goods owner, with Priya)
- How does return shipping work: who pays, and does the refund wait until the item arrives? (owner: Northwind Goods owner)
- Who decides whether an item is defective, and what must the customer provide as proof? (owner: Northwind Goods owner, with Priya)
- How are requests submitted today, and which systems hold order, delivery and payment data? What should the new process connect to or replace? (owner: Northwind Goods owner, to be settled in plan review)
- Launch date, budget and tool limits. (owner: Northwind Goods owner)
- Are exchanges, partial-order refunds and international orders in or out of scope? (owner: Northwind Goods owner)
- Baseline and measurement method for "refund-related support emails" (what counts, current volume). (owner: Northwind Goods owner)

## Decisions so far
- 2026-11-05: The deadline is 30 days from delivery; the 14-day rule in P6 is obsolete (Northwind Goods owner).
- 2026-11-05: Gift recipients may submit requests and are refunded in store credit (Northwind Goods owner).
- 2026-11-05: Priya approves all requests; Tom issues refunds within 5 business days of approval (Northwind Goods owner).
- 2026-11-05: "Reasonable condition" means unused, with original tags and packaging; opened electronics count as used (Northwind Goods owner).
- 2026-11-05: Success is a 50 percent drop in refund-related support emails within 3 months of launch (Northwind Goods owner).
