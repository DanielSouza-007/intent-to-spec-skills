# Intent: Refund approval limits and fraud routing

Status: DRAFT. Drafted by an agent from the Northwind Goods refund policy document and a 3-question interview, 2026-10-31. Later changes are logged here with a date and a reason.
Ticket: not given. Follows: none.

## Problem
Northwind Goods loses money to refund fraud. The goal is to cut those losses without slowing refunds for honest customers. The policy document has two gaps. Its routing summary (P10) contradicts its fraud review rule (P6) on the score threshold. It also has no rule for customers who order a lot and return most of it.

## Evidence
- The goal of cutting fraud losses comes from the person's document. No loss figures or baseline were given. Strength: opinion.
- The high-return pattern was raised by the person. No data was given. Strength: secondhand.

## Proposed outcome
- A refund request with a fraud score of 70 or higher goes to the fraud analyst before any approval step.
- A request from a new customer goes to the fraud analyst, whatever its score.
- A request from a customer who returned more than 50 percent of their orders over the last 90 days goes to the fraud analyst, whatever its score.
- All other requests go straight to the approval limits: agent up to $200 per order, manager above $200 up to $1,000, and a second approval above $1,000.
- The analyst either clears the request (it then follows the approval limits) or blocks it (it is rejected with a reason from the portal list, emailed to the customer).
- P10 is corrected so it matches the rules above.

## Affected users and systems
- Users: customers (submit requests, receive decisions), support agents, managers, the fraud analyst.
- Systems: support portal, fraud scoring system, payment system, customer email from the portal, order history (needed for the 90-day return rate).

## Constraints
- All amounts are in US dollars.
- The agent limit applies to the total of all refunds on the same order.
- Rejections and blocks are final. The customer cannot reopen or appeal.
- Payment goes to the original method within 3 business days of final approval. If it fails, the amount is issued as store credit and the customer is emailed.
- No budget or deadline was given.

## Not in scope
- Appeals or reopening of rejected requests. P8 says they are not allowed.
- Changes to the fraud scoring model.
- Changes to payment handling.

## Open questions
- How is the 50 percent counted: by orders, items or dollar value? The person leans toward orders but has not settled it. (owner: person)
- What counts as a return in that rate: a refund requested, approved or paid? (owner: person)
- Is there a minimum number of orders before the rule applies? Without one, a customer with 1 order and 1 return is at 100 percent. (owner: person)
- What defines a "new customer" (for example, no prior completed order, or an account younger than N days)? (owner: person)
- Who gives the second approval above $1,000? (owner: person)
- Does "promptly" for analyst review mean a time limit? (owner: person)

## Decisions so far
- 2026-10-31: The fraud analyst threshold is 70 or higher. The 80 in P10 is a typo (person).
- 2026-10-31: Customers who return more than 50 percent of their orders over 90 days go to the fraud analyst even with a low score (person).
