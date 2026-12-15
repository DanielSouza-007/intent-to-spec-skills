# Intent: Partial refunds and exchanges for multi-item orders

Status: DRAFT. Drafted by the intent interviewer from the Northwind Goods requirements draft (P1-P8) and a 10-question interview.
Not covered: problem and who is affected, evidence, success measure, who approves returns, systems and data, cost and time limits, what is out of scope, who owns the intent.
Ticket: to be named. Follows: none stated.

## Problem
Not stated. The person has not written down what goes wrong today or who it affects. The draft only describes how partial returns and exchanges should work for Northwind Goods orders with more than one item. See Open questions.

## Proposed outcome
- A customer can return any single item from an order without returning the rest.
- A customer can exchange an item for an equivalent item instead of taking a refund. An equivalent item is the same product in a different size or color.
- Refunds are issued per order. The refund covers the returned items and the same share of any discount.
- If the exchange item costs more or less, the price difference is settled.
- For a bundle sold at a single price, the customer can return one item. The refund is that item's share of the bundle price, based on the list prices of the items in the bundle.
- Items bought on final sale cannot be exchanged or refunded.
- The exchange item ships within two business days of the return being approved.
- If the exchange item is out of stock, the customer chooses between waiting up to 14 days or taking a refund.
- Fair treatment in exchanges means the customer never pays more in total than if they had returned the item and placed a new order.
- Each order can have one exchange.

## Affected users and systems
- Users: customers with orders of more than one item. Who approves returns is not decided.
- Systems: not known. The person has not written down which systems or data this relies on, or where each comes from.

## Constraints
- Final sale items are excluded from exchange and refund.
- Exchange wait limit: 14 days when out of stock.
- Shipping target: two business days after return approval.
- No cost, time or compliance limits were stated.

## Not in scope
Not stated.

## Open questions
- What goes wrong today with partial returns, who does it affect, and what does it cost? (owner: the requirements author)
- How will success be measured, by whom, and when? (owner: the requirements author)
- Who approves a return? (owner: to be named)
- What counts as "one exchange" under the one-per-order limit? (owner: the requirements author)
- Which systems and data does the process rely on, and where does each come from (order records, prices, discounts, stock)? (owner: to be named)
- How is the price difference settled in an exchange? (owner: the requirements author)
- How does the discount share in P5 combine with the list-price share for bundle items? (owner: the requirements author)
- What is out of scope? (owner: the requirements author)
- Who owns this intent? (owner: to be named)
