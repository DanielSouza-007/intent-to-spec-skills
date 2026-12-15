# Intent: Northwind Goods refund reports for the owner

Status: DRAFT. Drafted by the intent interviewer from "Northwind Goods: refund reports for the owner (requirements draft)" and a 10-question interview.
Not covered: limits, not in scope, evidence for the problem, cases the rules do not cover (other than when a refund counts), owner of this intent.
Ticket: not given.

## Problem
Not stated. The store owner could not give a specific example of what goes wrong today and has not written it down. The store owner's accountant keeps asking for refund information. The store owner cannot say exactly what the accountant asks for each time.

## Proposed outcome
- Every Monday, the store owner receives a weekly refund report.
- The weekly report shows the refund rate and the total amount refunded for the week.
- Refund rate = refunded amount divided by revenue for the same period. For a week: that week's refunds divided by that week's revenue.
- Refunds in the report are grouped by reason code.
- A refund counts in the period when it is issued, not when it was requested. A refund requested in one week and issued the next week counts in the later week.
- On the 1st of each month, a monthly summary is sent to the store owner and the accountant. Its content is not decided.
- Reports are sent as a PDF attached to an email.
- The weekly report can be opened only by the store owner. The accountant gets the monthly summary but not the weekly report.

## Affected users and systems
- Users: the store owner receives both reports and reviews them every month. The accountant receives the monthly summary. Ken, the operations manager, follows up on any problem the review finds, within a week.
- Systems: refund records, created when a refund request is submitted. Email, for delivery. A revenue source and a source for the refund issue date are needed; neither is known.

## Constraints
- Access: only the store owner can open the weekly report. The monthly summary also goes to the accountant. (P8 in the input says only the store owner can open the reports; the accountant answer narrows this.)

## Not in scope
Not discussed.

## Open questions
- What goes wrong today that these reports are meant to fix? (owner: store owner)
- How will the store owner judge that the weekly report and monthly summary are working? (owner: store owner)
- Where does the revenue figure for the refund rate come from? (owner: store owner)
- Where does the date a refund is issued come from? The refund records are created when a request is submitted. (owner: store owner)
- What does the monthly summary show? (owner: store owner)
- What does the accountant need from the monthly summary? (owner: store owner, with the accountant)
- "Within a week" for Ken's follow-up: a week from what point? (owner: store owner)
- Who owns this intent? (owner: to be named)
