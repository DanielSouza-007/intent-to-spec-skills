# Intent: Online refund request after delivery

Status: DRAFT. Drafted by an AI agent from a one-line request: "We want customers to be able to ask for a refund online after their order arrives." Later changes are logged here with a date and a reason.
Ticket: unknown (owner to assign). Follows: none known.

## Problem
Customers who want a refund after their order arrives have no stated online way to ask for one. The current way to request a refund is not described in the input. Assumption: today it needs a manual contact such as email or phone. The cost of that (support time, customer effort, lost sales) is not known.

## Evidence (optional)
Weak. The only source is one sentence from the requester. It is secondhand and gives no data, such as refund volume, support tickets or customer complaints.

## Proposed outcome
- A customer can submit a refund request online for an order that has arrived.
- The request is only possible after the order is marked as delivered.
- The customer sees that the request was received and what happens next.
- The business receives the request with the order details needed to decide on it.
- A person can check the status of a request.

Note: "ask for a refund" is read as submitting a request, not an automatic refund. This is an inference and needs confirmation.

## Affected users and systems
- Users: customers who give the input (refund request). Staff who review requests and use the result (assumed: support or finance).
- Systems: the online store front end, the order and delivery status data, and the payment system if refunds are paid out. The exact systems are not known.

## Constraints
- Everything runs free. No paid services.
- Stack: Python for back end; TypeScript and Vue for front end.
- Refund rules (time window, reasons, partial refunds, returns of goods) are not known.
- Payment and customer data rules are not known. Treat personal and payment data as sensitive.

## Not in scope
- Paying out the refund automatically. Goes to a later intent if wanted.
- Refund requests before the order arrives (cancellations).
- Changes to the refund policy itself.
- Return shipping and warehouse handling.

## Open questions
- Is a refund request reviewed by a person, or approved by rules? (owner: requester)
- What is the refund time window after delivery? (owner: requester)
- How does the system know an order has arrived? Is there delivery data? (owner: requester)
- Which reasons, and full or partial refunds, are allowed? (owner: requester)
- Must the customer return the goods? (owner: requester)
- Who reviews requests, and where do they see them? (owner: requester)
- How do customers sign in or prove which order is theirs? (owner: requester)
- Which payment provider is used, and does it support refunds by API? (owner: requester)
- What is the current refund process, and how many refunds happen? (owner: requester)
- Which ticket number applies? (owner: requester)

## Decisions so far (optional)
- None.
