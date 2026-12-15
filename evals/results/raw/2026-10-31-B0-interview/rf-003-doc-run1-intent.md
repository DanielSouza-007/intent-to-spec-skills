# Intent: Refund approval limits and fraud checks

Status: DRAFT. Drafted by an agent from the document "Northwind Goods - Refund Approval Limits and Fraud Checks" (P1-P10), 2026-10-31. Later changes are logged here with a date and a reason.
Ticket: unknown (see Open questions). Follows: none known.

<!--
Template v0 (ticket #26). Sections follow the playbook's Stage 1 intent: problem, proposed outcome,
affected users and systems, constraints, open questions. Status, ticket, not in scope, decisions and
evidence are this project's additions. Keep the whole file to about one page.
Required: Status, Ticket, Problem, Proposed outcome, Affected users and systems, Constraints,
Not in scope, Open questions. Optional: Evidence, Decisions so far. Delete an optional section if empty.
-->

## Problem
Northwind Goods loses money to refund fraud. The document states the goal as cutting these losses without slowing refunds for honest customers. It gives no loss figure and no description of how refunds are approved today. The need is a written rule set for who approves a refund, and which requests get a fraud check first.

## Evidence
- The document asserts that refund fraud losses exist. It gives no data. Strength: secondhand, unverified.
- The document contradicts itself on the fraud review threshold (P6 says 70 or higher, P10 says above 80). This is a verified defect in the source.

## Proposed outcome
- A refund request holds an order number, items and a customer reason, and gets a fraud score from 0 to 100 on submission.
- A request goes to the fraud analyst first if it is from a new customer, or if its score meets the fraud threshold (value to be settled, see Open questions).
- The analyst either clears the request, which then follows the approval limits, or blocks it, which rejects it.
- Approval follows the total of all refunds on the same order: $200 or less goes to a support agent, $200.01 to $1,000 goes to a manager, and above $1,000 needs manager review plus a second approval.
- A rejection or block records a reason from the portal list. The portal emails that reason to the customer. The customer cannot reopen or appeal.
- Approved refunds go to the original payment method within 3 business days. If that fails, the amount is issued as store credit and the portal emails the customer.

## Affected users and systems
- Users: customers (submit requests, receive emails), support agents, managers, the fraud analyst, and the second approver (role not named).
- Systems: support portal, fraud scoring system, payment system, portal email, rejection reason list.

## Constraints
- All amounts are in US dollars.
- Rejection is final. No appeal or reopen path.
- Refund must not slow honest customers (goal in P1, no measurable target given).
- Everything must run free (user standing rule).

## Not in scope
Inferred, not stated in the document:
- How the fraud scoring system computes its score.
- Payment system internals.
- Appeals or dispute handling. P8 excludes them.

## Open questions
- Which fraud threshold is correct: 70 or higher (P6) or above 80 (P10)? Scores of 70 to 80 behave differently under each. (owner: document author)
- What is a "new customer"? No definition, such as first order or account age. (owner: document author)
- Who gives the second approval above $1,000? (owner: document author)
- What does "promptly" mean for fraud analyst review? Is there a time limit? (owner: document author)
- Does the limit count refunds already paid on the same order, or only pending ones? (owner: document author)
- What happens if no fraud analyst is available, or the analyst is the only one on staff? (owner: document author)
- What is the ticket number for this work? (owner: requester)
- Is the rejection reason list fixed, and who owns its contents? (owner: document author)
