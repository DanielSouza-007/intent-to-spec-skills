# Intent: Partial returns and item swaps

Status: DRAFT. Drafted by an AI agent from the owner's one-line request and a five-question interview on 2026-10-31. Later changes are logged here with a date and a reason.
Ticket: not yet assigned. Follows: none.

## Problem
Customers cannot return part of an order or swap one item for another. How these requests are handled today is unknown. The owner has not written it down. The cost of the problem is also unknown.

## Evidence
- Owner's statement: customers should be able to return part of an order or swap an item. Strength: opinion of the owner.
- No data on lost sales, support time, or complaints. The owner has not measured them.

## Proposed outcome
- A customer can start a return for one or more items from an order, without returning the whole order.
- A customer can request a swap of an item for another item.
- Items bought on final sale cannot be returned or swapped. The customer sees that they are excluded.
- When a swap has a price difference, support settles it.

## Affected users and systems
- Users: customers who buy from the store give the input. Support staff settle price differences on swaps. Who approves a return or swap is not decided.
- Systems: unknown. The store platform and the place where orders and payments are recorded are not decided or known.

## Constraints
- Final sale items are excluded from returns and swaps with no exceptions.
- Price differences on swaps are settled by support, not automatically.
- Everything must run free of charge.
- No technical constraints are known yet.

## Not in scope
- Returns or swaps of final sale items.
- Automatic settlement of swap price differences.
- Measuring the current cost of the problem. This could become a separate task.

## Open questions
- How are partial returns and swaps handled today? (owner: store owner)
- Who approves a return or swap: support, a warehouse, or an automated rule? (owner: store owner)
- What does the store run on, and where are orders and payments recorded? (owner: store owner, with a technical helper if needed)
- What is the time limit for a return or swap, and what condition must the item be in? (owner: store owner)
- Is a refund paid back to the original payment method, or given as store credit? (owner: store owner)
- How much does the problem cost today in lost sales, support time, or complaints? (owner: store owner)
- How does a customer see that an item is final sale? (settled in the plan review)

## Decisions so far
- 2026-10-31: Final sale items are excluded from returns and swaps (store owner).
- 2026-10-31: Support settles any price difference on a swap (store owner).
