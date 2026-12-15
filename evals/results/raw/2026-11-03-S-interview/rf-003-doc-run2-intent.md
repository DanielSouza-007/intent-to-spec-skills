# Intent: Refund approval limits and fraud checks

Status: DRAFT. Drafted by the intent interviewer from the Northwind Goods document "Refund Approval Limits and Fraud Checks" (P1-P10) and a 6-question interview.
Not covered: current size of refund fraud losses, the time limit for fraud analyst review ("promptly"), cases the rules do not cover (for example scoring system down, or a customer who meets several fraud rules), where the return-rate data comes from, what supports the 70, 50 percent and 60 day thresholds, and who owns this intent.
Ticket: not given. Follows: none given.

## Problem
Northwind Goods wants to cut refund fraud losses without slowing down refunds for honest customers. The size of current losses and the cost of slow refunds were not given.

## Proposed outcome
- A customer submits a refund request in the support portal with the order number, the items and a short reason. The fraud scoring system gives it a score from 0 to 100. A higher score means a higher fraud risk.
- A request goes to the fraud analyst before any approval step if any of these is true:
  - the fraud score is 70 or higher;
  - the customer is new, meaning the first order was less than 60 days ago, regardless of score;
  - the customer returned more than 50 percent of their orders over 90 days, regardless of score.
- The fraud analyst clears the request, which then follows the approval limits, or blocks it, which rejects it.
- Approval limits, in US dollars:
  - A support agent approves or rejects $200 or less. The limit applies to the total of all refunds on the same order.
  - A manager approves or rejects above $200 up to and including $1,000.
  - Above $1,000, a manager reviews first. Maria, the finance director, then gives a second approval before payment.
- A rejection or block uses a reason from the portal's rejection reason list. The portal emails the reason to the customer. The decision is final. The customer cannot reopen or appeal.
- The payment system refunds the original payment method within 3 business days of final approval. If that payment fails, it issues Northwind Goods store credit and the portal emails the customer.
- Success targets: refund fraud losses fall by 30 percent within 6 months. 90 percent of honest refunds are approved within 2 business days.

## Affected users and systems
- Users: customers (submit requests), support agents, managers, the fraud analyst, Maria (finance director).
- Systems: support portal, fraud scoring system, payment system, portal email, rejection reason list.

## Constraints
- All amounts and all Northwind Goods order prices are in US dollars.
- Rejection decisions are final. No appeal.
- Payment within 3 business days of final approval.

## Not in scope
Not stated by the person.

## Open questions
- How is "more than 50 percent of their orders over 90 days" calculated? Not decided. (owner: the person)
- How will the 30 percent fraud loss cut and the 90 percent in 2 business days be measured? Not decided. (owner: the person)
- What are current refund fraud losses, as a baseline for the 30 percent cut? (owner: the person)
- What time limit applies to fraud analyst review? The document says "promptly" without a number. (owner: the person)
- What happens in cases the rules do not cover, such as the scoring system being unavailable? (owner: to be named)
- Who owns this intent? (owner: to be named)

## Decisions so far
- 2026-11-03: The fraud analyst threshold is a score of 70 or higher. The "above 80" in P10 is a typo. (the person)
