# Intent: Refund approval limits and fraud checks

Status: DRAFT. Drafted by an agent from the document "Northwind Goods - Refund Approval Limits and Fraud Checks" (P1-P10), on 2026-10-31. Later changes are logged here with a date and a reason.
Ticket: not given (see Open questions). Follows: none stated.

## Problem
Northwind Goods loses money to refund fraud. The document states the goal as cutting these losses without slowing refunds for honest customers. It does not say what happens today, so the current process is unknown. Cost: fraud losses, plus delay for honest customers if checks are too broad.

## Evidence
None supplied. The document gives no loss figures, fraud rates or refund times. Strength: opinion only (the document's own statement of the goal). The problem is not verified.

## Proposed outcome
Inferred from P2-P10. The document is a policy, and it does not say what is to be built.
- A refund request holds the order number, the items and a customer reason, and gets a fraud score from 0 to 100 on submission.
- A request goes to the fraud analyst first if it is from a new customer or meets the score rule (the threshold is unsettled, see Open questions).
- The analyst clears the request, which then follows the approval limits, or blocks it, which rejects it.
- Approval limits apply to the total of refunds on the same order, in US dollars:
  - Agent: $200 or less.
  - Manager: above $200 up to and including $1,000.
  - Above $1,000: manager review, then a second approval before payment.
- A rejection needs a reason from the portal list. The portal emails that reason to the customer. The decision is final.
- Payment goes to the original payment method within 3 business days of final approval. If it fails, the amount is issued as store credit and the portal emails the customer.

## Affected users and systems
- Users: customers (submit requests, receive emails), support agents, managers, fraud analysts, and the second approver above $1,000 (role not named).
- Systems: support portal, fraud scoring system, payment system, portal email, rejection reason list.

## Constraints
- All amounts are in US dollars.
- Payment within 3 business days of final approval.
- Rejections are final. No reopen or appeal.
- The document sets no budget, deadline or volume limits.

## Not in scope
Inferred. The document does not list exclusions.
- How the fraud score is calculated (P5 treats it as given).
- Internals of the payment system.
- Appeals or reopening of rejected requests (P8 forbids them).

## Open questions
- Which fraud analyst threshold is correct? P6 says a score of 70 or higher. P10 says above 80. Scores of 70-80 are handled differently by the two. (owner: policy owner, unnamed)
- What is the ticket number? (owner: requester)
- What exactly is to be built or changed: portal routing, scoring integration, approval workflow, or all of them? (owner: requester)
- What defines a "new customer"? (owner: policy owner)
- What does "promptly" mean for analyst review? Is there a time limit? (owner: policy owner)
- Who gives the second approval above $1,000? (owner: policy owner)
- Does the $200 limit in P3 count refunds already paid earlier on the same order, or only the current request? (owner: policy owner)
- Does a cleared request skip the fraud check on later refunds for the same order? (owner: policy owner)
- Does the customer have to agree to store credit when payment fails? (owner: policy owner)
- Is the no-appeal rule meant to hold for honest customers who are blocked in error? It may conflict with the goal in P1. (owner: policy owner)
- How will success be measured: fraud loss target, refund time target, or both? (owner: requester)
- What is the current process and the current fraud loss? (owner: requester)

## Decisions so far
None.
