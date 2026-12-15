# Intent: Northwind Goods returns and warehouse intake

Status: DRAFT. Drafted by the intent interviewer from "Northwind Goods: returns and warehouse intake (requirements draft)" (P1 to P8) and a 10-question interview.
Not covered: assumptions and evidence, limits, boundaries (not in scope), owner of this intent, the conflict between P4 and P7.
Ticket: none given.

## Problem
Not stated. The person has not yet pinned down what goes wrong today. The draft's stated purpose (P1) is to describe how a returned item travels from the customer to the Northwind Goods warehouse and how it is checked. Some sellers ship straight from their own place, and the person says this complicates returns.

## Proposed outcome
Success measures:
- 95 percent of returns are inspected within 2 business days of arriving.
- Fewer than 2 percent of inspection results are corrected later.

Results, from the draft and the interview:
- When a refund request is accepted, the customer receives a prepaid return label. The label is valid for 14 days (P2).
- The customer prints the label, packs the item in a standard box and drops the parcel at a courier counter (P3).
- The customer pays the return shipping cost, and it is deducted from the refund (P4).
- Return shipping is free for defective items and for all orders over 50 dollars (P7).
- Warehouse staff inspect each returned item after it arrives and record the result as defective, damaged or acceptable (P5).
- The courier tracking number is copied into the return record when the parcel is scanned (P6).
- A damaged return goes to Lena, the warehouse supervisor. She decides between a partial refund and a courier damage claim (P6 and interview).
- The refund is issued once the inspection is recorded as complete (P8).
- Items from sellers who ship from their own place go back to the seller's own address, not to the warehouse. The seller inspects them. P5 does not fit these returns as written.

## Affected users and systems
- Users: customers who return items; warehouse staff who inspect; Lena, warehouse supervisor, who decides on damaged returns; sellers who ship from their own place and inspect their own returns.
- Systems: return label, courier and courier tracking number, return record, refund. The tools that hold the return record and issue the refund are not decided.

## Constraints
None stated.

## Not in scope
None stated.

## Open questions
- What goes wrong today, for whom, and what it costs. (owner: author of the requirements draft)
- Who checks the two success measures, and when. (owner: to be named)
- How a seller who inspects a return tells Northwind Goods the result, so the refund can be released. (owner: to be named)
- Which of the rules in P2 to P8 apply to returns that go back to a seller's own address. (owner: author of the requirements draft)
- What happens to the customer's refund while Lena decides on a damaged return. (owner: author of the requirements draft)
- What makes an item "damaged" instead of "defective" in P5. (owner: author of the requirements draft)
- Which tools or systems hold the return record and issue the refund. (owner: author of the requirements draft)
- What happens to the return and the refund when the parcel is not dropped at a courier counter within the 14 days the label is valid. (owner: author of the requirements draft)
- Who accepts a refund request before the label is sent (P2). (owner: author of the requirements draft)
- P4 says the customer pays return shipping; P7 says it is free for defective items and orders over 50 dollars. Which rule applies when, and what applies to an order of exactly 50 dollars. Not asked in the interview. (owner: to be named)
