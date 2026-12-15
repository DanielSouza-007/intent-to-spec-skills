# Intent: Refund reports for the store owner

Status: DRAFT. Drafted by the interviewer agent from the Northwind Goods requirements draft (P1-P8) and a two-question interview on 2026-10-31. Later changes are logged here with a date and a reason.
Ticket: #TBD (number not given). Follows: none known.

## Problem
The store owner has no regular, trusted view of refunds. The owner needs to see how many refunds happen and how much money they cost. The owner's accountant keeps asking for the same figures, so the owner has to supply them by hand. The cost of the current manual process is not stated.

## Proposed outcome
- Every Monday the owner receives a weekly refund report. It shows the refund rate and the total amount refunded.
- On the 1st of each month the owner receives a monthly summary report.
- On the 1st of each month the accountant receives the same monthly report. The accountant does not receive the weekly report.
- Refunds are grouped by reason code in the reports (which reports: see open questions).
- Each report is a PDF attached to an email.
- Reports are built from the refund records created when a refund request is submitted.
- Only the owner and, for the monthly report, the accountant can open a report.

## Affected users and systems
- Users: the store owner (receives both reports, reviews them monthly). The accountant (receives the monthly report only).
- Systems: the refund records store, a report generator, a scheduler, and email delivery. Exact tools are not chosen yet.

## Constraints
- Data source is the refund records created at request submission. No other source is named.
- Access is limited to the owner and the accountant (monthly only). This changes P8, which said owner only.
- Everything must run free of charge.
- Keep to what the draft states. Reason-code and report-content details are not yet settled.

## Not in scope
- Sending the weekly report to the accountant or anyone else.
- Formats other than PDF by email.
- Changing how refund requests are submitted or how records are created.
- The monthly review process itself (P4) is a human activity. See open questions.

## Open questions
- What is the ticket number? (owner: person)
- How is the refund rate defined, and what is the denominator (orders, revenue, or something else)? (owner: person)
- What does the monthly summary contain? The same figures as the weekly report, or more? (owner: person)
- Does the reason-code grouping (P5) apply to the weekly report, the monthly report, or both? (owner: person)
- What period does the weekly report cover (for example the previous Monday to Sunday)? What period does the monthly report cover? (owner: person)
- What time zone and send time apply to the Monday and 1st-of-month sends? (owner: person)
- What is the accountant's email address, and how is it stored and kept private? (owner: person)
- Who performs the monthly review (P4), and does the system need to support it, for example by flagging problems? Or is it a human process only? (owner: person)
- What happens when a period has no refunds, or the send fails? (owner: settled in plan review)

## Decisions so far
- 2026-10-31: Send both a weekly report (Mondays) and a monthly report (1st of month). This resolves the conflict between P3 and P6 (person).
- 2026-10-31: The accountant receives the monthly report only, not the weekly one (person).
