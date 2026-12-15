# Intent: Refund reports for the store owner

Status: DRAFT. Drafted by an interviewing agent from the Northwind Goods refund reports requirements draft (P1-P8) and a two-question interview on 2026-10-31. Later changes are logged here with a date and a reason.
Ticket: # not yet assigned (see Open questions). Follows: none known.

## Problem
The owner of Northwind Goods has no regular view of refunds. The requirements draft gave two conflicting schedules (weekly in P3, monthly in P6) and said only the owner may open reports (P8). The accountant also keeps asking the owner for this data, which costs the owner time and adds manual steps.

## Evidence
- Requirements draft P1-P8: secondhand, written by the owner or a delegate.
- Owner statement in interview: the accountant keeps asking for this data. Secondhand, not measured.

## Proposed outcome
- Every Monday the owner receives a weekly report with the refund rate and the total amount refunded.
- On the 1st of each month the owner receives a monthly summary.
- On the 1st of each month the accountant receives the same monthly summary.
- The accountant never receives the weekly report.
- Each report groups refunds by reason code.
- Each report is a PDF attached to an email.
- Reports are built from the refund records created when a refund request is submitted.

## Affected users and systems
- Users: the store owner (weekly and monthly reports); the accountant (monthly report only).
- Systems: the refund records store, a report generator, a scheduler, and outbound email.

## Constraints
- Reports use only the refund records created at request submission (P2).
- Delivery is PDF by email (P7).
- Only the owner and the accountant may receive or open reports. The accountant sees monthly reports only. This amends P8.
- Everything runs free. No paid services.

## Not in scope
- Weekly report access for the accountant. Excluded by decision.
- Any other recipients.
- Acting on problems found in review (P4). The review is a human process, not a system feature.

## Open questions
- What is the ticket number? (owner: person)
- How is "refund rate" defined: refunds divided by orders, or by revenue, and over which period? (owner: person)
- Which time zone and time of day for the Monday and 1st-of-month sends? (owner: person)
- What does the monthly summary contain beyond the weekly content, and which period does it cover (the previous calendar month)? (owner: person)
- What is the accountant's email address, and how is it stored and changed? (owner: person)
- How is "only the owner can open" enforced for a PDF in email, for example a password or no enforcement beyond the recipient list? (owner: settled in plan review)
- P4 says reports are reviewed monthly and problems followed up. Who reviews, and does the system need to support it? (owner: person)
- Do the refund records already contain a reason code on every record? (owner: settled in plan review)

## Decisions so far
- 2026-10-31: Send both a weekly report (Mondays) and a monthly summary (1st of month) (person).
- 2026-10-31: The accountant receives the monthly report only, not the weekly (person).
