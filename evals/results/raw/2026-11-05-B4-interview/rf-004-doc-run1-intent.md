# Intent: Partial refunds and exchanges for multi-item orders

Status: DRAFT. Drafted by agent from the "Northwind Goods: partial refunds and exchanges (requirements draft)" and an interview with the owner, 2026-11-05. Later changes are logged here with a date and a reason.
Ticket: #unknown (owner to supply). Follows: none given.

## Problem
Northwind Goods has no clean way for a customer to send back one item from an order with several items. These returns are handled by hand today. The owner has not measured how often this happens or what it costs.

## Evidence
- Secondhand (owner's statement): there is no clean way to return a single item, so it is handled manually. No numbers exist.

## Proposed outcome
- A customer can return any single item from a multi-item order without returning the rest.
- A customer can return one item from a bundle (two or more items sold at one price). The refund is that item's share of the bundle price, based on the list prices of the items in the bundle.
- A customer can exchange an item for an equivalent item (the same product in a different size or color) instead of taking a refund.
- A refund covers the returned items and the same share of any discount.
- When an exchange item costs more or less, the difference is settled by support. If the customer owes money, support emails a payment link. If Northwind owes money, support sends a partial refund.
- The exchange item ships within two business days of the return being approved.
- Each order can have one exchange.
- Items bought on final sale cannot be exchanged or refunded. Full-price items can.

## Affected users and systems
- Users: customers (request returns and exchanges); the support team (settles exchange price differences); the owner (signs off on this intent).
- Systems: not decided. The system holding order, price paid, discount and final-sale data is unknown.

## Constraints
- Final-sale items are excluded from refunds and exchanges.
- Exchange items ship within two business days of return approval.
- One exchange per order.
- No time limit, item-condition rule, or success measure has been set.

## Not in scope
- Nothing has been explicitly excluded. P7 ("treat customers fairly in exchanges") has no testable meaning yet and should not be built until it is defined (see Open questions).

## Open questions
- How is success measured, and what is the current volume and cost of manual returns? (owner: owner)
- How does the customer request a return or exchange? (owner: owner)
- Who approves returns and exchanges, and who approves exceptions? (owner: owner)
- Is there a return time limit, and does item condition matter? (owner: owner)
- How is the discount share calculated, including for bundles and order-level discounts? (owner: owner)
- Which payment method do refunds go to? (owner: owner)
- Is the exchange price difference based on list price or price paid? (owner: owner)
- Which system holds order, price paid, discount and final-sale data, and how does the agent access it? (owner: owner)
- Draft P5 says refunds are issued "per order" while P2 allows single-item returns. Is that one refund per return request, or one per order? (owner: owner)
- Can a bundle contain final-sale items, and can a bundle item be exchanged? (owner: owner)
- What does "treat customers fairly" in P7 require in testable terms? (owner: owner)
- What happens when a customer asks for a second exchange on one order? (owner: owner)
- Who besides the owner is involved in each decision above? (owner: owner)
- Ticket number and related intents. (owner: owner)

## Decisions so far
- 2026-11-05: Owner expects to sign off on this intent personally (owner, stated in interview).
