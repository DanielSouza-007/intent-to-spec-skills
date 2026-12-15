# Intent: Refund notifications and status page

Status: DRAFT. Drafted by an agent from the Northwind Goods requirements draft (P1-P8), 2026-10-31. Later changes are logged here with a date and a reason.
Ticket: # not given (see Open questions). Follows: none known.

## Problem
Customers who ask for a refund at Northwind Goods need to know where their request stands. The draft does not state the problem, so this is inferred: without emails and a status page, customers cannot see progress and may contact support to ask. The cost is not stated.

## Evidence
The only source is a requirements draft. It has no data on current support volume, complaints, or refund timing. Strength: opinion or forecast, not verified. The problem statement above is an inference, not a finding.

## Proposed outcome
- A refund request has a status the customer can see: Received, Approved, Refunded or Declined (P2).
- The customer gets an email each time the status changes (P3).
- A status page shows every request with its current status, updated in real time (P4).
- A request can be On hold when its order number cannot be found, and the page shows it with the label On hold (P6).
- The page shows the order number and the date the request was received (P8).
- Message text is reviewed before launch (P5).
- The page is easy to understand (P7). This is not yet checkable. See Open questions.

## Affected users and systems
- Users: customers who request refunds (give input, read emails and the page). Staff who approve, decline or hold requests (change status). Reviewers of message text (P5).
- Systems: the refund request record and its status field, an email sender, and the status page. Which existing systems these map to is unknown.

## Constraints
- Everything must run free. No paid services.
- Message text must be reviewed before launch (P5).
- No other limits are given on data, time or existing systems.

## Not in scope
- Deciding refund approval rules. The draft only covers notices and display.
- Other channels such as SMS or push. None are mentioned.
- Anything beyond the four statuses and On hold.

## Open questions
- Ticket number and the related intents or files. (owner: requester)
- P2 lists four statuses. P6 adds On hold. Is On hold a fifth status? (owner: requester)
- P6 says On hold applies when the order number cannot be found. P8 says the page shows the order number. What does the page show for a held request? (owner: requester)
- Does a move to On hold, or out of it, trigger an email under P3? (owner: requester)
- "Real-time" in P4: is a refresh on page load enough, or must the page update live? (owner: requester)
- What does "easy to understand" mean in P7, and how will it be checked? (owner: requester)
- Who reviews message text under P5, and what counts as approved? (owner: requester)
- How does a customer prove they may see a request on the status page? Is login or a link needed? (owner: requester)
- Do emails for Declined include a reason? (owner: requester)
- Is the problem statement correct, and is there any data on it? (owner: requester)
