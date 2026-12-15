# Intent: Refund email notifications and status page

Status: DRAFT. Drafted by an agent from the Northwind Goods requirements draft (P1-P8) and a five-question interview. Later changes are logged here with a date and a reason.
Ticket: none yet. Follows: no earlier intent or file named.

## Problem
A customer who asks for a refund needs to know where the request stands. This intent defines the emails and the status page that tell them. What customers get today is not known, and what the gap costs is not known.

## Evidence
None. The person has not looked at the current customer experience and has not measured support contacts, lost trust or time. The problem is assumed, not verified.

## Proposed outcome
- A refund request has five statuses: Received, Approved, Refunded, Declined and On hold.
- The customer gets one email on every status change. This includes one when a request goes into On hold and one when it leaves On hold.
- The status page shows every request. A status change appears on it within 1 minute.
- For each request the page shows the order number and the date the request was received.
- An On hold request appears with the label "On hold". A request goes On hold when its order number cannot be found.
- Notification message text is reviewed before launch.
- The status page is easy to understand. No test for this exists yet (see Open questions).

## Affected users and systems
- Users: customers who ask for a refund receive the emails and read the page. Staff who put requests On hold or change statuses are implied but not named.
- Systems: an email sender, a status page and the store of refund requests. None are named in the draft.

## Constraints
- A status change must show on the page within 1 minute.
- Message text must be reviewed before launch.
- No budget, deadline or technology limit is stated.

## Not in scope
- French messages and French status page. Wanted later. No ticket or later intent yet.

## Open questions
- Must the page update on screen without a reload, or is showing the current status on open or refresh enough? (owner: person)
- What is the ticket number, and does this follow an earlier intent? (owner: person)
- What do customers receive today, and what goes wrong? (owner: person)
- Who reviews the message text before launch? (owner: person)
- What test shows the page is "easy to understand"? (owner: person)
- How does a customer reach their page, and who may see which request? (owner: person)
- What order number does the page show for an On hold request, since the order number could not be found? (owner: person)
- Who can put a request On hold or release it, and what happens next after a release? (owner: person)

## Decisions so far
- 2026-10-31: On hold is a fifth status. The list in P2 is incomplete (person).
- 2026-10-31: The customer gets an email going into On hold and one coming out (person, "I'd expect one going into On hold and one coming out").
- 2026-10-31: "Real-time" means a status change shows on the page within 1 minute (person).
- 2026-10-31: French is needed later and is not part of this work (person).
