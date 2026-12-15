# Intent: Refund notifications and status page

Status: DRAFT. Drafted by an agent from the Northwind Goods requirements draft (P1-P8), 2026-10-31. Later changes are logged here with a date and a reason.
Ticket: #unknown (see Open questions). Follows: none known.

<!--
Template v0 (ticket #26). Sections follow the playbook's Stage 1 intent: problem, proposed outcome,
affected users and systems, constraints, open questions. Status, ticket, not in scope, decisions and
evidence are this project's additions. Keep the whole file to about one page.
Required: Status, Ticket, Problem, Proposed outcome, Affected users and systems, Constraints,
Not in scope, Open questions. Optional: Evidence, Decisions so far. Delete an optional section if empty.
-->

## Problem
The source gives no problem statement. It only describes the wanted result. Inferred, not stated: a customer who asks for a refund at Northwind Goods has no clear way to learn where the request stands. The cost is not given.

## Evidence
None provided. No complaints, ticket counts or support data. Strength: none. The problem above is an inference from the requirements.

## Proposed outcome
- A refund request has a status. The source lists four: Received, Approved, Refunded, Declined. It also describes On hold (P6), which makes five. See Open questions.
- The customer gets an email each time the status changes (P3).
- A status page shows every request with its order number and the date it was received (P4, P8).
- A request put On hold because the order number cannot be found shows the label On hold on the status page (P6).
- Notification message text is reviewed before launch (P5).
- A first-time visitor can read the status page and tell the state of their request. The source says "easy to understand" (P7) but gives no test. A test is needed.

## Affected users and systems
- Users: customers who request a refund (they receive the emails and read the page). Staff who approve, decline or hold requests are implied but not named.
- Systems: an email sender, a status page, and a store of refund requests. None are named in the source. Whether they exist today is unknown.

## Constraints
- Messages must be reviewed before launch (P5).
- Everything runs free (user rule). No paid email or hosting service without approval.
- No other constraints are given: no deadline, budget, data rules or frozen systems.

## Not in scope
- How a request is approved, declined or refunded. The source covers only what the customer sees.
- Payment processing of the refund itself.
- How the order number is looked up or fixed after a hold. This goes to a later intent if wanted.

## Open questions
- Is On hold a fifth status? P2 says four, P6 adds a fifth. (owner: requirements author)
- Does On hold, and Received, trigger an email? P3 says every change. (owner: requirements author)
- What does "real-time" mean in P4: instant, within a minute, or on page reload? (owner: requirements author)
- How does a customer reach the page and prove it is their request? Account login, email link or order number lookup? This is a privacy risk. (owner: requirements author)
- Who reviews the message text, and what counts as approved? (owner: requirements author)
- What test shows "easy to understand"? (owner: requirements author)
- What is the ticket number? (owner: requirements author)
- Does an On hold request ever leave that state, and does the customer get told what to do? (owner: requirements author)
- What shows on the page when an On hold request has no valid order number, given P8 requires one? (owner: requirements author)
- Which email and hosting tools exist today, and are they free? (settled in the plan review)

## Decisions so far
- 2026-10-31: Status left as DRAFT. No one has accepted it (agent).
