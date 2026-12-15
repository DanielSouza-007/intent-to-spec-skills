# Intent: Northwind Goods refund reports for the owner

Status: DRAFT. Drafted by the intent interviewer from "Northwind Goods: refund reports for the owner (requirements draft)" and a 10-question interview.
Not covered: cases the rules do not cover, limits, not in scope.
Ticket: not given.

## Problem
The store owner has not named a specific thing that goes wrong today without these reports. They have not written it down and chose not to make one up. Their accountant keeps asking them for this information.

## Proposed outcome
- The owner receives a weekly report every Monday. It shows the refund rate and the total amount refunded for the week.
- The owner and the accountant receive a monthly summary on the 1st of each month. Its content is not decided.
- Refund rate = refunded amount divided by revenue for the same period. For the weekly report, this is the week's refunds over the week's revenue.
- A refund counts in the period when it was issued, not when it was requested. This changes P2, which said reports are built from records created when a request is submitted.
- Each refund is grouped by its reason code in the report (P5). The input does not say whether this applies to the weekly report, the monthly summary, or both.
- Reports are sent as a PDF attached to an email (P7).
- The owner reviews the reports. The input (P4) says reports are reviewed every month. Ken, the operations manager, follows up on any problem within 1 week.
- How the owner will tell the reports are doing what they need is not decided.

## Affected users and systems
- Users: the store owner (receives both reports, reviews them). The accountant (receives the monthly summary only). Ken, operations manager (follows up on problems).
- Systems: email with PDF attachment. The source of the refund records is not decided. The source of the revenue figure is not decided.

## Constraints
- Access: the weekly report goes to the owner only. The monthly summary goes to the owner and the accountant. This changes P8, which said only the owner can open the reports.
- Ken follows up on any problem within 1 week.
- No cost, time or data limits were stated.

## Not in scope
Not stated by the person.

## Open questions
- What problem do these reports solve, and what does it cost today? (owner: store owner)
- How will the owner judge that the reports work? (owner: store owner)
- What does the monthly summary show? (owner: store owner)
- Where does the revenue figure come from? (owner: store owner)
- Where do the refund records, with the date each refund was issued, come from? (owner: store owner)
- Does grouping by reason code apply to the weekly report, the monthly summary, or both? (owner: store owner)
- Which days does the weekly report sent on Monday cover? (owner: store owner)
- What counts as a "problem" in review, and how does Ken learn about it? (owner: store owner)
- Does the owner review weekly reports as they arrive, or only monthly as P4 says? (owner: store owner)
- What should the report show when a period has no revenue or no refunds? (owner: store owner)
