# Intent: Partial refunds and exchanges for multi-item orders

Status: DRAFT. Drafted by agent from the Northwind Goods requirements draft (P1–P8) and an interview with the requester on 2026-11-05. Later changes are logged here with a date and a reason.
Ticket: #<not yet assigned>. Follows: Northwind Goods "partial refunds and exchanges" requirements draft.

## Problem
Northwind Goods orders often contain more than one item, including bundles sold at a single price. The requirements draft sets out how a customer should be able to return or exchange part of such an order without returning the whole order. What happens today, who it affects and what it costs Northwind are not yet known. The requester has not looked into the current process or its cost.

## Evidence (optional)
- None gathered yet. The need comes from the requester's draft (opinion). There is no data on current return or exchange handling, volumes or cost.

## Proposed outcome
- A customer can return any single item from a multi-item order and keep the rest.
- Each return gets its own refund, even when several items from the same order are returned at different times. Every refund appears on that order's page.
- The refund for a returned item equals the item's price minus the same share of any discount that applied to the order.
- A customer can return one item from a bundle. The refund is that item's share of the bundle price, split by the list prices of the items in the bundle.
- A customer can exchange an item for the same product in a different size or color. Exchanges for a different product are not allowed, even within the same category.
- If the exchange item costs more or less, the price difference is charged or refunded.
- In an exchange, the customer never pays more in total than they would by returning the item and placing a new order.
- The exchange item ships within two business days of the return being approved.
- If the exchange item is out of stock, the customer chooses one of two options: wait up to 14 days for restock, or take a refund.
- Each order allows one exchange (see Open questions for what this covers).
- Items bought on final sale still cannot be refunded or exchanged.

## Affected users and systems
- Users: customers who return or exchange items, who start requests and receive refunds or replacements. Northwind staff who approve returns (role not yet confirmed).
- Systems: order records and the customer order page, refund and payment processing, pricing and discount data (including bundle list prices), inventory and stock levels, and shipping or fulfilment. Exact systems not yet confirmed.

## Constraints
- Final sale items stay non-refundable and non-exchangeable. This work must not change that.
- Exchange items must ship within two business days of return approval.
- The out-of-stock wait is capped at 14 days.
- Exchanges must meet the fairness rule above.

## Not in scope
- Final sale items, which keep their current no-refund, no-exchange rule.
- Exchanges for a different product, including products in the same category.

## Open questions
- What goes wrong today with partial returns and exchanges, and what does it cost Northwind? (owner: requester)
- Does "one exchange per order" mean one item, or one request that can cover several items? (owner: requester)
- If a replacement doesn't work out (for example, it doesn't fit), can the customer exchange that item again? (owner: requester)
- If the list price has changed since purchase, is the exchange priced at the original price or the current price? (owner: requester)
- What happens if a waited-for item is still out of stock after 14 days? Is the refund automatic? (owner: requester)
- How is "the same share of any discount" calculated (for example, in proportion to item price), and how does it combine with bundle splitting? (settled in plan review)
- Who approves a return, and what are the return window and item-condition rules? (owner: requester)
- Are shipping costs refunded or charged on returns and exchanges? (owner: requester)
- Ticket number for this work. (owner: requester)

## Decisions so far (optional)
- 2026-11-05: Final sale items stay out of scope and remain non-refundable and non-exchangeable (requester).
- 2026-11-05: A single bundle item can be returned and is refunded at its list-price share of the bundle price (requester).
- 2026-11-05: "Equivalent item" means the same product in a different size or color (requester).
- 2026-11-05: "Refunds are issued per order" means refunds show on the order's page. Each returned item gets its own refund (requester).
- 2026-11-05: "Fair" means the customer never pays more in total than returning the item and placing a new order would cost (requester).
- 2026-11-05: Out of stock means the customer chooses to wait up to 14 days or take a refund (requester).
