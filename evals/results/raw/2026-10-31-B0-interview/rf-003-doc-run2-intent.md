# Intent: Refund approval limits and fraud checks

Status: DRAFT. Drafted by an agent from the Northwind Goods document "Refund Approval Limits and Fraud Checks" (P1-P10), 2026-10-31. Later changes are logged here with a date and a reason.
Ticket: # unknown (not given in the source). Follows: none known.

## Problem
Northwind Goods loses money to refund fraud (stated in P1). The source gives no amount. The goal is to cut those losses without slowing refunds for honest customers. Today the source describes no rules for who may approve a refund or when a request gets a fraud check. This intent assumes the rules in the source are the first written version.

## Evidence (optional)
- Fraud losses exist: stated in P1 only. Strength: secondhand claim. No figures, no time period, no baseline.
- No data on current refund volume, approval times or false-flag rates. Success cannot be measured against a baseline yet.

## Proposed outcome
- A customer submits a refund request in the support portal with order number, items and a reason. The system scores it from 0 to 100.
- A fraud analyst sees every request from a new customer and every request over the fraud threshold, before any approval step. The analyst clears it or blocks it. A block rejects the request.
- Cleared and all other requests go to approval by total refund amount on the order:
  - $200 or less: support agent.
  - Above $200 up to and including $1,000: manager.
  - Above $1,000: manager review, then a second approval before payment.
- A rejection needs a reason from the portal list. The portal emails that reason to the customer. The decision is final.
- After final approval, the original payment method is refunded within 3 business days. If that fails, the payment system issues store credit and the portal emails the customer.

## Affected users and systems
- Users: customers (submit requests, get emails), support agents, managers, the fraud analyst, and the second approver for refunds above $1,000.
- Systems: support portal, fraud scoring system, rejection reason list, payment system, portal email.

## Constraints
- All amounts are in US dollars. All orders are priced in US dollars.
- The agent limit applies to the total of all refunds on the same order, not per request.
- Rejections are final. No reopen, no appeal.
- Payment within 3 business days of final approval. Original method first, store credit only on failure.
- No budget, deadline or staffing limit is given in the source.

## Not in scope
Inferred, not stated in the source:
- How the fraud scoring system calculates its score.
- Payment system internals and the store credit mechanism.
- Any appeal or dispute path for customers (P8 rules it out).

## Open questions
- The fraud threshold conflicts. P6 sends a score of 70 or higher to the fraud analyst. P10 sends a score above 80. Requests scoring 70 to 80 are handled differently by each. Which rule is correct? (owner: document author)
- Who gives the second approval for refunds above $1,000? The source names no role. (owner: document author)
- What counts as a "new customer"? No definition by account age or order count. (owner: document author)
- What does "promptly" mean for fraud analyst review? Is there a time limit? (owner: document author)
- Is there a target for lower fraud losses or for refund speed? Without one, success cannot be checked. (owner: document author)
- Who covers the fraud analyst when absent? One analyst is a single point of failure for all new-customer requests. (owner: document author)
- Does the 3 business day payment clock include the time spent in store credit fallback? (owner: document author)
- What is the ticket number? (owner: requester)

## Decisions so far (optional)
None recorded.
