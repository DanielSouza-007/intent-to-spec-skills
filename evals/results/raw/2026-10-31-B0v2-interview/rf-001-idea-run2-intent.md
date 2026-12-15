# Intent: Online refund requests after delivery

Status: DRAFT. Drafted by an AI agent from a one-sentence request: "We want customers to be able to ask for a refund online after their order arrives." Later changes are logged here with a date and a reason.
Ticket: # unknown (not given). Follows: none known.

## Problem
Customers cannot ask for a refund online after an order arrives. The input does not say what they do today. It may be email, phone or nothing. The cost is not stated. Likely costs are slower handling, more support work and lost customer trust. These are assumptions, not findings.

## Evidence
None provided. The only source is one sentence from the requester. Strength: opinion. Current refund volume, channel and handling time are unknown.

## Proposed outcome
- A customer with a delivered order can submit a refund request online, without contacting support by other means.
- The request is tied to that order and records the customer, the order and the time of submission.
- The customer sees that the request was received and can see its status afterward.
- Staff can see submitted requests in one place. (Inferred: a request nobody sees has no value.)
- A customer cannot submit a request for an order that has not arrived. (Taken from "after their order arrives".)

## Affected users and systems
- Users: customers submit requests. Staff who handle refunds use the result. Who the staff are is unknown.
- Systems: the order system and the customer-facing site are likely touched. The payment provider is touched only if refunds are paid out automatically, which is an open question. Names and details of these systems are unknown.

## Constraints
- Everything must run free. No paid services or added cost.
- Stack: Python for back end, TypeScript and Vue for front end.
- Refund policy (time window, eligible items, reasons) is not given. The work must not invent a policy.
- Deadline, data rules and frozen systems are unknown.

## Not in scope
- Changing refund policy.
- Paying out refunds automatically. This stays out unless the owner decides otherwise.
- Returns logistics, such as shipping the item back.
- Refund requests before delivery, which belong to cancellation and are a separate intent.

## Open questions
- What is the refund policy: time window, eligible orders, required reasons, partial or full refunds? (owner: requester)
- How does the system know an order has "arrived"? Is there a delivery status, and where does it come from? (owner: requester)
- Who reviews requests, and do they approve or reject manually? (owner: requester)
- Is the money paid out by this system, or by staff in the payment provider? (owner: requester)
- Do customers log in, or do guests request by order number and email? (owner: requester)
- What is the ticket number and which existing intents or files does this follow? (owner: requester)
- Which system holds orders today, and can it be changed? (settled in the plan review)
- What does the customer see and receive after submitting: email, status page or both? (settled in the plan review)

## Decisions so far
- 2026-10-31: Draft written with no answers from the requester. Items marked inferred or assumed need confirmation. (AI agent)
