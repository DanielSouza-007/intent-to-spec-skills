# Intent: Returns and warehouse intake

Status: DRAFT. Drafted by the interviewer from the requirements draft "Northwind Goods: returns and warehouse intake" (P1-P8) and a three-question interview. Later changes are logged here with a date and a reason.
Ticket: #unknown. Follows: none known.

## Problem
There is no single written description of how a returned item moves from the customer to inspection and refund. The author wants the steps in one place. What goes wrong today, and who it hits hardest, is not known. Partner sellers add a second flow: their items go back to the partner's own address, and the partner inspects them. How that flow differs is not worked out.

## Evidence (optional)
None. The author could not name a specific failure, cost or affected group. The source is a requirements draft, which is opinion, not data.

## Proposed outcome
- When a refund request is accepted, the customer gets a prepaid return label that is valid for 14 days.
- The customer can return an item by printing the label, packing it in a standard box and dropping it at a courier counter.
- Return shipping is free for defective items and for all orders over 50 dollars. Free shipping wins over the fee.
- Every other return pays a flat 6 dollars, deducted from the refund.
- The courier tracking number is copied into the return record when the parcel is scanned.
- Warehouse staff record each inspection as defective, damaged or acceptable.
- Damaged returns are escalated.
- The refund is issued only after the inspection is recorded as complete.

## Affected users and systems
- Users: customers give the return request and ship the item. Warehouse staff inspect and record the result. Partner sellers inspect their own returns.
- Systems: the return record, the label service, courier tracking, and the refund process. Exact systems are not named in the draft.

## Constraints
- Flat 6 dollar fee, and the free-shipping rules above, are settled.
- Label validity is 14 days.
- No budget, deadline or frozen-system limits were given.

## Not in scope
- Changes to the partner-seller flow (label, packing, inspection, refund release). It needs its own intent once the author has worked it out.
- Fixing any specific failure. None has been identified yet.

## Open questions
- What goes wrong today, and who does it hit hardest? (owner: draft author)
- How do label, packing and refund release change for partner sellers, and who pays for their returns? (owner: draft author)
- A defective result is only known at inspection, but the label is issued before it. Is the 6 dollars deducted at refund release, after the result is known? (owner: draft author)
- Does "over 50 dollars" use the order total or the returned item's price when only part of an order is returned? (owner: draft author)
- What does "promptly" mean for inspection, as a number of days? (owner: draft author)
- Who receives an escalated damaged return, and what do they do with it? (owner: draft author)
- What happens when a label expires after 14 days? (owner: draft author)
- What is the ticket number? (owner: draft author)

## Decisions so far (optional)
- 2026-10-31: Free shipping applies to defective items and orders over 50 dollars. All others pay a flat 6 dollars from the refund (draft author).
- 2026-10-31: Partner sellers ship from their own address and inspect their own returns. Details deferred (draft author).
