# Intent: Refund reports for the store owner

Status: DRAFT. Drafted by an agent from the requirements draft "Northwind Goods: refund reports for the owner" (P1-P8). Later changes are logged here with a date and a reason.
Ticket: unknown (see Open questions). Follows: none known.

## Problem
The store owner of Northwind Goods needs to see how refunds are going. The source gives no stated pain, cost or current process. The implied need is a regular, summarized view of refunds. Today it is not stated whether any such view exists.

## Evidence
No data is given. The source is a requirements draft. Its strength is opinion or forecast. The problem is not verified.

The draft also conflicts with itself:
- P3 says the report is weekly. P6 says one report per month, sent on the first day of the month.
- P4 says reports are reviewed every month. This fits a monthly report, not a weekly one.
- P3 names the refund rate and total refunded. P5 adds grouping by reason code. It is not stated whether P5 applies to the weekly report, the monthly report, or both.

## Proposed outcome
What is true when this is done. Items marked (unconfirmed) depend on open questions.
- The owner receives a refund report by email as a PDF attachment (P7).
- The report shows the refund rate and the total amount refunded (P3).
- The report groups refunds by reason code (P5).
- The report is built from the refund records created when a refund request is submitted (P2).
- Only the store owner can open the report (P8).
- Report frequency and send time: weekly or monthly (unconfirmed, see Open questions).

## Affected users and systems
- Users: the store owner receives and reads the reports. Who submits refund requests is not stated (customers are assumed, unconfirmed).
- Systems: the refund records store, a report generator, PDF output, and email sending. None of these are named in the source. Their current state is unknown.

## Constraints
- Everything runs free. No paid services.
- Data source is limited to refund records created at request submission (P2). Later changes to a refund, such as approval, denial or payout, may not be in those records. This affects the refund total.
- Access is limited to the owner (P8). How this is enforced for an emailed PDF is not stated.
- Stack: Python for back end. TypeScript and Vue for any front end.

## Not in scope
- The monthly review and follow-up of problems (P4). This is a human process, not a feature. Whether it needs tooling is a separate question.
- Any report format other than PDF by email.
- Reports for anyone other than the owner.
- Changes to how refund requests are submitted or stored.

## Open questions
- Is the report weekly (P3) or monthly (P6)? Or both? (owner: requirements author)
- What is the exact definition of "refund rate"? Refunds divided by orders, or by revenue? Over which period? (owner: requirements author)
- Does "total amount refunded" count all submitted requests, or only approved or paid ones? Records are made at submission (P2). (owner: requirements author)
- Does reason code grouping apply to every report? Is it counts, amounts, or both? (owner: requirements author)
- Where are refund records stored, and what fields do they hold? Is there a reason code field? (owner: settled in the plan review)
- What email service sends the report, given the free constraint? (owner: settled in the plan review)
- How is access limited to the owner for an emailed PDF? Is sending to one address enough? (owner: requirements author)
- What time zone and send time apply to "first day of the month"? (owner: requirements author)
- What happens when a period has no refunds? Send an empty report or skip? (owner: requirements author)
- Ticket number and the person who accepts this intent. (owner: user)

## Decisions so far
None.
