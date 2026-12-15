# Intent: Refund reports for the store owner

Status: DRAFT. Drafted by the intent interviewer from a requirements draft ("Northwind Goods: refund reports for the owner") and a 10-question interview.
Not covered: cases the rules do not cover (for example a refund issued after its period closed, or a period with no revenue), assumptions behind the 8 percent threshold, limits (cost, time), boundaries, who owns this intent.
Ticket: not given. Follows: none given.

## Problem
The store owner does not have a clear view of the refund rate each week. They cannot act when it gets too high. The accountant also keeps asking the owner for this information. The cost of the problem was not stated.

## Proposed outcome
- The owner receives a weekly report every Monday. It shows the refund rate and the total amount refunded.
- The owner receives a monthly summary on the 1st of each month.
- Refund rate = refunded amount divided by revenue for the same period (the week for the weekly report, the month for the monthly summary).
- A refund counts in the period in which it was issued, not the period in which it was requested.
- Reports are sent as a PDF attached to an email.
- Each refund is grouped by its reason code in the report (which report or reports: see Open questions).
- When the weekly refund rate is above 8 percent, Ken (operations manager) follows up within a week.
- The accountant receives the monthly report and does not receive the weekly report.

## Affected users and systems
- Users: the store owner reviews the reports. The accountant receives the monthly report. Ken follows up on problems; whether Ken receives or opens a report is not decided.
- Systems: refund records, created when a refund request is submitted. The source of revenue figures and the source of the date a refund was issued are not known.

## Constraints
- Refund rate threshold: above 8 percent in any week.
- Revenue must cover the same week or month as the refunds.
- The draft says only the store owner can open the reports. This conflicts with the accountant receiving the monthly report (see Open questions).

## Not in scope
Nothing was stated by the person.

## Open questions
- Which system holds the revenue figure for each week and month? (owner: store owner)
- Where does the date a refund was issued come from, and what does the system record? (owner: store owner)
- Does Ken receive or open either report? (owner: store owner)
- Who may open or receive each report, given P8 says only the store owner can open them? (owner: store owner)
- How will the owner tell that the reports are working? (owner: store owner)
- Which days make up a "week" for the weekly report? (owner: to be named)
- Does the reason-code grouping appear in the weekly report, the monthly summary, or both? (owner: to be named)
- P4 says reports are reviewed every month and problems are followed up. How does this relate to the weekly 8 percent follow-up by Ken? (owner: store owner)
- What happens to a refund issued after its period's report was sent, and to a period with no revenue? (owner: to be named)
- What is out of scope for this intent? (owner: to be named)
