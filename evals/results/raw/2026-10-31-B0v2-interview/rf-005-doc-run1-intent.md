# Intent: Refund notifications and status page

Status: DRAFT. Drafted by an agent from the Northwind Goods requirements draft (P1-P8), 2026-10-31. Later changes are logged here with a date and a reason.
Ticket: #unknown (not given in the source). Follows: none given.

## Problem
Stated in the source: customers who ask for a refund need emails and a status page to see where the request stands. Inferred, not stated: today they have no clear view of progress. The source gives no current behavior, no volume and no cost. The real problem is unconfirmed.

## Evidence
- The only source is a requirements draft. Strength: opinion or forecast.
- No data on support contacts, complaint volume or customer feedback.

## Proposed outcome
- A refund request has the statuses Received, Approved, Refunded and Declined. P6 adds On hold. Whether that is a fifth status is open.
- The customer gets one email each time the status changes.
- The status page lists every request with its current status.
- Each status page entry shows the order number and the date the request was received.
- A request put On hold because the order number cannot be found shows the label On hold.
- Message text for every notification is reviewed and approved before launch.
- The status page passes a usability check with a pass mark agreed in advance.

## Affected users and systems
- Users: customers who request a refund (receive emails, read the page). Staff who change status or place holds. Reviewers of message text.
- Systems: the refund request records, an email sender, the status page. Names and current state of these are unknown.

## Constraints
- Everything runs free. No paid services.
- Message text must be reviewed before launch (P5).
- Stack: Python for back end, TypeScript + Vue for front end.
- No other limits in the source. Data privacy rules are not mentioned.

## Not in scope
- Processing the refund itself (approval logic, payment). Not covered by the source.
- Channels other than email and the status page, such as SMS.
- Staff-facing tools, unless an open question below pulls them in.

## Open questions
- What is the ticket number? (owner: requester)
- Is On hold a fifth status? P2 lists four and P6 adds a label. (owner: requester)
- Does a customer get an email when a request goes On hold or leaves hold? (owner: requester)
- How does a customer find their own requests, and how is access checked? The source does not say. (owner: requester)
- P4 says "real-time". What delay is acceptable: seconds, minutes, or on page reload? (owner: requester)
- P7 says "easy to understand". What test shows this, and who runs it? (owner: requester)
- On hold is set because the order number is not found, yet P8 shows the order number. What does the page show for those requests? (owner: requester)
- Who reviews the message text, and what is the approval rule? (owner: requester)
- Does the Declined email give a reason? (owner: requester)
- What are the date format and time zone on the page and in emails? (owner: requester)
- What existing system holds refund requests, and can it signal a status change? (owner: plan review)
