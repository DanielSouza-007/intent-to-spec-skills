# Intent: Customer refund requests

Status: DRAFT. Drafted by an agent from the Northwind Goods refund requirements draft (P1-P8) and a 4-question interview. Later changes are logged here with a date and a reason.
Ticket: not given. Follows: none known.

<!--
Template v0 (ticket #26). Sections follow the playbook's Stage 1 intent: problem, proposed outcome,
affected users and systems, constraints, open questions. Status, ticket, not in scope, decisions and
evidence are this project's additions. Keep the whole file to about one page.
Required: Status, Ticket, Problem, Proposed outcome, Affected users and systems, Constraints,
Not in scope, Open questions. Optional: Evidence, Decisions so far. Delete an optional section if empty.
-->

## Problem
Northwind Goods is a small online store. Customers who want a refund after an order arrives do not get a process that feels simple and fast. The current process is not known. The cost to Northwind is not measured.

## Evidence
- The owner says the refund experience is not simple or fast enough. Strength: opinion. No data, no figures, and no description of what fails.
- The owner does not know how customers ask for refunds today. Strength: unknown.

## Proposed outcome
- A customer can request a refund for an order within 30 days of delivery, giving the order number and a reason.
- Requests made after 30 days from delivery are declined.
- Priya approves or declines every request.
- An approved refund is issued within 5 business days of approval, to the original payment method.
- A defective item is refunded at full price. Any other item is refunded at price minus a 10 percent restocking fee.
- The customer gets an email when the request is received and another when the refund is issued.

## Affected users and systems
- Users: customers (submit requests, receive refunds and emails). Priya (approves every request).
- Systems: not known. The request channel, order records, payment system and email sending are likely touched but are not confirmed.

## Constraints
- Window is 30 days from delivery.
- A request needs an order number and a reason.
- Returned items must be in reasonable condition. The meaning of "reasonable" is not defined.
- Refund goes to the original payment method.
- Refund is due within 5 business days of approval.
- Every request needs Priya's approval. No automatic refunds.

## Not in scope
- Gift purchases. The owner raised them as a known problem but gave no rules. Needs its own decision or later intent.

## Open questions
- Does the refund wait until the returned item arrives and is checked, or is it issued on approval? (owner: the person who wrote the draft)
- How do customers ask for refunds today, and does this replace that process or describe it for the first time? (owner: the person who wrote the draft, to check)
- How should customers submit requests going forward? (owner: the person who wrote the draft)
- What exactly goes wrong today, and what does it cost? (owner: the person who wrote the draft)
- What does "simple and fast" mean as a check, for example a time limit or number of steps? (owner: the person who wrote the draft)
- How are gift purchases handled: who can request, and who gets the refund? (owner: the person who wrote the draft)
- What counts as "defective" and "reasonable condition", and who decides? (owner: Priya)
- Is the 5 business day limit the only time target, or is there a target for Priya's approval step? (owner: the person who wrote the draft)
- Ticket number. (owner: the person who wrote the draft)

## Decisions so far
- 2026-10-31: The window is 30 days from delivery. The 14 days in P6 is left over from an old policy and is wrong (the person who wrote the draft).
- 2026-10-31: Priya approves every request. Refund is issued within 5 business days of approval (the person who wrote the draft).
