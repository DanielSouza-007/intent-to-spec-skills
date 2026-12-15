# Intent: Returns and warehouse intake process

Status: DRAFT. Drafted by the interviewing agent on 2026-11-05 from the requirements draft "Northwind Goods: returns and warehouse intake" (P1–P8) and a four-question interview with its author. Later changes are logged here with a date and a reason.
Ticket: not yet assigned. Follows: requirements draft P1–P8.

## Problem
The returns process has no single agreed written description. The author wrote P1–P8 to make the steps clear. No specific failure has been named or measured: the author has not identified whether refunds are slow, shipping is charged wrongly or parcels get lost, or how often any of these happen. The draft also contains gaps and conflicts, so staff, customers and partner sellers could each read it differently:
- P4 says the customer always pays return shipping. P7 makes it free for defective items and orders over 50 dollars.
- P5 says "promptly" without a time.
- P8 releases the refund on inspection, but damaged items go to escalation (P6).
- Returns from partner sellers who ship from their own location are not covered.

## Evidence
- Opinion only (author): the steps are unclear enough to need writing down.
- Verified from the draft text: the P4/P7 conflict and the P6/P8 gap listed above.
- No data on refund times, cost errors or lost parcels.

## Proposed outcome
- One written returns process exists that warehouse staff can follow from accepted refund request to refund issued, without asking anyone.
- The process states one unambiguous rule for who pays return shipping, covering both P4 and P7.
- The process states when the refund is released for each inspection result: defective, damaged and acceptable.
- The process states that damaged returns go to Lena (warehouse supervisor), who decides between a partial refund and a courier damage claim.
- The process states whether partner-seller returns are covered. If they are, these returns go to the partner seller's address and the partner inspects them.

## Affected users and systems
- Users: customers returning items; warehouse staff who receive, scan and inspect; Lena, warehouse supervisor, who handles damaged returns; partner sellers who ship from their own location; whoever issues refunds.
- Systems: return labels (prepaid, 14-day validity), courier and tracking numbers, return records, refunds. Which software, if any, is changed is not decided.

## Constraints
- Return labels are valid for 14 days (P2).
- Damaged returns are decided by Lena: partial refund or courier damage claim.
- Partner-seller returns go to the partner seller's address, not the Northwind warehouse, and the partner inspects them.
- The primary deliverable is a written process. Software changes are not committed.

## Not in scope
- How refund requests are accepted, which happens before P2. Goes to a later intent if needed.
- Software or system changes, until the author decides whether they are needed. Would go to a separate intent.
- The courier damage claim procedure itself, after Lena decides to file one. Later intent.

## Open questions
- Which concrete problem, if any, does this fix, and how will we know it improved? (owner: requirements author)
- Who pays return shipping? Does P7 override P4? Is "over 50 dollars" measured on the order total or on the returned items, and how are partial returns of an order over 50 dollars handled? (owner: requirements author)
- Is "defective" judged at inspection? If so, the shipping deduction is only known after inspection. Confirm this. (owner: requirements author)
- Does the refund wait for Lena's decision on damaged returns? (owner: requirements author)
- What time limit does "promptly" mean for inspection (P5)? (owner: requirements author, with Lena)
- In P6, does "scanned" mean the courier scan at the counter or the warehouse scan on arrival? Who copies the tracking number? (owner: requirements author)
- What happens when a label expires after 14 days unused? What counts as a "standard box" (P3)? (owner: requirements author)
- Are partner-seller returns covered by this intent or left for later? If covered, do partners use the same inspection categories and refund trigger? (owner: requirements author)
- Does the process need software changes, and in which system? (owner: requirements author)
- Who accepts this intent, and what ticket number does it get? (owner: requirements author)

## Decisions so far
- 2026-11-05: The main deliverable is a clear written process people can follow. Whether software changes are needed is undecided (requirements author).
- 2026-11-05: Partner-seller returns go to the partner's address, and the partner inspects them (requirements author).
- 2026-11-05: Damaged returns go to Lena, who decides between a partial refund and a courier damage claim (requirements author).
