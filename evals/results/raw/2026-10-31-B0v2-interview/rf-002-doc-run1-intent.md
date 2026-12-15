# Intent: Returns and warehouse intake

Status: DRAFT (2026-10-31). Drafted by an agent from the Northwind Goods "returns and warehouse intake" requirements draft (P1-P8). Later changes are logged here with a date and a reason.
Ticket: not given (see Open questions). Follows: none known.

## Problem
The source describes a return process but does not say what is wrong with it today. The problem is therefore not stated. What the source does show is that the rules for return shipping cost contradict each other (P4 against P7). An agent cannot build the cost logic until that is settled. The cost of the missing problem statement is unknown.

## Evidence
- Strength: secondhand. One requirements draft, no data, no incident, no metrics.
- The draft's rules conflict. P4 says the customer always pays return shipping, deducted from the refund. P7 says return shipping is free for defective items and for orders over 50 dollars.
- Several rules use undefined terms: "promptly" (P5), "standard box" (P3), "escalated" (P6).

## Proposed outcome
What is true when this is done, as written in the source:
- An accepted refund request gives the customer a prepaid return label that is valid for 14 days.
- When the courier scans the parcel, its tracking number is in the return record.
- Every returned item has one recorded inspection result: defective, damaged or acceptable.
- Damaged returns are escalated.
- The refund is issued once the inspection is recorded as complete.
- Return shipping cost is charged or waived by one clear rule. The rule is not yet known (Open questions, 1).

## Affected users and systems
- Users: customers (request the refund, print the label, ship the parcel). Warehouse staff (inspect items, record results). Whoever handles escalations (not named).
- Systems: the return record, the label service, the refund process, and courier tracking. None are named in the source, so which existing systems are touched is unknown.

## Constraints
- Label validity is 14 days.
- The 50 dollar threshold is in dollars. Whether it is order total before or after tax, discounts and shipping is not stated.
- Cost: everything runs free (project rule). Paid courier or label services are out unless approved.
- No deadline, data-retention or privacy rules are given.

## Not in scope
The source lists nothing as out of scope. Inferred, to be confirmed:
- How a refund request is accepted or rejected (it comes before this flow).
- Payment-provider mechanics of the refund itself.
- Restocking or resale of accepted items.

## Open questions
1. Which shipping rule wins? P4 says the customer always pays. P7 says it is free for defective items and for orders over 50 dollars. Is the label prepaid by Northwind and then deducted only when not free? (owner: requirements author)
2. What is the ticket number for this work? (owner: requirements author)
3. What problem or goal is this meant to fix? (owner: requirements author)
4. What does "promptly" mean in P5? Give a time limit. (owner: warehouse lead)
5. Does the 14 days start when the label is issued or when the refund is accepted? What happens to a return after the label expires? (owner: requirements author)
6. Who scans the parcel in P6: the courier or the warehouse? (owner: requirements author)
7. Where do damaged returns go, who handles them, and does damage change or block the refund in P8? (owner: requirements author)
8. Is the item defective, damaged or acceptable when it arrives broken? Who decides if the damage happened in transit? (owner: warehouse lead)
9. Is the 50 dollar threshold on the order total before or after tax, discounts and shipping? (owner: requirements author)
10. What is a "standard box" in P3, and does it matter to the system? (owner: settled in plan review)
11. What are the exact out-of-scope items? (owner: settled in plan review)
