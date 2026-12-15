# Intent: Order returns and item swaps

Status: DRAFT. Drafted by Claude agent from a one-line request: "Customers should be able to return part of an order or swap an item for another one." Later changes are logged here with a date and a reason.
Ticket: #unknown (not given). Follows: none known.

<!--
Template v0 (ticket #26). Sections follow the playbook's Stage 1 intent: problem, proposed outcome,
affected users and systems, constraints, open questions. Status, ticket, not in scope, decisions and
evidence are this project's additions. Keep the whole file to about one page.
Required: Status, Ticket, Problem, Proposed outcome, Affected users and systems, Constraints,
Not in scope, Open questions. Optional: Evidence, Decisions so far. Delete an optional section if empty.
-->

## Problem
Customers cannot return part of an order or swap one item for another. This is inferred from the request. It is not confirmed that the gap exists today. If customers can only cancel or return a whole order, they must return items they want to keep, or contact support. The cost is not known.

## Evidence (optional)
Secondhand only. The sole source is a one-line request. There is no data on return volume, support contacts, or lost sales.

## Proposed outcome
What is true when this is done:
- A customer can select one or more items from an order and request a return for only those items.
- A customer can select an item and request a swap for a different item.
- The customer sees the status of each return or swap request.
- The order record shows which items were kept, returned or swapped.
- The customer sees the refund amount or price difference before they confirm.

These are inferred from the request. The owner must confirm them.

## Affected users and systems
- Users: customers give the input and use the result. Staff who handle returns and refunds are likely affected. Not confirmed.
- Systems: order records, inventory, payments and refunds, and customer notifications are likely touched. The actual systems are unknown.

## Constraints
- Cost: everything runs free, so no paid services.
- Stack: Python for back end, TypeScript and Vue for front end.
- Return window, eligible items, and rules on price differences are unknown.
- Refund and payment rules may be bound by law or by the payment provider. Not checked.

## Not in scope
- Returns of a whole order, unless the existing flow is shared. Check in the plan review.
- Shipping label creation and carrier integration. Go to a later intent if needed.
- Warranty claims and damaged-goods disputes.
- Changes to the payment provider.

## Open questions
- Does a whole-order return exist today, and where does it live? (owner: product owner)
- What is the return window, and which items are not returnable? (owner: product owner)
- Can a swap be for any item, or only a different size or color of the same product? (owner: product owner)
- Who pays for the price difference or return shipping? (owner: product owner)
- Is a refund to the original payment method the only option, or is store credit allowed? (owner: product owner)
- Does staff approve each request, or is it automatic? (owner: product owner)
- What is the ticket number, and what should this follow? (owner: requester)
- Who accepts this intent? (owner: requester)

## Decisions so far (optional)
None.
