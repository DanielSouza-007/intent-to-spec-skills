# Intent: Returns and warehouse intake

Status: DRAFT. Drafted by the intent interviewer from the Northwind Goods returns and warehouse intake requirements draft and an 8-question interview.
Not covered: when the 14 days start; what counts toward the 50 dollar order value; where the return record is kept; evidence for the problem; boundaries.
Ticket: not given. Follows: none given.

## Problem
Not stated. The author wrote the draft to get the return process written down in one place. The author could not name what goes wrong today. Who is affected and what it costs were not given.

## Proposed outcome
- When a refund request is accepted, the customer gets a prepaid return label, valid for 14 days.
- The customer prints the label, packs the item in a standard box and drops the parcel at a courier counter.
- For items from Northwind Goods stock, the parcel goes to the Northwind Goods warehouse. Staff inspect it and record the result as defective, damaged or acceptable.
- The courier tracking number is copied into the return record when the parcel is scanned.
- Damaged returns go to Lena, the warehouse supervisor. She decides between a partial refund and a courier damage claim.
- For items from partner sellers who ship from their own place, the parcel goes to the partner seller's address. The partner inspects it.
- Return shipping is free for defective items and for orders over 50 dollars. All other customers pay a flat 6 dollars, deducted from the refund.
- The refund is issued once the inspection is recorded as complete.
- Target: 95 percent of returns are inspected within 2 business days. Fewer than 2 percent of inspection results are corrected later.

## Affected users and systems
- Users: customers (send the return); warehouse staff (inspect); Lena, warehouse supervisor (decides on damaged returns); partner sellers (inspect their own returns).
- Systems: the return record, courier tracking, the prepaid label. Where the return record lives was not given.

## Constraints
- Labels are valid for 14 days.
- Flat 6 dollar return shipping fee, deducted from the refund, unless the item is defective or the order is over 50 dollars.

## Not in scope
Not stated.

## Open questions
- Who checks the 95 percent and 2 percent targets? (owner: the draft's author)
- Who accepts a refund request, and what rules decide it? (owner: the draft's author)
- What happens when a parcel is dropped off after the 14-day label has expired? (owner: the draft's author)
- How is an item known to be defective before inspection, so the shipping fee can be decided? (owner: the draft's author)
- For partner seller returns, what must happen before Northwind Goods issues the refund, and how does Northwind Goods know the partner has finished? (owner: the draft's author)
- What specific problems with returns exist today, and what do they cost? (owner: to be named)
