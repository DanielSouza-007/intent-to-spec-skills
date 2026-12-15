# Intent: Returns and warehouse intake

Status: DRAFT. Drafted by an agent from the owner's requirements draft (P1-P8) and a 7-question interview. Later changes are logged here with a date and a reason.
Ticket: not given. Follows: none.

## Problem
Northwind Goods wants returned items checked consistently and refunds released at the right time. The owner does not have figures on how bad things are today. They cannot say whether late refunds, wrong inspection results, unnoticed damage or customer confusion about costs hurts most. Some sellers ship directly from their own location, which complicates the return path.

## Evidence
- No baseline data exists (owner: "I don't have figures on how bad things are today"). The problem statement is the owner's view, not measured.
- The targets below are the owner's own goals, not measured results.

## Proposed outcome
- 95% of returns are inspected within 2 business days of the parcel arriving at the warehouse.
- Fewer than 2% of inspection results are corrected later.
- Each inspected item is recorded as defective, damaged or acceptable, and the refund is issued once the inspection is recorded as complete.
- Damaged returns are sent to Lena (warehouse supervisor), who decides between a partial refund and a courier damage claim.
- The courier tracking number is copied into the return record when the parcel is scanned.

What the agent should build or change is not decided (see Open questions).

## Affected users and systems
- Users: customers (request returns, ship parcels, receive refunds), warehouse staff (inspect and record results), Lena (decides on damaged returns), the owner (approves this intent and makes most rule decisions), partner sellers (inspect their own returns, if in scope).
- Systems: the return record, the courier tracking data, and the refund process. Where records live today is unknown.

## Constraints
- A prepaid return label is issued when a refund request is accepted and is valid for 14 days.
- Return shipping is a flat 6 dollars, deducted from the refund. It is free for defective items and for all orders over 50 dollars.
- The customer packs the item in a standard box and drops it at a courier counter.
- "Promptly" means within 2 business days of the parcel arriving.
- No budget, deadline or technology constraints were given.

## Not in scope
- Nothing is confirmed out of scope. Partner-seller returns (sent to the seller's address and inspected by the partner, not the Northwind warehouse) are undecided; see Open questions.

## Open questions
- Should partner-seller returns be covered by this work? (owner)
- What starts and stops the 2-business-day clock exactly (e.g. warehouse scan until result recorded)? (owner)
- What happens to returns that miss the 2-day window? (owner)
- Who judges "defective" when the customer first requests the return, before inspection? (owner)
- If inspection later finds an item defective, is the 6 dollar deduction refunded? (owner)
- What is the partial refund amount for damaged items, and when is the refund released for them, given that refund release depends on inspection being complete? (owner, with Lena if the owner chooses)
- What should the agent build or change (new tool, change to an existing system, report)? (owner)
- Where do return records, inspection results and refunds live today? (owner)
- Should Lena or anyone else weigh in on the warehouse-side decisions? (owner)
- Not covered by the input: is the 50 dollar threshold measured on the order total before or after tax and discounts? What happens when the 14-day label expires or the customer ships late? (owner)

## Decisions so far
- 2026-11-05: Promptly means within 2 business days of arrival (owner).
- 2026-11-05: Damaged returns go to Lena, who chooses between a partial refund and a courier damage claim (owner).
- 2026-11-05: The owner approves this intent before anything is built (owner).
