# Intent: Returns and warehouse intake

Status: DRAFT. Drafted by an AI agent from the "Northwind Goods: returns and warehouse intake (requirements draft)" document (P1-P8). Later changes are logged here with a date and a reason.
Ticket: unknown, see Open questions. Follows: none known.

## Problem
The draft describes the return flow from refund approval to refund payout. It does not state what fails today. The problem below is inferred, not stated.
- The draft contradicts itself on who pays return shipping. Staff, customers and any builder cannot tell what the correct charge is.
- Inspection timing, damage handling and label expiry are vague or missing. Returns can stall, and refunds can be released wrongly or late.
- Cost to Northwind Goods is not given.

## Evidence
- Strength: secondhand. The only source is the draft. No data on return volumes, delays or disputes was provided.
- Conflict 1: P2 says the label is prepaid. P4 says the customer pays shipping, deducted from the refund. P7 says shipping is free for defective items and for orders over 50 dollars.
- Conflict 2: P4 says the cost is always deducted. P7 says it is sometimes free.
- Vague: P5 "promptly" has no time limit. P6 "escalated" has no recipient. P7 "over 50 dollars" has no definition of the amount.

## Proposed outcome
What is true when this is done. Each item can be checked once the open questions are answered.
- One written shipping-cost rule exists, with no contradiction between label, deduction and free-return conditions.
- An accepted refund request produces a return label that is valid for 14 days.
- A returned parcel, once scanned, has its courier tracking number stored in the return record.
- Each returned item has an inspection result of defective, damaged or acceptable in its return record.
- A damaged return is escalated to a named person or queue.
- A refund is issued only after the inspection is recorded as complete.
- The refund amount reflects the agreed shipping-cost rule.

## Affected users and systems
- Users: customers (request a return, print the label, ship the item). Warehouse staff (scan parcels, inspect, record results). Whoever receives escalations (unknown). Whoever issues refunds (unknown).
- Systems: return record, label generation, courier tracking, refund processing, order data (for the 50 dollar test). None of these is named in the draft. Their current state is unknown.

## Constraints
- Labels are valid for 14 days (P2).
- Customers use a standard box and a courier counter drop-off (P3).
- Refund release depends on a completed inspection record (P8).
- Everything must run free, with no paid services.
- No budget, deadline or data rules were given.

## Not in scope
The draft states no exclusions. Assumed out of scope until confirmed: refund approval rules (the flow starts after acceptance), courier contracts, and restocking or resale of returned items.

## Open questions
- Who pays return shipping? Pick one reading: (a) the label is prepaid and the cost is recovered from the refund, except when free; (b) the customer buys their own label. (owner: requirements author)
- Does "over 50 dollars" include tax and shipping? Is it per order or per item? Which currency? (owner: requirements author)
- If an item is both defective and under 50 dollars, is shipping free? (P7 says yes.) Confirm. (owner: requirements author)
- How long may inspection take after arrival? (owner: warehouse lead)
- Who receives escalated damaged returns, and does the refund wait for the outcome? (owner: requirements author)
- What happens to a refund when the result is damaged or defective? Full, partial or none? (owner: requirements author)
- What happens when the 14-day label expires? Is a new label issued? (owner: requirements author)
- What is the ticket number, and which existing systems hold the return record and refund process? (owner: project lead)
- Is anything out of scope beyond the assumptions above? (owner: project lead)

## Decisions so far
None.
