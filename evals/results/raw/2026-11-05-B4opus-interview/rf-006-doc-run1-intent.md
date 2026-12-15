# Intent: Northwind Goods refund reports for the owner

Status: DRAFT. Drafted by agent from the owner's requirements draft ("Northwind Goods: refund reports for the owner", P1–P8) and an interview with the store owner on 2026-11-05. Later changes are logged here with a date and a reason.
Ticket: #TBD (not given). Follows: Northwind Goods refund reports requirements draft (P1–P8).

## Problem
The store owner cannot see quickly enough when refunds start getting out of hand, so they cannot act fast when that happens. The owner's accountant also keeps asking for refund information that is not readily available. The cost in time or money of not having this information has not been worked out.

## Evidence
- Owner's own statement that they want to catch rising refunds quickly (opinion, primary).
- Owner reports that the accountant repeatedly asks for this information (secondhand).
- No data on current refund levels or the cost of missing them was provided.

## Proposed outcome
- Every Monday the owner receives a weekly report showing, for that week, the refund rate and the total amount refunded, with refunds grouped by reason code.
- On the 1st of each month the owner and the accountant receive a monthly summary of the previous month. The accountant does not receive the weekly report.
- Refund rate = amount refunded ÷ revenue for the same period.
- A refund counts in the period (week or month) in which it was actually issued, not when the customer requested it, and not in the period the original order was paid.
- When the weekly refund rate is above 8 percent, that week is flagged, and Ken (operations manager) follows up within one week.
- Reports are delivered as a PDF attached to an email.
- Success check (owner's words): a refund spike is caught in the week it happens, and Ken is already following up within a week. No further measure has been defined.

## Affected users and systems
- Users: store owner (receives and reviews both reports); accountant (receives the monthly summary only); Ken, operations manager (follows up when the weekly rate is above 8 percent; whether he receives or can open the reports is undecided).
- Systems: source of refund records and revenue figures (unknown); email delivery; PDF generation.

## Constraints
- Must not change how refunds are approved or issued.
- Refunds must be counted by date issued.
- The accountant must not receive the weekly report.
- Delivery format: PDF attached to an email.

## Not in scope
- Any change to how refunds are approved or issued.
- No other exclusions have been defined yet (owner has not listed any); see Open questions.

## Open questions
- Which system or file holds refund records (including issue date and reason code) and revenue figures? The draft (P2) says records are created when a request is submitted, but refunds must count when issued — does the source record the issue date? (owner: store owner)
- How is "revenue" defined (for example gross or net of discounts, tax, shipping)? (owner: store owner, with accountant)
- What days make up a reporting week, and in which time zone are weeks and months cut off? (owner: store owner)
- How should the weekly rate and the 8 percent check behave in a week with little or no revenue? (owner: store owner)
- What does the monthly summary contain, and what does the accountant specifically need from it? Does it also include the 8 percent check and reason-code grouping? (owner: store owner, with accountant)
- Should there be a separate alert beyond the Monday report when the weekly rate exceeds 8 percent, and to whom? (owner: store owner)
- Should Ken receive or be able to open the reports, and is there anyone who must not see them? This replaces draft P8 ("Only the store owner can open the reports"), which no longer holds. (owner: store owner)
- How does Ken learn that a week has been flagged, and how is his follow-up recorded? (owner: store owner, with Ken)
- What reason codes exist, and where is that list maintained? (owner: store owner)
- What does the monthly review in draft P4 ("reviewed every month and any problems are followed up") involve beyond the owner reviewing the reports? (owner: store owner)
- What else is explicitly out of scope (for example a live dashboard, reports for other people)? (owner: store owner)
- What does missing this information currently cost in time or money? (owner: store owner)

## Decisions so far
- 2026-11-05: Weekly report every Monday plus a monthly summary on the 1st; replaces draft P3/P6 conflict (store owner).
- 2026-11-05: Accountant receives the monthly summary only (store owner).
- 2026-11-05: Refund rate = refunded amount ÷ revenue for the same period; threshold is above 8 percent in any week (store owner).
- 2026-11-05: Refunds count in the period they were issued, even if the order was paid earlier (store owner).
- 2026-11-05: Ken follows up within one week when the threshold is exceeded (store owner).
- 2026-11-05: The work must not change how refunds are approved or issued (store owner).
