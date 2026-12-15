# Intent: Partial refunds and exchanges for multi-item orders

Status: DRAFT. Drafted by an agent from the "Northwind Goods: partial refunds and exchanges (requirements draft)" on 2026-10-31. Later changes are logged here with a date and a reason.
Ticket: not given (see Open questions). Follows: none given.

## Problem
Today a customer cannot (assumed, not stated in the source) return one item from a multi-item order, or swap it for another item, without handling the whole order. The source does not say what happens now or what it costs. The goal is to let a customer return part of an order and get either a refund or an exchange item.

## Evidence
None provided. The source is a requirements draft only. No data, complaints, or order counts are included. Strength: opinion. The problem as stated above is inferred.

## Proposed outcome
- A customer can return one item from a multi-item order and keep the rest (P2).
- A customer can choose an exchange for an equivalent item instead of a refund (P4).
- A refund covers the returned items plus the same share of any order discount (P5).
- If the exchange item costs more or less, the price difference is settled (P5).
- The exchange item ships within two business days of return approval (P6).
- Each order allows at most one exchange (P8).

## Affected users and systems
- Users: customers who return or exchange items. Support or fulfilment staff who approve returns (assumed).
- Systems: order records, refund and payment handling, discount calculation, inventory and shipping. Specific tools and files are not named in the source.

## Constraints
- Everything runs free. No paid services.
- Discount share on a refund must match the returned items' share of the order.
- Exchange shipping is limited to two business days after approval.
- One exchange per order.
- P7 ("treated fairly") is not testable as written. It is not treated as a constraint until it is defined.

## Not in scope
The source names nothing out of scope. Assumed out of scope until confirmed: return windows, return shipping labels and fees, fraud checks, store credit, and changes to how orders are placed.

## Open questions
- Ticket number and related intents? (owner: requester)
- Bundles (P3): can one item of a bundle be returned? If yes, how is its price set from the single bundle price? If no, is the whole bundle returned? (owner: product owner)
- P2 says any single item can be returned. P5 says refunds are issued per order. Is the refund calculated per item, per order, or both? (owner: product owner)
- "Same share of any discount": share by item price, by quantity, or another rule? How are order-level and item-level discounts handled? (owner: product owner)
- What is an "equivalent" item: same product in another size or colour, same price tier, or any item? (owner: product owner)
- P8 allows one exchange per order. If a customer returns two items, can both be exchanged in one exchange? What counts as one exchange? (owner: product owner)
- P6: what happens if the exchange item is out of stock? Who approves a return, and what is the approval deadline? (owner: operations)
- How is a price difference settled: original payment method, new charge, or credit? How are tax and shipping costs treated? (owner: finance)
- P7: what testable rule does "fair" mean here? Candidates are no loss to the customer on discounts, and the same price paid for the same item. (owner: product owner)
- Are there return window limits, or item types that cannot be returned? (owner: product owner)
