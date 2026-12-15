# Intent: Northwind Goods returns and warehouse intake

Status: DRAFT. Drafted by an agent (Claude) from the requirements draft "Northwind Goods: returns and warehouse intake" (P1-P8), 2026-10-31. Later changes are logged here with a date and a reason.
Ticket: not given in the source. Follows: none known.

<!--
Template v0 (ticket #26). Sections follow the playbook's Stage 1 intent: problem, proposed outcome,
affected users and systems, constraints, open questions. Status, ticket, not in scope, decisions and
evidence are this project's additions. Keep the whole file to about one page.
Required: Status, Ticket, Problem, Proposed outcome, Affected users and systems, Constraints,
Not in scope, Open questions. Optional: Evidence, Decisions so far. Delete an optional section if empty.
-->

## Problem
The source describes a returns flow but does not state a problem, a cost or an affected count. Inferred: the flow has no single agreed rule for who pays return shipping, and the source contradicts itself on this. An agent cannot build refund logic until that is settled. Wrong rules here mean wrong refund amounts for customers.

## Evidence
Strength: secondhand. The only source is an internal requirements draft. There is no data on return volume, refund errors or inspection delays. These conflicts are in the text:
- P2 says the label is prepaid. P4 says the customer pays shipping and it is deducted from the refund.
- P4 says the customer pays. P7 says shipping is free for defective items and for orders over 50 dollars.
- P5 uses "promptly" with no time limit.
- P6 says damaged returns are escalated, but not to whom or what happens next.
- P8 releases the refund when inspection is complete. It does not say what happens to escalated damaged returns.

## Proposed outcome
Stated in the source:
- An accepted refund request gives the customer a prepaid return label valid for 14 days.
- Warehouse staff record each inspection as defective, damaged or acceptable.
- The courier tracking number is stored in the return record when the parcel is scanned.
- Damaged returns are escalated.
- The refund is issued when the inspection is recorded as complete.
- Return shipping is free for defective items and for orders over 50 dollars.

Inferred, to be confirmed:
- Shipping cost is deducted from the refund only when neither free-return rule applies.

## Affected users and systems
- Users: customers (request a refund, send the item, receive the refund). Warehouse staff (inspect, record the result). Escalation handlers (role unknown).
- Systems: return record, label generation, courier scan data, refund issuing. The source names none of these tools. Which ones exist is unknown.

## Constraints
- Label validity is 14 days.
- The free-return threshold is 50 dollars. Whether this is the order total before or after tax and shipping is unknown.
- Everything built must run free of charge.
- No cost, time or data limits are stated in the source.

## Not in scope
Not stated in the source. Proposed, to be confirmed:
- Deciding whether a refund request is accepted.
- Courier contracts and courier systems beyond reading the tracking number.
- Handling of damaged returns after escalation, until an owner is named.

## Open questions
- Who pays return shipping in the standard case: Northwind (prepaid label) or the customer (deducted)? Is "prepaid" in P2 a loan that is later deducted? (owner: Northwind requirements author)
- Which rule wins when P4 and P7 conflict? Does P7 override P4 fully? (owner: Northwind requirements author)
- Is the 50 dollar threshold measured on the order total, and does it include tax and shipping? (owner: Northwind requirements author)
- Does the 14 days start when the label is issued or when the refund is accepted? What happens to an expired label? (owner: Northwind requirements author)
- What is "promptly" in numbers, for example hours or days after arrival? (owner: warehouse lead)
- Who receives escalated damaged returns, and what outcomes are possible? Is the refund held, reduced or refused? (owner: Northwind requirements author)
- Who decides defective versus damaged, and who pays shipping for a damaged item? (owner: warehouse lead)
- What if no tracking number is scanned, or the item never arrives? (owner: settled in the plan review)
- Ticket number and which existing systems are touched. (owner: person who requested this intent)

## Decisions so far
None.
