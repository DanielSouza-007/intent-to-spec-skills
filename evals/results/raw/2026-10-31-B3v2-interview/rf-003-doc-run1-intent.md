# Intent: Refund approval limits and fraud checks

Status: DRAFT. Drafted by an agent from the Northwind Goods refund policy document and an interview with the requester, 2026-10-31. Later changes are logged here with a date and a reason.
Ticket: #unknown. Follows: none.

## Problem
Northwind Goods loses money to refund fraud. Refund rules today do not clearly separate risky requests from honest ones. The source document also contradicts itself on the fraud score threshold (P6 says 70 or higher, P10 says above 80). Honest customers should not wait longer because of fraud checks.

## Evidence
- Secondhand: the requester states that refund fraud losses are a problem. No loss data was supplied.
- The current baseline for fraud losses and refund approval times is unknown, so the targets below cannot yet be measured.

## Proposed outcome
- Every refund request is scored 0 to 100 and routed by the rules below.
- Requests go to the fraud analyst before any approval step if any of these is true:
  - fraud score is 70 or higher;
  - the customer is new (first order less than 60 days ago);
  - the customer returned more than 50 percent of their orders in the last 90 days.
- All other requests go straight to approval. Agents approve or reject up to $200 total per order. Managers handle above $200 up to and including $1,000. Above $1,000 needs manager review and a second approval.
- The fraud analyst either clears the request (it then follows the approval limits) or blocks it (rejected).
- Rejections carry a reason from the portal list, emailed to the customer. The decision is final.
- Approved refunds go to the original payment method within 3 business days. If that fails, the amount is issued as store credit and the customer is emailed.
- Fraud analyst reviews a flagged request within 1 business day.
- 90 percent of honest refunds are approved within 2 business days.
- Refund fraud losses fall by 30 percent within 6 months.

## Affected users and systems
- Users: customers (submit requests), support agents, managers, the fraud analyst (decide), a second approver for refunds above $1,000.
- Systems: support portal, fraud scoring system, payment system, customer email from the portal, rejection reason list.

## Constraints
- All amounts are in US dollars.
- The $200 agent limit applies to the total of all refunds on the same order.
- No appeal or reopening of a rejected request.
- Cost must be zero (everything runs free).

## Not in scope
- Changing how the fraud score is calculated.
- Appeals or reopening of rejected requests.
- Changes to payment processing beyond the existing store credit fallback.

## Open questions
- What is the ticket number? (owner: requester)
- Who gives the second approval above $1,000? (owner: requester)
- What is the current baseline for fraud losses, so the 30 percent cut can be measured? (owner: requester)
- Does "returned" in the 50 percent rule mean orders with any refund, or only fully refunded orders? (owner: requester)
- Does a customer who is new and also has a low order count count under the return rule, given few orders make the percentage unstable? (owner: requester)
- How is an "honest refund" identified for the 2 business day target? (owner: requester)
- Does the 1 business day review clock start at submission or at routing? (owner: requester)

## Decisions so far
- 2026-10-31: Fraud score threshold is 70 or higher. The 80 in P10 is a typo. (requester)
- 2026-10-31: New customer means first order less than 60 days ago. (requester)
- 2026-10-31: Customers returning more than 50 percent of orders over 90 days go to the fraud analyst regardless of score. (requester)
- 2026-10-31: Success targets are 30 percent lower fraud losses in 6 months, 90 percent of honest refunds approved within 2 business days, and fraud review within 1 business day. (requester)
