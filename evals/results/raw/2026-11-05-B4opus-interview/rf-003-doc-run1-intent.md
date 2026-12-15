# Intent: Refund approval limits and fraud checks

Status: DRAFT. Drafted by agent from the Northwind Goods "Refund Approval Limits and Fraud Checks" document (P1–P10) and an interview with the owner of Northwind Goods on 2026-11-05. Later changes are logged here with a date and a reason.
Ticket: # (not assigned yet). Follows: Northwind Goods "Refund Approval Limits and Fraud Checks" document (P1–P10).

## Problem
Northwind Goods loses money to refund fraud. The business wants to cut those losses without slowing down refunds for honest customers. The current fraud loss figure and current refund speed are not known.

## Proposed outcome
- A customer submits a refund request in the support portal with the order number, the items to refund and a short reason they wrote (P2).
- Each request gets a fraud score from 0 to 100 when it is submitted. A higher score means higher risk (P5).
- These requests go to the fraud analyst before any approval step:
  - requests with a fraud score of 70 or higher (P6; the "above 80" in P10 is a typo);
  - requests from new customers, whatever their score (P7). A new customer is one whose first order was less than 60 days ago;
  - requests from customers who return more than 50 percent of their orders over 90 days, even if their score is low.
- The fraud analyst reviews a flagged request within 1 business day. The analyst either clears it, and it then follows the approval limits, or blocks it, which rejects it (P6).
- All other requests go straight to the approval limits (P10).
- Approval limits (all amounts in US dollars):
  - A support agent approves or rejects when the total of all refunds on the order is $200 or less. Example: $150 already approved plus a new $100 request makes $250, so a manager approves the new request (P3).
  - A manager approves or rejects refunds above $200 up to and including $1,000 (P4).
  - A refund above $1,000 is reviewed by a manager first, then needs a second approval from Maria, the finance director, before it is paid (P4).
- Whoever rejects or blocks a request picks a reason from the portal's rejection reason list. The portal emails that reason to the customer. The decision is final, and the customer cannot reopen or appeal it (P8).
- After final approval, the payment system refunds the original payment method within 3 business days. If that payment fails, the payment system issues the amount as Northwind Goods store credit, and the portal emails the customer (P9).
- Success measures: refund fraud losses fall by 30 percent within 6 months, and 90 percent of honest refunds are approved within 2 business days.

## Affected users and systems
- Users: customers (submit requests, receive emails), support agents, managers, the fraud analyst, Maria (finance director, second approver above $1,000), and the owner of Northwind Goods (accepts this intent).
- Systems: support portal (requests, routing, rejection reason list, customer emails), fraud scoring system, payment system. Which of these the agent may change has not been decided.

## Constraints
- All orders and amounts are in US dollars (P3).
- Rejections and blocks are final, with no reopening or appeal (P8).
- Payment to the original method happens within 3 business days of final approval (P9).
- Fraud analyst review happens within 1 business day.
- The changes are about the refund approval and fraud check rules only.

## Not in scope
- Anything beyond the refund approval and fraud check rules (owner's statement). Where other work goes is not decided.
- Customer appeals or reopening of rejected or blocked requests. The decision is final (P8).

## Open questions
- Which systems should the agent build or change (portal routing, fraud scoring, payment, emails), and which must it leave untouched? (owner: Northwind Goods owner)
- Who has authority to decide each open question below? (owner: Northwind Goods owner)
- What happens if Maria rejects a refund above $1,000, or does not respond? (owner: not yet assigned)
- What happens if the fraud analyst does not review a flagged request within 1 business day? (owner: not yet assigned)
- Do earlier rejected or blocked requests on an order count toward that order's refund total? (owner: not yet assigned)
- Do the manager limit ($1,000) and the second approval also apply to the order total across requests, as the agent limit does, or only to a single request? (owner: not yet assigned)
- How is the "more than 50 percent returned over 90 days" rule counted: by orders, items or dollar value; which 90-day window; and does a partly refunded order count as returned? (owner: not yet assigned)
- Where does the portal get a customer's first order date (for the new customer rule) and their return history? (owner: not yet assigned)
- What are today's refund fraud loss figure and refund speed, which the 30 percent and 2-business-day targets are measured against? (owner: not yet assigned)
- How is an "honest refund" identified for the 90 percent measure, and does the 2 business days start at submission? (owner: not yet assigned)
- What ticket number does this intent use? (owner: Northwind Goods owner)

## Decisions so far
- 2026-11-05: The fraud review threshold is a score of 70 or higher. The "above 80" in P10 is a typo (Northwind Goods owner).
- 2026-11-05: Customers who return more than 50 percent of their orders over 90 days go to the fraud analyst, whatever their score (Northwind Goods owner).
- 2026-11-05: A new customer is one whose first order was less than 60 days ago (Northwind Goods owner).
- 2026-11-05: Maria, the finance director, gives the second approval for refunds above $1,000 (Northwind Goods owner).
- 2026-11-05: The fraud analyst reviews a flagged request within 1 business day (Northwind Goods owner).
- 2026-11-05: Success means cutting refund fraud losses by 30 percent in 6 months while keeping 90 percent of honest refunds approved within 2 business days (Northwind Goods owner).
- 2026-11-05: The owner of Northwind Goods accepts the final intent.md (Northwind Goods owner).
