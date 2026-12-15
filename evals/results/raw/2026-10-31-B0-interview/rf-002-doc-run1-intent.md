# Intent: Returns and warehouse intake

Status: DRAFT. Drafted by an agent from the "Northwind Goods: returns and warehouse intake (requirements draft)" document, 2026-10-31. Later changes are logged here with a date and a reason.
Ticket: #unknown (not given in the source). Follows: none known.

## Problem
The source is a requirements draft. It does not state a problem. It describes the intended return flow: label, shipping, warehouse inspection, refund. Inferred: there is no single agreed definition of this flow, and the draft contradicts itself on shipping cost and on refunds for damaged items. Building from it as written would force an agent to guess.

## Evidence
- Source: one requirements draft with eight numbered points (P1 to P8). Strength: secondhand. No data, incidents or cost figures are given.
- Conflicts found in the draft:
  - P2 says the label is prepaid. P4 says the customer pays shipping, deducted from the refund. P7 says shipping is free for defective items and orders over 50 dollars.
  - P6 says damaged returns are escalated. P8 says the refund is issued once inspection is complete. Nothing says whether a damaged return is refunded.

## Proposed outcome
Asked for (from the draft):
- An accepted refund request produces a prepaid return label valid for 14 days.
- The customer can print the label, pack the item and drop it at a courier counter.
- The courier tracking number is stored in the return record when the parcel is scanned.
- Warehouse staff record each inspection as defective, damaged or acceptable.
- Damaged returns are escalated.
- Return shipping cost is deducted from the refund, except for defective items and orders over 50 dollars.
- The refund is issued once the inspection is recorded as complete.

Inferred (needs confirmation before build):
- A return record exists per return and holds label, tracking number, inspection result and refund status.

## Affected users and systems
- Users: customers (request, ship, receive refund). Warehouse staff (scan, inspect, record). Whoever handles escalations (not named in the source).
- Systems: refund request flow, label generation, courier integration, return record, warehouse scanning and inspection, refund payment. Which of these exist today is unknown.

## Constraints
- Label validity: 14 days.
- Free return threshold: orders over 50 dollars, and all defective items.
- Refund is released only after the inspection is recorded as complete.
- No other cost, data or time limits are given.

## Not in scope
Inferred from the draft. Confirm each one.
- Deciding whether a refund request is accepted. The draft starts after acceptance.
- Courier contracts and label pricing.
- Handling of damaged returns after escalation, until the escalation path is defined.

## Open questions
- Is the label prepaid by Northwind and then deducted from the refund, or does the customer pay at the counter? (owner: product owner, to be named)
- Does the over-50-dollar rule use the order total, the item price, or the total before or after tax and shipping? (owner: product owner)
- Is a damaged return refunded? If yes, in full or reduced? Who decides? (owner: product owner)
- Who receives an escalation, and what must they do or decide? (owner: product owner)
- Is damage judged as caused in transit or by the customer? Does that change the refund? (owner: product owner)
- What does "promptly" mean for inspection? Give a time limit, or settle it in the plan review. (owner: warehouse lead)
- What happens when a label expires after 14 days, or when a parcel never arrives? (owner: product owner)
- Who copies the tracking number: staff or an automatic scan? (owner: warehouse lead)
- Who supplies the "standard box"? What if the item does not fit? (owner: product owner)
- Which systems exist today, and which must be built? (owner: settled in the plan review)
- What is the ticket number, and is this part of a numbered increment? (owner: requester)

## Decisions so far
- 2026-10-31: Draft written without questions. All conflicts are listed as open, none are resolved (agent).
