# Intent: Refund notifications and status page

Status: DRAFT. Drafted by an agent from the Northwind Goods requirements draft (P1-P8) and a 4-question interview. Later changes are logged here with a date and a reason.
Ticket: none yet. Follows: none.

## Problem
The draft does not say what goes wrong today. It describes the emails and the status page a customer sees after asking for a refund. The implied problem is that customers cannot see where their refund request stands. This is inferred, not stated by the owner. The cost is not known.

## Evidence
None given. The draft is a requirements list. No data, complaints or support volumes were provided.

## Proposed outcome
- A refund request has five statuses: Received, Approved, Refunded, Declined and On hold.
- A request is put On hold when its order number cannot be found.
- The customer gets an email on each status change. Whether On hold sends an email is undecided.
- The status page shows every request with its current status, its order number and the date it was received.
- The status page reflects a status change within 1 minute.
- On hold requests show the label "On hold" on the status page.
- Notification messages are reviewed before launch.
- At least 9 of 10 test customers can state their refund status within 10 seconds of looking at the status page.

## Affected users and systems
- Users: customers who ask for a refund see the emails and the status page. The owner decides when it is done.
- Systems: the email sending, the status page and the refund request records. Specific tools and services are not named in the draft.

## Constraints
- Status changes must show on the status page within 1 minute.
- Message text must be reviewed before launch.
- The 9 of 10 customers in 10 seconds test must pass before the work is done.
- French will be needed later. The design should not block it.

## Not in scope
- French emails and French status page. Later, no ticket yet.

## Open questions
- Should the On hold status send an email? (owner: owner)
- Must the page update on screen without a reload, or is it enough that it shows the current status when opened? (owner: owner)
- What goes wrong today, and what does it cost? (owner: owner)
- Who reviews the notification messages, and what do they check? (owner: owner)
- How does a customer reach their own request on the status page, and how is access controlled? (owner: owner)
- What happens to an On hold request once the order number is found? (owner: owner)
- Ticket number. None exists yet. (owner: owner)

## Decisions so far
- 2026-10-31: On hold is a real fifth status. The list in P2 is incomplete (owner).
- 2026-10-31: "Real-time" means a status change shows within 1 minute (owner).
- 2026-10-31: The owner decides when the work is done (owner).
- 2026-10-31: "Easy to understand" means 9 of 10 test customers state their refund status within 10 seconds (owner).
