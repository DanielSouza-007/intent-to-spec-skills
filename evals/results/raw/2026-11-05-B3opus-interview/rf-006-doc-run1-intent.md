# Intent: Northwind Goods refund reports for the owner

Status: DRAFT. Drafted by an AI agent on 2026-11-05 from the owner's requirements draft ("Northwind Goods: refund reports for the owner", P1–P8) and an 8-question interview with the owner. Later changes are logged here with a date and a reason.
Ticket: #TBD. Follows: Northwind Goods refund reports requirements draft (P1–P8).

## Problem
The store owner has no regular view of how much money goes out in refunds compared with sales, or why refunds happen. The owner's accountant keeps asking for refund figures, so the owner has to answer those requests separately. The owner has not measured what this costs today in time or money.

## Evidence (optional)
- The accountant repeatedly asks the owner for refund information (secondhand, from the owner in the interview).
- No figures exist yet on time spent or money lost (owner's statement).

## Proposed outcome
- Every Monday, the owner receives a weekly refund report as a PDF attached to an email.
- On the 1st of each month, the owner and the accountant receive a monthly refund summary as a PDF attached to an email.
- Each report shows the total amount refunded and the refund rate, where refund rate = amount refunded ÷ sales revenue for the same period.
- Only refunds that were actually issued count toward the totals and the rate. Submitted requests that were not issued do not count.
- Each report groups refunds by reason code.
- When the refund rate for any week is above 8 percent, the system does something visible about it. What it does is still open.
- The owner can use the reports for a monthly review. Ken, the operations manager, follows up on any problem found within one week.

## Affected users and systems
- Users: store owner (receives weekly and monthly reports, does the monthly review); accountant (receives monthly summary only); Ken, operations manager (follows up on problems within a week; may receive alerts, not decided).
- Systems: refund records and sales revenue data (source system not yet identified); email delivery; PDF generation.

## Constraints
- Weekly reports go to the owner only. The accountant must not receive the weekly report.
- The monthly summary goes to the owner and the accountant, and to no one else.
- Delivery format is a PDF attached to an email (P7).
- Refund rate is measured by amount refunded ÷ revenue, not by count of refunds ÷ count of orders.
- Only issued refunds count.
- No cost, budget, or deadline constraints have been stated yet.

## Not in scope
- Measuring the current cost of the problem. The owner may revisit this later.
- Ken's follow-up process itself. The reports support it but do not manage it. Any task tracking belongs in a separate ticket.
- Any report recipients beyond the owner and the accountant.

## Open questions
- Where do the refund records and sales revenue data live (for example Shopify, Stripe, a spreadsheet, or a database), and how will the report get them? (owner: store owner)
- What should happen when the weekly refund rate goes above 8 percent: an immediate email alert, a highlight in Monday's report, or both? And who receives it: the owner, Ken, or both? (owner: store owner)
- How does the accountant get the monthly summary: email only, or also access to open reports themselves? (owner: store owner)
- Should rejected or pending requests appear anywhere in the reports, for example as a separate count, or be left out entirely? (owner: store owner)
- How are partial refunds, and refunds issued in a different period from the original sale, assigned to a week or month? (settled in plan review)
- What does the monthly summary contain beyond the monthly rate, total, and reason codes, for example a week-by-week breakdown? (owner: store owner)
- What is the list of reason codes, and where are they recorded? (owner: store owner)
- What do "Monday" and "the 1st" mean in practice: time of day, time zone, and whether the period runs Monday to Sunday? (settled in plan review)
- How is P8 "only the store owner can open the reports" enforced now that the accountant receives the monthly summary? For example, are the PDFs password-protected? (owner: store owner)

## Decisions so far (optional)
- 2026-11-05: Reports are both weekly (every Monday) and monthly (summary on the 1st), resolving the conflict between P3 and P6 (store owner).
- 2026-11-05: The accountant receives the monthly summary but not the weekly report (store owner).
- 2026-11-05: Only issued refunds count toward totals and rate (store owner).
- 2026-11-05: Refund rate = amount refunded ÷ revenue for the same period (store owner).
- 2026-11-05: Owner reviews reports monthly. Ken follows up on problems within a week. The system must act when the weekly rate is above 8 percent (store owner).
