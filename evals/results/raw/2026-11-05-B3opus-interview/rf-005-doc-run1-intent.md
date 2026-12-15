# Intent: Refund notifications and status page

Status: DRAFT. Drafted by an AI agent on 2026-11-05 from "Northwind Goods: refund notifications and status page (requirements draft)" (P1 to P8) and an interview with the requester. Later changes are logged here with a date and a reason.
Ticket: not yet assigned. Follows: Northwind Goods requirements draft (P1 to P8).

## Problem
Customers who ask Northwind Goods for a refund cannot see where their request stands. They contact support to ask "where is my refund", which creates avoidable support tickets.

## Evidence (optional)
- Customers contact support asking where their refund is (secondhand, reported by the requester).
- No ticket count or baseline exists yet. How often this happens is not measured.

## Proposed outcome
- A refund request has five statuses: Received, Approved, Refunded, Declined and On hold. On hold is used when the order number cannot be found. This corrects P2, which lists only four.
- The customer receives an email each time their request's status changes (P3).
- A status page shows each request's current status, including the label On hold. It also shows the order number and the date the request was received (P4, P6, P8).
- Priya (support lead) has reviewed and signed off all message texts before launch (P5).
- Success measure: "where is my refund" support tickets drop by 40 percent within 3 months of launch, measured against a baseline taken before launch.

## Affected users and systems
- Users: customers who request a refund (read the emails and the status page). Support team (fewer tickets; Priya approves the message texts). Whoever changes refund statuses (not yet known).
- Systems: an email sending service, a customer-facing status page, and the system where refund statuses are stored. That system is not yet identified. The support ticketing system is also affected, because it is where tickets would be counted.

## Constraints
- Every message text must be reviewed and signed off by Priya before launch (P5).
- The status page must be easy for customers to understand (P7). There is no testable standard for this yet.
- The status page must show updates in "real time" (P4). The acceptable delay is not yet defined.

## Not in scope
- French and other languages. The requester says French is needed later; this needs a separate later intent or ticket.
- Changing the refund process itself, such as how requests are approved or declined.

## Open questions
- Where do refund statuses live today, and what or who changes them? (owner: not yet decided)
- What should the On hold email say, and what should it ask the customer to do? Should the customer get an email when a request comes off hold? (owner: not yet decided; text sign-off by Priya)
- How many "where is my refund" tickets does support get today, and where is that number counted? A baseline is needed before launch to check the 40 percent target. (owner: not yet decided)
- What does "real-time" mean for the status page? What is the maximum acceptable delay between a status change and the page showing it? (owner: not yet decided)
- How will "easy to understand" (P7) be checked, for example by a usability test with customers? (owner: not yet decided)
- How does a customer reach their status page? For example, a link in the email, or an order number lookup. (owner: settled in plan review)
- Who owns the open decisions above? (owner: requester)

## Decisions so far (optional)
- 2026-11-05: On hold is a fifth status, alongside Received, Approved, Refunded and Declined (requester).
- 2026-11-05: Success means "where is my refund" tickets drop 40 percent within 3 months of launch (requester).
- 2026-11-05: Priya, the support lead, reviews and signs off all message texts before launch (requester).
- 2026-11-05: French is deferred to later work (requester).
