# Intent: Refund notifications and status page

Status: DRAFT. Drafted by an AI interviewer on 2026-10-31 from the Northwind Goods requirements draft (P1-P8) and a four-question interview. Later changes are logged here with a date and a reason.
Ticket: unknown (owner: person). Follows: none known.

## Problem
Customers who ask Northwind Goods for a refund need to know where their request stands. The draft describes emails and a status page for this. It does not say what happens today or what the lack of this costs. The current process and the cost are unknown.

## Evidence
None provided. The person has not measured how many support emails or calls come in about refund status. The need is stated in the requirements draft only (secondhand, no data).

## Proposed outcome
- A refund request has five statuses: Received, Approved, Refunded, Declined and On hold.
- A request is put On hold when the order number cannot be found.
- The customer gets an email on each status change. Whether On hold sends an email is not decided.
- The status page shows every request with its current status, including the label On hold.
- The status page shows the order number and the date the request was received.
- A status change shows on the status page within 1 minute. Instant is not required.
- The status page is easy to understand. This is not yet testable (see Open questions).
- All notification message text is reviewed before launch.

## Affected users and systems
- Users: customers who request a refund (they receive the emails and use the status page). Staff who change request statuses are not described in the draft.
- Systems: an email sending service, a status page, and the system that holds refund requests. That system is unknown. How customers reach the status page is not decided.

## Constraints
- Status changes must appear on the status page within 1 minute.
- Message text must be reviewed before launch.
- French support will be needed later. Launch language is assumed to be English.
- Everything must run free.

## Not in scope
- French messages and French status page. Later, no ticket yet.
- Anything about how refunds are approved or paid. The draft only covers notifications and display.

## Open questions
- Which system holds the refund requests today? (owner: person)
- How does a customer reach the status page: email link, account login, or order number lookup? (owner: person)
- Does On hold send an email? (owner: person)
- Who reviews the message text, and by what date? (owner: person)
- What does "easy to understand" mean in a way someone can check? (owner: person)
- How many support contacts about refund status arrive each week? Needed to judge the benefit. (owner: person)
- What is the ticket number, and who accepts this intent? (owner: person)
- "Real-time updates for every request" in P4 conflicts with the 1 minute limit given in the interview. Confirm that 1 minute is the rule. (owner: person)

## Decisions so far
- 2026-10-31: On hold is a fifth status, so the list in P2 is incomplete (person).
- 2026-10-31: Maximum delay from status change to status page is 1 minute (person).
