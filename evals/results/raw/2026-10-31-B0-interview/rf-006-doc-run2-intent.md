# Intent: Owner refund reports

Status: DRAFT. Drafted by an agent from the requirements draft "Northwind Goods: refund reports for the owner" (P1-P8), 2026-10-31. Later changes are logged here with a date and a reason.
Ticket: #unknown (not given in the input). Follows: none known.

## Problem
The store owner has no regular report on refunds. Refund records exist, created when a request is submitted, but nobody summarizes them. The owner cannot see how many refunds are happening, how much money goes out, or why customers ask for them. The cost of the gap is not stated in the input.

## Evidence
- The input is a requirements draft (P1-P8). It is secondhand and gives no data on refund volume, amounts or past problems.
- The draft contradicts itself on frequency. P3 says weekly. P6 says one report per month, sent on the first day. Both cannot be true as written.
- The draft says "refund rate" (P3) without defining it.
- Strength: opinion or plan, not verified.

## Proposed outcome
- The owner receives a refund report on a fixed schedule. The frequency is not settled (see Open questions).
- The report shows the refund rate and the total amount refunded for the period.
- The report groups refunds by reason code.
- The report is built only from the refund records created when a request is submitted.
- The report is a PDF attached to an email.
- Only the store owner can open the report.

## Affected users and systems
- Users: the store owner receives and reads the reports. No one else gets access. P4 implies someone follows up on problems found in a monthly review. The input does not say who.
- Systems: the refund records store, a report builder, a scheduler, PDF generation, and email delivery. Names and locations of these are not given.

## Constraints
- Data source is limited to refund records created at request submission (P2).
- Access is limited to the store owner (P8). Report files and email must not reach anyone else.
- Everything runs free. No paid services.
- Delivery format is a PDF attached to an email (P7).

## Not in scope
- The monthly review and follow-up process (P4). It is a human process, not a feature. Needs its own owner and ticket if wanted.
- Creating or changing refund records or the refund request flow.
- Reports for anyone other than the owner.
- Dashboards or on-demand reports. Not asked for.

## Open questions
- Is the report weekly (P3) or monthly (P6)? Or both? (owner: store owner)
- How is "refund rate" defined? For example refunds divided by orders, or by sales amount, over which period? (owner: store owner)
- Which reason codes exist, and how are refunds with a missing or unknown code shown? (owner: store owner)
- What counts as a refund: requested, approved, or paid out? Records are made at submission, so rejected or pending requests may be included by mistake. (owner: store owner)
- Which timezone and period boundaries apply? For example, does "first day of the month" cover the previous calendar month? (owner: store owner)
- Which email address receives the report, and which service sends it at no cost? (owner: store owner, settled in plan review)
- How is "only the owner can open" enforced for a PDF in email? For example, a password on the PDF, or trust in the mailbox. (owner: store owner, settled in plan review)
- What happens in a period with no refunds, or when the send fails? (owner: settled in plan review)
- Ticket number and related intents. (owner: store owner)
