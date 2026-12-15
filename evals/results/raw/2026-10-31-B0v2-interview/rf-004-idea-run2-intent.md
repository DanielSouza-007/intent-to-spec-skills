# Intent: Partial returns and item swaps

Status: DRAFT. Drafted by Claude agent from a one-line request: "Customers should be able to return part of an order or swap an item for another one." Later changes are logged here with a date and a reason.
Ticket: #unknown. Follows: none known.

<!--
Template v0 (ticket #26). Sections follow the playbook's Stage 1 intent: problem, proposed outcome,
affected users and systems, constraints, open questions. Status, ticket, not in scope, decisions and
evidence are this project's additions. Keep the whole file to about one page.
Required: Status, Ticket, Problem, Proposed outcome, Affected users and systems, Constraints,
Not in scope, Open questions. Optional: Evidence, Decisions so far. Delete an optional section if empty.
-->

## Problem
Customers cannot return only part of an order or swap one item for another. This is inferred from the request. The current behavior is not confirmed. If customers must return a whole order or contact support, they may abandon returns, create support load, or lose trust. The size of this cost is unknown.

## Evidence
None provided. The only source is a one-line request. Strength: opinion. No data on return volume, support tickets or lost sales.

## Proposed outcome
- A customer can pick one or more items from an order and start a return for only those items.
- A customer can pick an item and ask for a different item in its place.
- The order shows which items are kept, returned or swapped.
- The customer sees the refund amount, or any price difference for a swap, before confirming.
- Items outside the return rules are refused with a clear reason.

## Affected users and systems
- Users: customers start returns and swaps. Support staff and warehouse staff likely handle the result. Roles are not confirmed.
- Systems: order records, inventory, payments and refunds, and customer notifications are likely touched. None are confirmed. No code has been read.

## Constraints
- Everything runs free. No paid services.
- Back end in Python, front end in TypeScript and Vue.
- Return rules (time window, item condition, exclusions) are unknown.
- Payment and refund handling rules are unknown.
- No architecture change without approval.

## Not in scope
- Full-order returns, if they already exist. Not changed unless needed.
- Changes to the return policy itself.
- Anything not stated in the request. Add by ticket or later intent.

## Open questions
- Does a return flow exist today? If so, what does it do? (owner: product owner)
- What is the return policy: window, conditions, excluded items? (owner: product owner)
- Is a swap limited to the same product in another size or color, or any item? (owner: product owner)
- How is a price difference on a swap handled: charge, refund, or block? (owner: product owner)
- Who ships the return, and who pays? (owner: product owner)
- Is the refund issued by the payment provider, and does it support partial refunds? (owner: plan review)
- Does swap stock need to be reserved before the old item arrives? (owner: plan review)
- Who approves a return: automatic or staff review? (owner: product owner)
- What is the ticket number? (owner: requester)

## Decisions so far
- 2026-10-31: Intent drafted as DRAFT. No decisions made yet. (Claude agent)
