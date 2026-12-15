# Intent: Refund request notifications and status page

Status: DRAFT. Drafted by an AI agent from the requirements draft "Northwind Goods: refund notifications and status page" (points P1-P8). Later changes are logged here with a date and a reason.
Ticket: unknown, see Open questions. Follows: none known.

<!--
Template v0 (ticket #26). Sections follow the playbook's Stage 1 intent: problem, proposed outcome,
affected users and systems, constraints, open questions. Status, ticket, not in scope, decisions and
evidence are this project's additions. Keep the whole file to about one page.
Required: Status, Ticket, Problem, Proposed outcome, Affected users and systems, Constraints,
Not in scope, Open questions. Optional: Evidence, Decisions so far. Delete an optional section if empty.
-->

## Problem
The source does not state the problem. It describes a solution. The inferred problem: a customer who asks for a refund at Northwind Goods has no stated way to see where the request stands. The cost is not given. It is likely repeat contact with support, but this is an assumption.

## Evidence (optional)
None provided. The source is a requirements draft with no data, complaints or support volumes. Strength: opinion.

## Proposed outcome
- A refund request has one of four statuses: Received, Approved, Refunded, Declined.
- A request can also be On hold when the order number cannot be found. This is a fifth state in practice (see Open questions).
- The customer gets an email each time the status changes.
- A status page lists every request and shows its current status. It updates in real time (meaning not defined, see Open questions).
- The status page shows the order number and the date the request was received.
- On hold requests show on the status page with the label "On hold".
- Notification message text is reviewed before launch.
- The status page is easy to understand (no test defined, see Open questions).

## Affected users and systems
- Users: customers who request a refund (receive emails, view the status page). Reviewers of message text (role unknown).
- Systems: an email sending service, a status page (web), and the refund request data store. Which ones exist today is unknown. The order system is involved because the order number lookup decides On hold.

## Constraints
- Everything must run free (project rule). Any paid email or hosting service is out.
- Message text must be reviewed before launch (P5).
- No other limits are given: no deadline, no data rules, no frozen systems. Customer email addresses are personal data. Handling rules are not stated.

## Not in scope
- How refunds are approved, issued or declined. This intent only covers notice and display.
- How the On hold state is resolved or exited.
- Channels other than email and the status page (SMS, push).
- Where each item goes is not decided. Raise tickets if wanted.

## Open questions
- Is On hold a fifth status? P2 lists four, P6 adds a label. (owner: requirements author)
- Who receives an email when a request is put On hold, and does On hold count as a status change under P3? (owner: requirements author)
- What does "real-time" mean in P4: seconds, minutes, or on page reload? (owner: requirements author)
- How does a customer reach their own request on the status page, and how is access controlled so others cannot see it? (owner: requirements author)
- What does "easy to understand" mean in P7, and how is it checked? (owner: requirements author)
- Who reviews the message text, and by what date? (owner: requirements author)
- What is the real problem and cost today? Is there data? (owner: requirements author)
- Is there a ticket number, and do email and status page systems already exist? (owner: requirements author)
- Can a request go from On hold back to Received? What happens if the order number is never found? (owner: settled in plan review)

## Decisions so far (optional)
None.
