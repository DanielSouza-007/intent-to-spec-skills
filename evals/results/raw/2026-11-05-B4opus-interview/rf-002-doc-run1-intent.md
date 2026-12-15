# Intent: Northwind Goods returns and warehouse intake

Status: DRAFT. Drafted by an agent (business analyst interview) from the requester's "returns and warehouse intake (requirements draft)" (P1–P8) and a 10-question interview on 2026-11-05. Later changes are logged here with a date and a reason.
Ticket: # not yet assigned (open question). Follows: none known.

## Problem
Northwind Goods needs a defined process for how a returned item gets from the customer to the warehouse, how it is inspected and how the refund is released (P1). The current requirements draft has gaps and a conflict. P4 says the customer pays return shipping. P7 says return shipping is free for defective items and for orders over 50 dollars. Whether an item is defective is only known at inspection, after the customer has already shipped it. Some sellers ship from their own address, and their returns go back to them instead of the warehouse. The requester does not yet know what the current situation costs or who is most affected.

## Proposed outcome
- 95 percent of returns are inspected within 2 business days of arriving at the warehouse.
- Fewer than 2 percent of inspection results are later corrected. What counts as a correction is still undecided.
- Each returned item has an inspection result recorded as one of: defective, damaged or acceptable.
- The courier tracking number is in the return record once the parcel is scanned.
- The refund is issued only after the inspection is recorded as complete.
- Return shipping is free for defective items and for orders over 50 dollars. All other returns are charged a flat 6 dollars, deducted from the refund.
- Damaged returns go to Lena, the warehouse supervisor. Lena decides between a partial refund for the customer and a courier damage claim.

## Affected users and systems
- Users: customers (they receive a prepaid label, pack the item in a standard box and drop it at a courier counter); warehouse staff (they scan and inspect returns); Lena, warehouse supervisor (damaged returns); partner sellers who ship from their own address (they receive and inspect their own returns, and whether they are covered is undecided); the requester (currently makes the calls).
- Systems: unknown. The requester does not know which systems hold refund requests, return labels, courier tracking scans or inspection records. It is also undecided whether this work is a new system or changes to existing tools. A courier is involved (labels, counter drop-off, tracking numbers, damage claims).

## Constraints
- Return labels are prepaid and valid for 14 days from when the refund request is accepted.
- The flat return shipping charge is 6 dollars. The free-shipping threshold is orders over 50 dollars.
- Inspection result categories are exactly: defective, damaged, acceptable.
- The refund is released only after the inspection is recorded as complete.
- No cost, budget or deadline limits have been given.

## Not in scope
Not yet decided. The requester has not chosen which parts of the returns process stay untouched. Candidates raised in the interview include acceptance of refund requests, refund payout and the courier's own systems. Until this is settled, the agent should not assume any part is in or out beyond what is listed above.

## Open questions
Owner: the requester for all items below, unless noted otherwise. Whether others should hold any of these decisions is itself an open question.
- What does the current problem cost, and who feels it most?
- Are returns to partner sellers who ship from their own address covered?
- What should be built: a new system or changes to existing tools? Which systems hold refund requests, labels, tracking scans and inspection records? (A technical owner is needed. Who that is has not been named.)
- When is the 6-dollar charge settled, and who decides it, given that "defective" is only known at inspection?
- Is "over 50 dollars" measured before or after discounts and tax? How do partial returns count?
- What happens to the refund while Lena reviews a damaged return: held, partial, or something else?
- What happens when a label expires unused, when a parcel ships but never arrives, or when a box contains the wrong item or is missing something?
- What counts as a "correction" to an inspection result, who makes it, and where is the rate measured?
- P5 says "promptly." Is the 2-business-day target the full definition of promptly?
- Who formally accepts this intent, and what is the ticket number?
- Should other people besides the requester hold any of these decisions?

## Decisions so far
- 2026-11-05: Non-free returns pay a flat 6 dollars, deducted from the refund (requester).
- 2026-11-05: Damaged returns go to Lena, the warehouse supervisor, who chooses between a partial refund and a courier damage claim (requester).
- 2026-11-05: Success targets: 95 percent inspected within 2 business days of arrival, and under 2 percent of inspection results corrected (requester).
- 2026-11-05: Partner-seller returns go to the partner's address and are inspected by the partner (requester; coverage by this work still open).
