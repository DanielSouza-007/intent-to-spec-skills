# Intent: Refund approval limits and fraud checks

Status: DRAFT. Drafted by an AI interviewer from the Northwind Goods refund policy document (P1-P10) and a three-question interview with the document owner. Later changes are logged here with a date and a reason.
Ticket: #unknown. Follows: none known.

## Problem
Northwind Goods loses money to refund fraud. Honest customers must not be slowed down by the checks that stop it. Today the document sets approval limits and fraud routing, but it contains one conflict (the fraud threshold) and one rule that is not yet written into it (heavy returners).

## Evidence
None provided. There are no figures for current fraud losses, refund volume or refund delay. Strength: unknown. The need is stated by the document owner (opinion).

## Proposed outcome
- Every refund request is routed by the same rules, and a person can trace why it went where it did.
- A request goes to the fraud analyst first if any of these is true: fraud score is 70 or higher, the customer is new, or the customer returned more than 50 percent of their orders in the last 90 days.
- A cleared request follows the approval limits. Agent: $200 or less. Manager: above $200 up to $1,000. Above $1,000: manager review plus a second approval. The limit applies to the total of all refunds on the same order.
- A blocked or rejected request carries a reason from the portal list, and the customer gets it by email. The decision is final.
- An approved refund is paid to the original payment method within 3 business days. If that fails, the customer gets store credit and an email.
- Refunds for honest customers are not slower than today (no target set yet).

## Affected users and systems
- Users: customers (submit requests), support agents, managers, fraud analysts (decide).
- Systems: support portal, fraud scoring system (score 0 to 100), payment system, customer email from the portal. Order history is needed for the new-customer and heavy-returner checks.
- What gets built or changed is not decided. It could be a new system, a change to the existing portal, or a written policy only.

## Constraints
- All amounts are in US dollars.
- The fraud threshold is 70 or higher. The "above 80" in P10 is a typo and must be fixed.
- Rejections are final. There is no appeal or reopen.
- No budget, deadline or data limits were stated.

## Not in scope
- Customer appeals. The document excludes them.
- Changes to the fraud scoring model itself. The document only uses its score.
- The heavy-returner rule may belong to a separate piece of work. See open questions.

## Open questions
- Is the output a new system, a change to the existing portal, or a written policy only? (owner: document owner)
- Does the heavy-returner rule belong in this document or in a separate intent? (owner: document owner)
- For the heavy-returner rule: is "50 percent" counted by number of orders or by value? Does "return" include partial refunds? (owner: document owner)
- What counts as a "new customer" (no prior order, or fewer than some number of orders or days)? (owner: document owner)
- Who gives the second approval above $1,000? (owner: document owner)
- "Promptly" for fraud review has no time limit. Should there be one? (owner: document owner)
- What is the target for fraud loss reduction, and how is it measured? (owner: document owner)
- Ticket number and who accepts this intent. (owner: document owner)

## Decisions so far
- 2026-10-31: Fraud threshold is 70 or higher. A score of exactly 70 or 80 goes to the analyst. P10 is corrected (document owner).
- 2026-10-31: Customers who return more than 50 percent of their orders over 90 days go to the fraud analyst, even with a low score. Placement of this rule is undecided (document owner).
