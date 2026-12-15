# Intent: Online refund request after delivery

Status: DRAFT. Drafted by an agent from an interview with the requester on 2026-10-31. Later changes are logged here with a date and a reason.
Ticket: #TBD (not given). Follows: none known.

## Problem
Customers cannot ask for a refund online after their order arrives. What goes wrong today, how often, and what it costs is not known. The requester has no written record or numbers. They said gift purchases are a headache, but gave no detail.

## Evidence
None gathered. The problem statement is the requester's opinion, not measured. No data on refund volume, time to resolve, or cost.

## Proposed outcome
- A customer can submit a refund request online for a delivered order.
- A gift recipient can submit a refund request for a gift they received.
- A request is accepted for review only if it is within 30 days of delivery.
- The customer states that the item is unused, with original tags and packaging. Opened electronics count as used.
- Every request goes to Priya (support lead) for approval. No request is approved automatically.
- When a gift recipient's request is approved, the refund is paid as store credit to the recipient, not to the buyer's card.

## Affected users and systems
- Users: customers and gift recipients submit requests. Priya, support lead, approves or denies each one.
- Systems: the online order and delivery records (to check the 30-day window), the store credit system, and the support approval queue. Exact systems are not yet identified.

## Constraints
- Refund window: 30 days from delivery.
- Item condition: unused, with original tags and packaging. Opened electronics are treated as used.
- Gift refunds: store credit to the recipient only.
- Every request needs human approval by Priya.
- Everything must run free of charge.

## Not in scope
- Automatic approval of refunds.
- Refunds to the buyer's card for gift orders.
- Measuring current refund cost and volume (needs its own task if wanted).

## Open questions
- What must a gift recipient provide to prove they received the gift? (owner: requester)
- Where does money go for a non-gift refund: original payment method or store credit? (owner: requester)
- What happens when Priya denies a request, and does the customer see a reason? (owner: requester)
- How is "delivery date" known for the 30-day window, and who owns that data? (owner: settled in the plan review)
- Who returns the item, and who pays for return shipping? (owner: requester)
- What is the real current volume and cost of refunds? (owner: requester)
- What exactly is the gift problem the requester mentioned? (owner: requester)
- What is the ticket number? (owner: requester)

## Decisions so far
- 2026-10-31: Gift recipients may request refunds themselves (requester).
- 2026-10-31: Priya approves every request (requester).
- 2026-10-31: Gift refunds are paid as store credit to the recipient (requester).
- 2026-10-31: Refund window is 30 days from delivery; item must be unused with original tags and packaging (requester).
