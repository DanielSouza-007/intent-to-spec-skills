# Intent: Refund approval limits and fraud checks

Status: DRAFT. Drafted by the interviewer from the Northwind Goods policy document "Refund Approval Limits and Fraud Checks" (P1-P10) and a Q&A with the document owner. Later changes are logged here with a date and a reason.
Ticket: not given (owner: document owner). Follows: none.

## Problem
Northwind Goods wants to cut refund fraud losses without slowing down refunds for honest customers. The policy document sets approval limits and fraud checks, but the size of the fraud problem is not known (see Evidence). The document also had a conflict and undefined terms, which are settled below or listed under Open questions.

## Evidence
- None yet. The owner has no figures for yearly fraud losses or for the number of fraudulent refunds, and cannot say how reliable any numbers would be.
- Consequence: the 30% reduction target below has no baseline to measure against.

## Proposed outcome
- A customer submits a refund request in the support portal with the order number, the items to refund and a short reason. The request is scored 0-100 by the fraud scoring system (higher means higher risk).
- A request goes to the fraud analyst before any approval step if any of these is true:
  - Its fraud score is 70 or higher.
  - The customer is new, meaning their first order was less than 60 days ago.
  - The customer has returned more than 50% of their orders over the last 90 days, even if the fraud score is low.
- The fraud analyst either clears the request or blocks it:
  - A cleared request follows the approval limits below.
  - A blocked request is rejected.
  - The analyst reviews each flagged request within 1 business day.
- All other requests go straight to the approval limits. Each limit is judged on the total of all refunds on the same order, in US dollars:
  - $200 or less: a support agent approves or rejects.
  - Above $200 up to and including $1,000: a manager approves or rejects.
  - Above $1,000: a manager reviews first, then Maria (finance director) gives a second approval before payment.
- When a request is rejected or blocked, the decision-maker picks a reason from the portal's rejection reason list, and the portal emails it to the customer. The decision is final, and the customer cannot reopen or appeal.
- The payment system refunds the original payment method within 3 business days of final approval. If that payment fails, it issues the amount as Northwind Goods store credit, and the portal emails the customer.
- Success measures:
  - Refund fraud losses fall by 30% within 6 months.
  - 90% of honest refunds are approved within 2 business days.

## Affected users and systems
- Users: customers (submit requests, receive emails), support agents, managers, the fraud analyst, Maria (finance director, second approver above $1,000).
- Systems: support portal, fraud scoring system, payment system, rejection reason list. All exist today. Which of them the AI agent should build or change is not decided.

## Constraints
- All amounts are in US dollars.
- Rejection decisions are final, with no appeal or reopening.
- Refund payment within 3 business days of final approval.
- Flagged requests reviewed by the fraud analyst within 1 business day.

## Not in scope
- Appeals or reopening of rejected requests (the policy rules them out).
- Anything beyond the rules above has not been scoped. The split between what the AI agent builds and what stays as it is today has not been decided (see Open questions).

## Open questions
- What should the AI agent build or change, and which existing systems must stay untouched? (owner: document owner)
- What is the current level of refund fraud losses, so the 30% target has a baseline? (owner: document owner)
- Is there a minimum number of orders before the more-than-50% returns rule applies? Without one, a customer with a single returned order counts as 100%. (owner: document owner)
- What happens if the manager and Maria disagree on a refund above $1,000? Can Maria reject, and what is the outcome? (owner: document owner, with Maria)
- How many fraud analysts are there or will be needed to review flagged requests within 1 business day? (owner: document owner)
- Does the 2-business-day target for honest refunds include the analyst's 1-business-day review time? (owner: document owner)
- Who owns future changes to the thresholds (score 70, 60 days, 50% over 90 days, $200, $1,000)? (owner: document owner)

## Decisions so far
- 2026-11-05: The fraud-review score threshold is 70 or higher. The "above 80" in P10 was a typo (document owner).
- 2026-11-05: A new customer is one whose first order was less than 60 days ago (document owner).
- 2026-11-05: Customers who returned more than 50% of their orders over 90 days go to the fraud analyst regardless of score (document owner).
- 2026-11-05: Maria, the finance director, gives the second approval above $1,000 (document owner).
