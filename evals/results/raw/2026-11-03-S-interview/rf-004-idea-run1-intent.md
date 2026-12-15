# Intent: Partial returns and item swaps

Status: DRAFT. Drafted by the intent interviewer from a one-line request and a 9-question interview.
Not covered: how the problem shows up today and what it costs, the return time limit, who accepts a return, the success measure, which systems hold orders and payments.
Ticket: to be named. Follows: none given.

## Problem
Customers can't easily return part of an order or swap an item for another one. The owner wants to fix this. Customers are the people affected. The owner has not looked into how it goes wrong today or what it costs.

## Proposed outcome
- A customer can return part of an order.
- A customer can swap an item for an equivalent item: the same product in a different size or color.
- When a return is accepted, the customer gets a refund for the returned item. The refund shows on the order's page.
- For an item that came in a bundle, the refund is that item's share of the bundle price, based on the items' list prices.
- If the equivalent item for a swap is not available, the customer chooses: wait up to 14 days for it to come back in stock, or take a refund instead.
- Items bought on final sale cannot be exchanged or refunded.

## Affected users and systems
- Users: customers give the input and use the result. Who accepts a return is not decided.
- Systems: unknown. The owner does not know which system holds orders and payments. The order page shows the refund.

## Constraints
- Final sale items are excluded from exchange and refund.
- Swaps are limited to the same product in a different size or color.
- No other rules are decided.

## Not in scope
Not discussed in the interview.

## Open questions
- How does it go wrong today, and what does it cost? (owner: the owner)
- How will we tell this worked? No number or signal is chosen. The owner wants customers to do it "without trouble". (owner: the owner)
- Which system holds customers' orders and payments? (owner: to be named)
- Who accepts a return, and what do they check? (owner: the owner, not settled)
- Is there a time limit for returns, and are there other rules? (owner: the owner, not settled)
- Who decides the open points above? The owner will probably decide, but has not settled it. (owner: the owner)

## Decisions so far
- 2026-11-03: Final sale items are excluded from exchange and refund (the owner).
- 2026-11-03: A swap must be for the same product in a different size or color (the owner).
- 2026-11-03: Bundle refunds use each item's share of the bundle price, based on list prices (the owner).
- 2026-11-03: If a swap item is unavailable, the customer chooses to wait up to 14 days or take a refund (the owner).
