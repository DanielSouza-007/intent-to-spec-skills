# Intent: Northwind Goods returns and warehouse intake

Status: DRAFT. Drafted by the intent interviewer from the Northwind Goods returns and warehouse intake requirements draft and a 10-question interview.
Not covered: what goes wrong today and what it costs, evidence, limits, scope boundaries, who checks the success measures and when, who scans parcels and issues refunds.
Ticket: none given.

## Problem
Not stated. The person has not listed what goes wrong today. The draft is meant to write down how returns should work, from the customer sending the item to the warehouse checking it. Some sellers ship straight from their own place, which complicates this.

## Proposed outcome
Success measures:
- 95 percent of returns are inspected within 2 business days of arriving.
- Fewer than 2 percent of inspection results are corrected later.

How returns work when done:
- When a refund request is accepted, the customer receives a prepaid return label. The label is valid for 14 days.
- The customer prints the label, packs the item in a standard box and drops the parcel at a courier counter.
- Return shipping is free if the item is defective or the order is over 50 dollars. Everyone else pays a flat 6 dollars, deducted from the refund.
- When the parcel is scanned, the courier tracking number is copied into the return record.
- Warehouse staff inspect each returned item promptly after it arrives. They record the result as defective, damaged or acceptable.
- A damaged return is escalated to Lena, the warehouse supervisor. Lena decides between a partial refund and a courier damage claim.
- The refund is issued once the inspection is recorded as complete.
- When a seller shipped the order from their own place, the item goes back to the seller's address, not the warehouse. The seller inspects it.

## Affected users and systems
- Users: customers who return items; warehouse staff who inspect; Lena, warehouse supervisor, who handles damaged returns; sellers who ship from their own place and inspect their own returns.
- Systems: prepaid return labels; courier tracking and scanning; the return record (location not decided).

## Constraints
None stated.

## Not in scope
None stated.

## Open questions
- What goes wrong today, for whom, and what does it cost? (owner: draft author)
- How is the refund released when the seller does the inspecting? (owner: draft author)
- When is the refund released after a damaged return goes to Lena? (owner: draft author)
- How is the return shipping charge decided when a defect is only recorded at inspection, after the label is issued? (owner: draft author)
- What happens when the parcel is not dropped at a courier counter within the 14 days? (owner: draft author)
- Where is the return record kept? (owner: draft author)
- What makes a return damaged rather than defective? (owner: draft author)
- Who checks the two success measures, and when? (owner: draft author)
- Who scans the parcel, and who issues the refund? (owner: to be named)
- Does "promptly" in the inspection rule mean the 2 business days in the success measure? (owner: draft author)

## Decisions so far
- Damaged returns go to Lena, who decides between a partial refund and a courier damage claim (draft author).
- Customers who do not get free return shipping pay a flat 6 dollars, deducted from the refund (draft author).
