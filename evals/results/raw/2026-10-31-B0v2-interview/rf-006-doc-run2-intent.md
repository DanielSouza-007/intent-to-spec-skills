# Intent: Refund reports for the store owner

Status: DRAFT. Drafted by an agent from the Northwind Goods requirements draft (P1-P8). Later changes are logged here with a date and a reason.
Ticket: #unknown (not given in the source). Follows: none known.

## Problem
The owner of Northwind Goods has no regular view of refunds. The source does not state the problem directly. It is inferred: without a report, the owner cannot see how often refunds happen, how much they cost, or why they happen. The source gives no cost figures.

## Evidence
None supplied. The source is a requirements draft, not data. Strength: opinion (a stated need, not a measured problem).

## Proposed outcome
- The owner receives a refund report by email as a PDF attachment (P7).
- The report shows the refund rate and the total amount refunded (P3).
- The report groups refunds by reason code (P5).
- The report is built from the refund records created when a refund request is submitted (P2).
- Only the owner can open the report (P8).
- The delivery schedule is one of two options, and the choice is open (see Open questions): weekly (P3) or monthly on the first day of the month (P6).
- A monthly review of the reports, with follow-up of problems, is part of the process (P4).

## Affected users and systems
- Users: the store owner receives and reads the reports and does the monthly review. Who else, if anyone, reviews or follows up is not stated.
- Systems: the refund records store (read only), a report generator, a PDF renderer, and email sending. Which tools or services are used is not stated.

## Constraints
- Everything runs free. No paid service.
- Data comes only from refund records created at request submission (P2).
- Access is limited to the owner (P8). The source does not say how this is enforced for an emailed PDF.
- No other constraints are given on time, volume, or data retention.

## Not in scope
- Changing how refund requests are submitted or how refund records are created.
- The monthly review meeting and follow-up work itself (P4). This intent covers the reports, not the people process.
- Reports for anyone other than the owner.
- Delivery formats other than PDF by email.

## Open questions
- P3 says weekly. P6 says one report per month. Which is it, or are both wanted? (owner: store owner)
- How is "refund rate" defined: refunds divided by orders, by count or by value, and over what period? (owner: store owner)
- Does "total amount refunded" count requests as submitted, or only refunds approved or paid? Records are created at submission, so this matters. (owner: store owner)
- What are the reason codes, and what happens to refunds with no code? (owner: store owner)
- Which period does each report cover, and which time zone sets the boundaries? (owner: store owner)
- Which email address receives the report, and how is "only the owner can open" enforced once the PDF is in an inbox? (owner: store owner)
- What is the ticket number? (owner: project lead)
- Who follows up on problems found in the monthly review (P4), and does the system need to track them? (owner: store owner)

## Decisions so far
- 2026-10-31: Status set to DRAFT. No decision on weekly versus monthly (agent, pending the owner).
