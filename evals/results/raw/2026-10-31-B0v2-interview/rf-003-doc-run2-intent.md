# Intent: Refund approval limits and fraud checks

Status: DRAFT. Drafted by an AI agent from the policy document "Northwind Goods - Refund Approval Limits and Fraud Checks" (P1-P10). Later changes are logged here with a date and a reason.
Ticket: #unknown. Follows: none known.

## Problem
Northwind Goods loses money to refund fraud. The goal in P1 is to cut these losses without slowing refunds for honest customers. The source gives no loss figure and no current process. The source describes rules only, so this intent treats those rules as the wanted behavior.

## Evidence
None given. The source states no fraud loss amount, no refund volume and no delay data. Strength: none. The source is a rule document, not a measurement.

## Proposed outcome
- A customer can submit a refund request in the support portal with order number, items and a short reason (P2).
- Each request gets a fraud score from 0 to 100 when it is submitted (P5).
- Every request from a new customer goes to the fraud analyst, whatever its score (P7, P10).
- A request goes to the fraud analyst before any approval when its score meets the fraud threshold. The threshold is not settled (see Open questions).
- The fraud analyst either clears the request or blocks it. Clear sends it to the approval limits. Block rejects it (P6).
- Approval by amount, using the total of all refunds on the same order, in US dollars (P3, P4):
  - $200 or less: a support agent approves or rejects.
  - Above $200 up to and including $1,000: a manager approves or rejects.
  - Above $1,000: a manager reviews, then a second approval is needed before payment.
- Every rejection or block records a reason chosen from the portal's rejection reason list. The portal emails that reason to the customer (P8).
- A rejection is final. The customer cannot reopen or appeal it (P8).
- After final approval, the original payment method is refunded within 3 business days (P9).
- If that payment fails, the amount is issued as store credit and the portal emails the customer (P9).

## Affected users and systems
- Users: customers (submit requests, receive emails), support agents, managers, the second approver, the fraud analyst.
- Systems: support portal, fraud scoring system, payment system, portal email, rejection reason list.

## Constraints
- All amounts are in US dollars (P3).
- The $200 limit applies to the total of all refunds on one order (P3).
- Refund to the original payment method within 3 business days of final approval (P9).
- Fallback on payment failure is store credit only (P9).
- Cost: everything must run free.
- Rejections cannot be appealed (P8).

## Not in scope
- Building or tuning the fraud scoring model. The score is taken as given from the existing system (P5).
- Appeals or reopening of rejected requests. The source forbids them.
- Changing the rejection reason list.
- Anything not stated in the source, such as partial refunds policy, return shipping or chargebacks. Route to a later intent if needed.

## Open questions
- The source conflicts on the fraud review threshold. P6 says a score of 70 or higher. P10 says above 80. Which is correct? A score of 70 to 80 behaves differently under each. (owner: policy author)
- How is a "new customer" defined (for example, no prior orders, or account age)? (owner: policy author)
- What does "promptly" mean for fraud analyst review? Is there a time limit, and what happens if it is missed? (owner: policy author)
- Who gives the second approval above $1,000, and may it be the same manager? (owner: policy author)
- When the agent limit is checked across refunds on the same order, do earlier refunds already paid count toward the total? (owner: policy author)
- Does the 3 business day clock run from the second approval for refunds above $1,000? (owner: policy author)
- Does the customer receive an email on approval and on payment success, or only on rejection and payment failure? (owner: policy author)
- How should the customer know that store credit replaced the refund, and does store credit expire? (owner: policy author)
- What is the ticket number? (owner: requester)
- Is the existing portal and fraud scoring system extended, or is a new component built? Settled in the plan review.

## Decisions so far
None.
