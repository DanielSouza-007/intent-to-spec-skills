# Intent: Partial refunds and exchanges for multi-item orders

Status: DRAFT. Drafted by an agent from the Northwind Goods requirements draft and a 3-question interview, 2026-10-31. Later changes are logged here with a date and a reason.
Ticket: not given (see Open questions). Follows: none known.

## Problem
Northwind Goods orders can hold more than one item. The requirements draft says a customer should be able to return or exchange part of an order. The draft does not say how this works today or what it costs. The owner has no data on current failures.

## Evidence (optional)
None. The owner cannot point to complaints, support tickets or refund errors. The problem is stated as a requirement, not as a verified failure. Strength: opinion.

## Proposed outcome
- A customer can return one item from a multi-item order without returning the rest.
- A customer can return one item from a bundle. The refund is that item's share of the bundle price, based on the list prices of the items in the bundle.
- A customer can exchange an item for an equivalent item instead of taking a refund. Any price difference is settled.
- The refund covers the returned items and the same share of any discount.
- The exchange item ships within two business days of the return being approved.
- Final sale items are refused for both refund and exchange.

## Affected users and systems
- Users: customers who return or exchange items (input and result). Support staff who handle these requests are likely users, but this was not confirmed.
- Systems: order records, refund calculation, exchange handling, shipping. Specific tools and services were not named.

## Constraints
- Final sale items cannot be exchanged or refunded.
- Each order can have one exchange.
- Exchange items ship within two business days of return approval.
- Bundle refunds use list prices, not sale prices.
- No cost, data or deadline limits were stated.

## Not in scope
- Refunds for sale items that are not final sale. The owner has not decided these rules. They need a decision and likely a later intent.

## Open questions
- What is the ticket number? (owner: person)
- P2 lets a customer return a single item. P5 says refunds are issued per order. Is the refund made per return or once per order? (owner: person)
- How are refunds worked out for sale items that are not final sale? (owner: person)
- What makes an item "equivalent" for an exchange? Same product, same price, or same category? (owner: person)
- P7 says customers must be treated fairly in exchanges. What checkable rule does that mean? (owner: person)
- Does the one-exchange limit count one item or one exchange request? Can a bundle item be exchanged? (owner: person)
- How does the bundle list-price share combine with the discount share when a bundle was bought with a discount? (owner: person)
- Is there a return time window? None was stated. (owner: person)
- What goes wrong today, and how often? (owner: person, or settled in the plan review)

## Decisions so far (optional)
- 2026-10-31: One item from a bundle can be returned. Its refund is its list-price share of the bundle price (person).
- 2026-10-31: Final sale items cannot be exchanged or refunded (person).
