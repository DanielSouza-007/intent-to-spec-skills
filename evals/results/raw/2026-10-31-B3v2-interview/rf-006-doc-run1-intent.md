# Intent: Refund reports for the store owner

Status: DRAFT. Drafted by Claude agent from the Northwind Goods requirements draft (P1-P8) and a 3-question interview, 2026-10-31. Later changes are logged here with a date and a reason.
Ticket: #unknown. Follows: none.

## Problem
The store owner of Northwind Goods has no regular report on refunds. The owner cannot see the refund rate, the amount refunded, or the reasons for refunds without building the numbers by hand. The accountant asks the owner for the same data, so the owner relays it. The source document also contradicts itself on schedule (weekly in P3, monthly in P6) and on access (owner-only in P8, but the accountant needs the monthly data).

## Evidence (optional)
- Secondhand, from the owner: the accountant keeps asking for this data.
- No refund or order data has been checked yet.

## Proposed outcome
- Every Monday the owner receives a weekly report with the refund rate and the total amount refunded, grouped by reason code.
- On the 1st of each month the owner receives a monthly summary with the same measures, grouped by reason code.
- On the 1st of each month the accountant receives the monthly summary. The accountant never receives the weekly report.
- Each report is a PDF attached to an email (P7, assumed to apply to both reports).
- Figures come from the refund records created when a refund request is submitted (P2).
- Nobody else can open the reports.

## Affected users and systems
- Users: the store owner reads both reports and reviews them monthly. Ken (operations manager) follows up on problems within a week. The accountant receives the monthly report only.
- Systems: the refund records store, a report generator, a scheduler, and email delivery. Exact tools are not yet known.

## Constraints
- Everything must run free of charge.
- Access is restricted: the owner always, the accountant for the monthly report only.
- Reports use only the existing refund records.

## Not in scope
- The review and follow-up process itself (owner review, Ken's one-week follow-up). It stays a human process.
- Changes to how refund requests are submitted or recorded.
- Reports for anyone other than the owner and the accountant.

## Open questions
- How is the refund rate defined (refunds divided by orders, or by sales), and where does the order data come from? (owner: store owner)
- How does the accountant receive the monthly report: the same email, a separate email, or a shared folder? (owner: store owner, undecided)
- Does Ken need to see the reports or the problem list to follow up? P8 says owner-only. (owner: store owner)
- Which period does the weekly report cover (previous Monday to Sunday?), and which time zone and send time apply? (owner: store owner)
- Does the monthly summary cover the previous calendar month? Assumed yes. (owner: store owner)
- Ticket number. (owner: store owner)

## Decisions so far (optional)
- 2026-10-31: Send both a weekly report (Mondays) and a monthly summary (1st of the month) (store owner).
- 2026-10-31: The owner reviews the reports; Ken follows up on problems within a week (store owner).
- 2026-10-31: The accountant gets the monthly report only, not the weekly report. This overrides owner-only access in P8 (store owner).
