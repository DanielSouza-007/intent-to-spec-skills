# Intent: Returns inspection and refund release

Status: DRAFT. Drafted by agent from the requirements draft "Northwind Goods: returns and warehouse intake" and a 4-question interview, 2026-10-31. Later changes are logged here with a date and a reason.
Ticket: unknown. Follows: none known.

## Problem
Returned items from Northwind-fulfilled orders are inspected and refunded under a process that has no stated speed or accuracy target. The draft says staff inspect "promptly" (P5) and releases the refund only after inspection is complete (P8). Slow or wrong inspections delay refunds and may cause wrong refund decisions. The person has no data on how often this happens today, who is hurt most, or what triggered this draft.

## Evidence (optional)
None. The person has no numbers or complaints collected. The problem statement above is inferred from the draft and the targets, not verified.

## Proposed outcome
- 95 percent of returned items that reach the Northwind warehouse are inspected within 2 business days of arrival.
- Fewer than 2 percent of inspection results (defective, damaged, acceptable) are corrected later.
- Refunds are issued only after the inspection is recorded as complete.

## Affected users and systems
- Users: warehouse staff record inspection results. Customers wait for refunds. Finance issues refunds (assumed, not confirmed).
- Systems: the return record, the courier tracking number field, the inspection result field, and the refund release step. Specific tools are not named in the draft.
- Partner sellers who ship from their own location are not affected by warehouse inspection. Their returns go to the partner address and the partner inspects them.

## Constraints
- The draft states these current rules: labels valid 14 days (P2), customer pays return shipping unless the item is defective or the order is over 50 dollars (P4, P7), damaged returns are escalated (P6). It is not confirmed whether they are frozen.
- No budget, deadline or data limits were given.

## Not in scope
- Partner-seller returns, which are inspected by the partner and not the Northwind warehouse. Where they go instead is not decided.
- Whether return labels (P2, P3) and shipping cost (P4, P7) are in or out is undecided. See Open questions.

## Open questions
- Are return labels and shipping cost rules in scope, or only inspection and refund release? (owner: person)
- What triggered this draft, and what goes wrong today? Is there any data on inspection time or corrected results? (owner: person)
- P4 says the customer pays return shipping and it is deducted from the refund. P2 says the label is prepaid. P7 says returns are free for defective items and orders over 50 dollars. How do these fit together? (owner: person)
- Is the 2 business days measured from parcel arrival, from courier scan, or from delivery to the dock? (owner: person)
- What does "corrected later" mean, and who can correct a result? (owner: person)
- Where are damaged returns escalated to, and does escalation pause the 2-day clock? (owner: person)
- Should partner-seller returns have any target or visibility on Northwind's side, such as refund timing? (owner: person)
- What is the ticket number? (owner: person)

## Decisions so far (optional)
- 2026-10-31: Partner-seller returns go to the partner address and are inspected by the partner (person).
- 2026-10-31: Targets are 95 percent inspected within 2 business days and under 2 percent of results corrected later (person).
