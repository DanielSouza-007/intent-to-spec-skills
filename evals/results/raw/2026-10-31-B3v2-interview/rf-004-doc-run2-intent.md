# Intent: Partial refunds and exchanges for multi-item orders

Status: DRAFT. Drafted by an agent from the requirements draft "Northwind Goods: partial refunds and exchanges" (P1-P8) and a 4-question interview on 2026-10-31. Later changes are logged here with a date and a reason.
Ticket: not given. Follows: none known.

## Problem
Northwind Goods orders can contain more than one item. The owner wants rules for returning part of an order and for exchanging an item instead of taking a refund. The owner has not described what goes wrong today, who is affected, or what it costs. The draft was written to set rules, not to report a current failure.

## Evidence
None. The owner has no data on current problems. The need for these rules is the owner's own statement (primary, no figures).

## Proposed outcome
- A customer can return one item from an order without returning the rest (P2).
- A customer can return one item from a bundle. The refund is that item's share of the bundle price, split by the list prices of the bundle's items.
- A customer can exchange an item for an equivalent item instead of a refund (P4). If the exchange item costs more or less, the price difference is settled (P5).
- The exchange item ships within two business days of return approval (P6).
- Each order allows one exchange (P8).
- Items bought on final sale cannot be refunded or exchanged.

## Affected users and systems
- Users: customers (request returns and exchanges). Support or fulfilment staff who approve returns: not confirmed.
- Systems: order records, refund handling, bundle pricing, discount data, shipping for exchange items. Specific tools and files: not stated.

## Constraints
- Bundle price is split by list price. This is the only settled pricing rule.
- Final sale items are excluded.
- Exchange shipping: two business days after return approval.
- One exchange per order.
- No other cost, time or data limits were given.

## Not in scope
Nothing was stated as out of scope. The refund basis for discounts is undecided (see open questions), so it is not specified here.

## Open questions
- What is the refund basis for discounted items and for order-level discounts such as promo codes: price paid, list price, or other? P5 ("same share of any discount") is not confirmed and may be dropped. (owner: draft author)
- P5 says refunds are issued per order, but P2 allows returning single items. Does P5 mean one refund per return request? (owner: draft author)
- What does "equivalent item" mean in an exchange (same product, same price, same category)? (owner: draft author)
- Can a bundle item be exchanged, and what if the replacement is not a bundle item? (owner: draft author)
- What does "treated fairly" (P7) mean as a checkable rule? As written it cannot be tested. (owner: draft author)
- Which tickets, deadlines or return time windows apply? What is the ticket number? (owner: draft author)
- Which problem does this fix today, who is hit, and at what cost? (owner: draft author)
- Who approves returns, and who accepts this intent? (owner: draft author)

## Decisions so far
- 2026-10-31: A single item may be returned from a bundle. The bundle need not go back whole (draft author).
- 2026-10-31: A bundle price is split by the items' list prices (draft author).
- 2026-10-31: Final sale items cannot be refunded or exchanged (draft author).
