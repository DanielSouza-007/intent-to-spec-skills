# Intent: Refund reports for the store owner

Status: DRAFT. Drafted by an agent from the Northwind Goods requirements draft (P1-P8) and an interview with the owner.
Ticket: # (not given). Follows: none.

## Problem
The store owner of Northwind Goods wants regular reports on refunds. The owner acts when the weekly refund rate goes above 8 percent, and the operations manager (Ken) follows up on problems within a week. The owner also says the accountant keeps asking for this information. What goes wrong today without the reports, and what it costs, has not been stated (see Open questions).

## Evidence
None provided. The owner has not described a current failure or cost. The only supporting remark is secondhand: the accountant keeps asking the owner for this information.

## Proposed outcome
- A weekly report reaches the owner every Monday.
- A monthly summary reaches the owner on the 1st of each month.
- Both reports show the refund rate and the total amount refunded.
- Refund rate = refunded amount divided by revenue for the same period (money refunded over money sold; not request or order counts).
- A refund counts in the period in which it was issued, not the period in which it was requested.
- Each refund is grouped by its reason code in the report (P5). The draft does not say whether this applies to the weekly report, the monthly summary, or both.
- Reports are sent as a PDF attached to an email (P7).
- The accountant receives the monthly report only, not the weekly one.
- Only the store owner can open the weekly report. The monthly report is also opened by the accountant (P8 conflicts; see Open questions).

## Affected users and systems
- Users: the store owner (receives both reports and reviews them monthly); Ken, the operations manager (follows up on problems within a week); the accountant (receives the monthly report).
- Systems: the refund records created when a refund request is submitted (P2) and a source of revenue figures. Which system or file holds them is unknown. Email is used for delivery.

## Constraints
- Delivery format is PDF attached to an email.
- The weekly cadence is Mondays and the monthly cadence is the 1st of the month.
- Access is restricted: the draft says only the owner can open the reports, and the owner now wants the accountant to receive the monthly report.
- The 8 percent threshold applies to the weekly rate. Whether it applies to the monthly summary is undecided.
- Whether the data source records the date each refund was issued is unknown. The period rule depends on it.

## Not in scope
- Anything beyond the contents listed above, until the owner decides what else each report shows.
- Automatic alerts or actions on the 8 percent threshold, until the owner decides what the system should do.

## Open questions
- What problem or cost do the reports address today? (owner)
- How will the owner judge in a few months whether the reports work? (owner)
- What else, if anything, should the weekly report and the monthly summary each show beyond the refund rate and total refunded? (owner)
- Which exact days does the weekly report cover (for example the previous Monday to Sunday)? Does the monthly summary cover the previous calendar month? (owner)
- What time zone and delivery time apply? (owner)
- How are refunds that are requested but not yet paid out, and refunds that are rejected, treated in the refund rate and total? (owner)
- Which system or file holds the sales, revenue and refund records, and does it show the date each refund was issued? (owner, to find out who knows)
- What should the system do when a week goes above 8 percent (flag in the report, separate alert, nothing), and who receives it? Does 8 percent also apply to the monthly summary? (owner)
- In what form should the accountant receive the monthly report (same PDF or other)? How does this reconcile with P8, which says only the owner can open reports? (owner)
- What counts as a "problem" in the monthly review (P4)? (owner)
- Who has the final say on the undecided points above? (owner to name; not yet decided)
- P3 and P6 in the draft conflict (weekly vs one per month). The owner has said both are wanted, so the draft should be corrected. (owner)

## Decisions so far
- 2026-11-05: Both a weekly report (Mondays) and a monthly summary (1st of the month) are wanted (owner).
- 2026-11-05: Refund rate is refunded amount divided by revenue for the same period (owner).
- 2026-11-05: A refund counts in the period when it was issued (owner).
- 2026-11-05: The owner acts when the weekly refund rate exceeds 8 percent; Ken follows up on problems within a week (owner).
- 2026-11-05: The owner does the monthly review (owner).
- 2026-11-05: The accountant gets the monthly report, not the weekly one (owner).
