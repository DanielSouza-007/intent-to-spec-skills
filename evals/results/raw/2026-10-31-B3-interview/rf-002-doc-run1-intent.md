# Intent: Returns and warehouse intake

Status: DRAFT. Drafted by an agent from the Northwind Goods returns requirements draft (P1-P8) and a 3-question interview. Later changes are logged here with a date and a reason.
Ticket: #unknown. Follows: the requirements draft "Northwind Goods: returns and warehouse intake".

<!--
Template v0 (ticket #26). Sections follow the playbook's Stage 1 intent: problem, proposed outcome,
affected users and systems, constraints, open questions. Status, ticket, not in scope, decisions and
evidence are this project's additions. Keep the whole file to about one page.
Required: Status, Ticket, Problem, Proposed outcome, Affected users and systems, Constraints,
Not in scope, Open questions. Optional: Evidence, Decisions so far. Delete an optional section if empty.
-->

## Problem
No problem is stated yet. The owner wrote down how returns work today and has not decided what is wrong or what should change. The only complication named is that some partner sellers ship straight from their own address. For those orders, returns go to the partner, and the partner inspects the item. The draft does not cover this path.

## Evidence (optional)
- Secondhand: the owner says partner-shipped returns go to the partner address and are inspected by the partner.
- None found: the owner cannot name an order where this went wrong and knows of no other problems.
- The draft has internal conflicts (see Open questions). These are verified from the text, but they are not shown to have caused harm.

## Proposed outcome
Not decided. No result can be checked until the owner names a problem.

## Affected users and systems
- Users: customers who request refunds, warehouse staff who inspect items, partner sellers who ship direct, and whoever handles escalated damaged returns.
- Systems: return record, courier tracking, return labels, refund issuing.

## Constraints
None stated. Current rules in the draft: labels valid 14 days, inspection before refund, free returns for defective items and orders over 50 dollars.

## Not in scope
Nothing excluded yet. Nothing should be built or changed until the problem is named.

## Open questions
- What is wrong with returns today, and what should be different? (owner: requester)
- What happens on a partner-shipped return: who inspects, who records the result, and when is the refund released? P8 assumes the warehouse records inspection. (owner: requester)
- P2 says the label is prepaid. P4 says the customer pays shipping, deducted from the refund. P7 says returns are free for defective items and orders over 50 dollars. Which rule is correct, and does P4 apply to all other orders? (owner: requester)
- What does "promptly" in P5 mean as a time limit? (owner: requester)
- Who receives an escalated damaged return in P6, and what do they do? (owner: requester)
- Is a ticket number assigned for this work? (owner: requester)

## Decisions so far (optional)
- 2026-10-31: No build scope is set. The intent stays DRAFT until the problem is named (agent, from interview).
