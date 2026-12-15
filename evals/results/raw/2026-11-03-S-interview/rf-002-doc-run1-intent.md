# Intent: Northwind Goods returns and warehouse intake

Status: DRAFT. Drafted by the intent interviewer from the "Northwind Goods: returns and warehouse intake (requirements draft)" and an 8-question interview.
Not covered: what happens when a return label expires after 14 days, who scans the parcel, where the return record is kept, who owns this intent, any limits on cost or time, and what is out of scope.
Ticket: not given. Follows: none given.

## Problem
The person could not name a problem that exists today. They have not written down what goes wrong. The draft is meant to set out how returns should work, from the customer to the warehouse. Some sellers ship straight from their own place, which complicates returns.

## Proposed outcome
- When a refund request is accepted, the customer receives a prepaid return label, valid for 14 days.
- The customer prints the label, packs the item in a standard box and drops the parcel at a courier counter.
- Warehouse staff inspect each returned item and record it as defective, damaged or acceptable.
- 95 percent of returns are inspected within 2 business days of arriving.
- Fewer than 2 percent of inspection results are corrected later.
- The courier tracking number is copied into the return record when the parcel is scanned.
- A return recorded as damaged is escalated to Lena, the warehouse supervisor. She decides between a partial refund and a courier damage claim.
- The refund is issued once the inspection is recorded as complete.
- Return shipping is free for defective items and for orders over 50 dollars. Everyone else pays a flat 6 dollars, deducted from the refund.
- For orders shipped by a partner seller, the return goes to the partner's address and the partner inspects the item.

## Affected users and systems
- Users: customers (send the item), warehouse staff (inspect), Lena (handles damaged returns), partner sellers (receive and inspect their own returns), the courier.
- Systems: the return record and courier tracking. The person did not name the system that holds the return record.

## Constraints
- Return labels are valid for 14 days.
- The refund waits for the recorded inspection.
- Return shipping rules and the flat 6 dollar charge are as stated under Proposed outcome.

## Not in scope
Nothing stated by the person.

## Open questions
- What goes wrong today with returns and warehouse intake? (owner: the requirements author)
- How does Northwind learn the result of a partner seller's inspection before it issues the refund? (owner: to be named)
- How is the shipping cost settled, free or deducted, when the label is sent before inspection? The person assumes it is settled at inspection. (owner: to be named)
- What rules do staff use to tell defective, damaged and acceptable apart? (owner: to be named)
- Who accepts a refund request, and what do they go by? (owner: to be named)
- Who owns this intent? (owner: to be named)
