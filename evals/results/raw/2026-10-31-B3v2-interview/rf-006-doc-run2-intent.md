# Intent: Refund reports for the store owner

Status: DRAFT. Drafted by the interviewer agent from the Northwind Goods requirements draft (P1-P8) and a 4-question interview. Later changes are logged here with a date and a reason.
Ticket: #unknown (owner to supply). Follows: none known.

## Problem
The owner of Northwind Goods wants regular reports on refunds. The input does not say what the owner does today. The owner has not worked out what the lack of reports costs in time or money. The accountant also keeps asking the owner for refund figures. The need is real by the owner's own account, but its cost is unknown.

## Evidence
- Secondhand (owner's statement): the accountant repeatedly asks for refund information.
- Not measured: time or money lost today. The owner said they cannot put a number on it.
- The source draft contradicts itself on schedule (weekly in P3, monthly in P6). The owner settled this in the interview: both.

## Proposed outcome
- Every Monday the owner receives a weekly refund report by email, as a PDF attachment.
- On the 1st of each month the owner and the accountant receive a monthly refund summary by email, as a PDF attachment.
- Each report shows the refund rate and the total amount refunded for its period.
- Refund rate is refunded money divided by revenue for the same period.
- Each report groups refunds by reason code.
- The accountant receives the monthly report only, never the weekly one.
- No one else can open the reports.

## Affected users and systems
- Users: the store owner (weekly and monthly reports), the accountant (monthly report only).
- Systems: the refund records created when a refund request is submitted; a revenue source for the same periods (not named in the input); email delivery; PDF generation.

## Constraints
- Everything must run free.
- Only the owner and the accountant (monthly only) may receive or open reports. This extends P8, which said only the owner.
- Refund rate uses money, not order counts.
- Monthly review of problems (P4) is a human process and is not built by this work.

## Not in scope
- The monthly review and follow-up routine in P4. It stays with the owner.
- Reports for anyone other than the owner and the accountant.
- Measuring the current cost of having no reports.

## Open questions
- Which ticket number does this belong to? (owner: person)
- Where does revenue come from? The draft names only refund records as the data source. (owner: person)
- Do refund records include requests that were rejected or are still pending, or only refunds actually paid? This changes the totals. (owner: person)
- What period does each report cover: the previous Monday-to-Sunday week and the previous calendar month? (owner: person)
- What time zone and send time apply? (owner: person)
- What is the accountant's email address, and how is "only they can open it" enforced for email attachments? (owner: person)
- What is the list of reason codes, and how are refunds with no code shown? (owner: person)
- Who accepts this intent? (owner: person)

## Decisions so far
- 2026-10-31: Both a weekly report (Mondays) and a monthly summary (1st of the month). (store owner)
- 2026-10-31: The accountant gets the monthly report only. The owner alone gets the weekly. (store owner)
- 2026-10-31: Refund rate = refunded amount divided by revenue for the same period. (store owner)
