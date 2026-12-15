# Intent: Refund reports for the owner

Status: DRAFT. Drafted by the intent interviewer from the requirements draft "Northwind Goods: refund reports for the owner" and an 8-question interview.
Not covered: limits (cost, time), boundaries, where reason codes come from, how a week is defined, what "act" means at the 8 percent threshold.
Ticket: none given. Follows: none.

## Problem
Not stated. The store owner wants to see refund numbers regularly and to know whether refunds are under control. What goes wrong today without this was not answered.

## Proposed outcome
- The owner receives a weekly report every Monday. It shows the refund rate and the total amount refunded.
- The owner receives a monthly summary on the 1st of each month.
- Refund rate is the refunded amount divided by revenue for the same period.
- A refund counts in the period when it was issued, not when it was requested.
- Each refund is grouped by its reason code in the report.
- Reports are sent as a PDF attached to an email.
- The accountant receives the monthly report, not the weekly one.
- Success measure: not decided. The owner wants to look at the numbers and see whether refunds are under control. The owner acts if the weekly refund rate goes above 8 percent.

## Affected users and systems
- Users: the store owner receives and reviews the reports. Ken, the operations manager, follows up on any problem within a week. The accountant receives the monthly report.
- Systems: refund records created when a request is submitted. The source of the revenue figure is not decided.

## Constraints
- Only the store owner can open the reports (draft P8). The accountant also needs the monthly report. The draft does not say how these fit together.

## Not in scope
Not stated.

## Open questions
- What goes wrong today with refunds that the reports should fix? (owner: store owner)
- Where does the revenue figure for the refund rate come from? (owner: store owner)
- How are denied and pending requests treated in the refund total and rate? (owner: store owner)
- Do the refund records hold the date a refund was issued? (owner: to be named)
- How does the accountant get the monthly report: sent directly or forwarded by the owner? How does this fit with "only the store owner can open the reports"? (owner: store owner)
- How will the owner measure after a few months that the reports work? (owner: store owner)
- What does the owner do when the weekly refund rate goes above 8 percent? (owner: store owner)
- How is a week defined for the weekly report? (owner: to be named)
- What is out of scope? (owner: to be named)

## Decisions so far
- 2026-11-03: Weekly report on Mondays plus monthly summary on the 1st (store owner).
- 2026-11-03: Refunds count by issue date, not request date (store owner).
- 2026-11-03: Accountant gets the monthly report only (store owner).
- 2026-11-03: Store owner reviews reports. Ken follows up on problems within a week (store owner).
