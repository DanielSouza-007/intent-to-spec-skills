# Intent: Returns rules and warehouse intake

Status: DRAFT. Drafted by an interviewer agent from the Northwind Goods returns and warehouse intake requirements draft and a 4-question interview on 2026-10-31. Later changes are logged here with a date and a reason.
Ticket: #unknown (not given). Follows: none.

<!--
Template v0 (ticket #26). Sections follow the playbook's Stage 1 intent: problem, proposed outcome,
affected users and systems, constraints, open questions. Status, ticket, not in scope, decisions and
evidence are this project's additions. Keep the whole file to about one page.
Required: Status, Ticket, Problem, Proposed outcome, Affected users and systems, Constraints,
Not in scope, Open questions. Optional: Evidence, Decisions so far. Delete an optional section if empty.
-->

## Problem
The returns requirements draft contradicts itself. P2 says the label is prepaid. P4 says the customer pays shipping, deducted from the refund. P7 says shipping is free for some orders. The draft also does not cover items that partner sellers ship from their own place. Without one consistent rule set, no one can build, test or explain how returns work. The cost to Northwind is not known.

## Evidence (optional)
- Verified primary: the draft itself contains the contradictions between P2, P4 and P7. The person confirmed this.
- None yet on real failures or cost. The person has no list of current problems and no cost figures.

## Proposed outcome
- One returns rule set exists with no contradictions between its rules.
- The shipping fee rule is stated once: free for defective items and for orders over 50 dollars; all other returns pay a flat 6 dollars, deducted from the refund.
- The rules cover both paths: returns to the Northwind warehouse, and returns to a partner seller's address.
- For each path, the rules name who inspects the item and who releases the refund.
- Vague terms are replaced with checkable ones (for example "promptly" in P5 and "escalated" in P6).

## Affected users and systems
- Users: the person who owns the draft gives the input. Customers, warehouse staff, partner sellers and whoever releases refunds use the result.
- Systems: the requirements draft. Whether any returns system (label creation, fee, inspection record, refund release) changes is not decided.

## Constraints
- Everything runs free; no spend.
- Known rules to keep: labels valid 14 days; courier tracking number copied into the return record on scan; refund issued only after inspection is recorded complete (P8, for the warehouse path).
- No data on current failures or cost, so the scope cannot be justified by numbers yet.

## Not in scope
- Building or changing a returns system. Not decided; needs a separate decision and ticket or later intent.
- Measuring the current cost of returns problems.

## Open questions
- Should an agent build or change a system, or only fix and document the rules? (owner: person)
- Who releases the refund for partner-seller returns? (owner: person)
- Does the 6 dollar fee apply to partner-seller returns? (owner: person)
- Is the label prepaid by Northwind with the fee deducted later? The draft implies it, but this is not confirmed. (owner: person)
- Defect is known only after inspection. Is the fee deducted at refund time, and refunded back if the item is defective? (owner: person)
- Does "over 50 dollars" exclude an order of exactly 50 dollars? (owner: person)
- What does "promptly" mean in P5 as a time limit, and who receives damaged-return escalations in P6? (owner: person)
- What is the ticket number? (owner: person)
- What goes wrong today and what does it cost? (owner: person, may be settled in the plan review)

## Decisions so far (optional)
- 2026-10-31: Return shipping is free for defective items and orders over 50 dollars; everyone else pays a flat 6 dollars, deducted from the refund (person).
- 2026-10-31: Items shipped by partner sellers go back to the partner's address, and the partner inspects them (person).
