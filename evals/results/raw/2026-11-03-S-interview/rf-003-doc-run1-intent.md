# Intent: Refund approval limits and fraud checks

Status: DRAFT. Drafted by the intent interviewer from "Northwind Goods - Refund Approval Limits and Fraud Checks" (P1-P10) and a 7-question interview.
Not covered: what happens when the fraud analyst misses the 1 business day limit; whether the fraud analyst is one person or a team, and who covers absence; what supports the 50 percent / 90 day and 60 day thresholds; where the data for the return rate comes from; who owns this intent.
Ticket: none given. Follows: none given.

## Problem
Northwind Goods loses money to refund fraud. The rules for approving refunds and checking fraud must cut those losses without slowing down refunds for honest customers.

## Proposed outcome
- A customer submits a refund request in the support portal with the order number, the items and a short reason. The fraud scoring system scores it from 0 to 100 (higher means higher risk).
- A request goes to the fraud analyst before any approval step if any of these is true:
  - its fraud score is 70 or higher;
  - the customer is new (first order less than 60 days ago);
  - the customer returned more than 50 percent of their orders over 90 days, even if the score is low.
- The fraud analyst reviews a flagged request within 1 business day. The analyst clears it (it then follows the approval limits) or blocks it (it is rejected).
- All other requests go straight to the approval limits:
  - a support agent approves or rejects $200 or less, counted as the total of all refunds on the same order;
  - a manager approves or rejects above $200 up to and including $1,000;
  - above $1,000, a manager reviews first, then the finance director (Maria) gives a second approval before payment.
- A rejection or block uses a reason from the portal's rejection reason list. The portal emails the reason to the customer. The decision is final. The customer cannot reopen or appeal.
- The payment system refunds the original payment method within 3 business days of final approval. If that fails, it issues Northwind Goods store credit and the portal emails the customer.
- Success target: refund fraud losses fall by 30 percent in 6 months, and 90 percent of honest refunds are approved within 2 business days.

## Affected users and systems
- Users: customers (submit requests), support agents, managers, the fraud analyst, the finance director (Maria).
- Systems: support portal, fraud scoring system, payment system, portal email. All amounts are in US dollars.

## Constraints
- All amounts are in US dollars. All Northwind Goods orders are priced in US dollars.
- The fraud review time limit is 1 business day. Payment time limit is 3 business days.

## Not in scope
Nothing stated.

## Open questions
- How will the 30 percent loss cut and the 90 percent honest-refund target be measured, and where do the numbers come from? (owner: the person who gave the input)
- How is the "more than 50 percent of orders over 90 days" return rate calculated? (owner: the person who gave the input)
- What happens if the fraud analyst does not decide within 1 business day? (owner: to be named)
- Who owns this intent? (owner: to be named)

## Decisions so far
- 2026-11-03: The fraud analyst threshold is a score of 70 or higher. The "above 80" in P10 is a typo, and P10 needs correcting (the person who gave the input).
- 2026-11-03: A new customer is one whose first order was less than 60 days ago (the person who gave the input).
