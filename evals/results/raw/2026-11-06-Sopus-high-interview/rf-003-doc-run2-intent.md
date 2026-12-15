# Intent: Refund approval limits and fraud checks

Status: DRAFT. Drafted by the intent interviewer from "Northwind Goods - Refund Approval Limits and Fraud Checks" (P1-P10) and a 10-question interview.
Not covered: what refund fraud costs today, evidence, limits beyond currency, not in scope, owner of the intent.
Ticket: not given.

## Problem
Northwind Goods loses money to refund fraud. The goal is to cut refund fraud losses without slowing down refunds for honest customers. The input does not say how large the losses are today.

## Proposed outcome
Success measures, both with the measurement method not decided:
- Refund fraud losses are cut by 30 percent within 6 months.
- 90 percent of honest refunds are approved within 2 business days.

Routing:
- The customer submits a refund request in the support portal. It holds the order number, the items to refund and a short reason written by the customer.
- On submit, the fraud scoring system gives the request a score from 0 to 100. Higher means higher fraud risk.
- These requests go to the fraud analyst before any approval step:
  - fraud score of 70 or higher;
  - no fraud score;
  - new customer: first order less than 60 days ago, regardless of score;
  - customer who returns more than 50 percent of their orders over 90 days, regardless of score.
- The fraud analyst reviews a flagged request within 1 business day. The analyst either clears it, and it then follows the approval limits, or blocks it, which rejects it.
- All other requests go straight to the approval limits.

Approval limits (US dollars):
- A support agent approves or rejects a refund of $200 or less. The $200 limit counts the total of all refunds on the same order.
- A manager approves or rejects a refund above $200 up to and including $1,000.
- A refund above $1,000 is reviewed by a manager. It then needs a second approval from Maria, the finance director, before it is paid.

Rejection:
- Whoever rejects or blocks picks a reason from the rejection reason list in the portal. The portal emails that reason to the customer.
- The decision is final. The customer cannot reopen or appeal the request.

Payment:
- The payment system refunds the original payment method within 3 business days of final approval.
- If that payment fails, the payment system issues the amount as Northwind Goods store credit, and the portal emails the customer.

## Affected users and systems
- Users: the customer (submits the request), support agents, managers, the fraud analyst, Maria (finance director, second approval above $1,000).
- Systems: support portal (requests, rejection reason list, customer emails), fraud scoring system, payment system, order history (order dates and returns), store credit.

## Constraints
- All amounts are in US dollars. All Northwind Goods orders are priced in US dollars.
- No limits on cost, time, data or frozen items were stated.

## Not in scope
Not covered in the interview.

## Open questions
- How will the 30 percent cut in refund fraud losses be measured? (owner: the person interviewed)
- How will "90 percent of honest refunds approved within 2 business days" be measured? (owner: the person interviewed)
- Where do the data for the new-customer check and the return-rate check come from? Order history has the dates and returns; how it feeds the checks is not decided. (owner: the person interviewed)
- Do the $1,000 limit and the second approval above $1,000 count the total of all refunds on the same order, as the $200 limit does? (owner: the person interviewed)
- Is "more than 50 percent of their orders over 90 days" counted by number of orders, by items or by dollar value? (owner: the person interviewed)
- Who owns this intent? (owner: to be named)

## Decisions so far
- 2026-11-06: The fraud review threshold is 70 or higher. The 80 in P10 is a typo. (the person interviewed)
- 2026-11-06: A request with no fraud score goes to the fraud analyst. (the person interviewed)
