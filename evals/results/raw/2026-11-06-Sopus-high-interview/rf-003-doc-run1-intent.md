# Intent: Northwind Goods refund approval limits and fraud checks

Status: DRAFT. Drafted by the intent interviewer from "Northwind Goods - Refund Approval Limits and Fraud Checks" and a 10-question interview.
Not covered: what is not in scope, evidence for the problem, limits beyond those in the input, owner of the intent, who checks the success measures.
Ticket: not given.

## Problem
Northwind Goods loses money to refund fraud. The goal is to cut refund fraud losses without slowing down refunds for honest customers.

## Proposed outcome
- A customer submits a refund request in the support portal. It holds the order number, the items to refund and a short reason written by the customer.
- On submission, the fraud scoring system gives the request a score from 0 to 100. A higher score means a higher fraud risk.
- A request goes to the fraud analyst before any approval step if any of these is true:
  - its fraud score is 70 or higher;
  - the fraud scoring system gives it no score;
  - it comes from a new customer, meaning one whose first order was less than 60 days ago, whatever the score;
  - the customer returned more than 50 percent of their orders over 90 days, even if the score is low.
- The fraud analyst reviews each flagged request within 1 business day. The analyst either clears it, and it then follows the approval limits, or blocks it, which rejects it.
- All other requests go straight to the approval limits.
- Approval limits:
  - A support agent approves or rejects a refund of $200 or less. The limit applies to the total of all refunds on the same order.
  - A manager approves or rejects a refund above $200 up to and including $1,000.
  - A refund above $1,000 is first reviewed by a manager. Then Maria, the finance director, gives a second approval before it is paid.
- When an agent, manager or fraud analyst rejects or blocks a request, they pick a reason from the rejection reason list in the portal. The portal emails that reason to the customer. The decision is final. The customer cannot reopen or appeal it.
- The payment system refunds the original payment method within 3 business days of final approval. If that payment fails, the payment system issues the amount as Northwind Goods store credit, and the portal emails the customer.
- Success measures:
  - Refund fraud losses drop by 30 percent within 6 months.
  - 90 percent of honest refunds are approved within 2 business days.

## Affected users and systems
- Users: customer (submits the request, gets emails); support agent; manager; fraud analyst; Maria, finance director (second approval above $1,000).
- Systems: support portal (requests, rejection reason list, customer emails), fraud scoring system, payment system, Northwind Goods store credit. The source of order and return history is not decided.

## Constraints
- All amounts are in US dollars. All Northwind Goods orders are priced in US dollars.
- Rejection and block decisions are final. No reopening and no appeal.

## Not in scope
Not stated. See Open questions.

## Open questions
- How do the $1,000 limit and the second approval count earlier refunds on the same order? (owner: document author)
- Where does the order and return history come from, for the new-customer rule and the more-than-50-percent-returns rule? (owner: document author)
- What happens to a refund above $1,000 when Maria is not available to give the second approval? (owner: document author)
- Is "more than 50 percent of their orders" counted by number of orders or by value? (owner: document author)
- Who checks the two success measures, against what baseline for the 30 percent drop, and how is a refund identified as honest? From what point are the 2 business days counted? (owner: to be named)
- What does this intent not cover, and where does that go instead? (owner: to be named)
- Who owns this intent? (owner: to be named)

## Decisions so far
- 2026-11-06: The fraud review threshold is a score of 70 or higher. The "above 80" in P10 is a typo (document author).
