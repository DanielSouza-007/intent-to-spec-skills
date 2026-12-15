# Intent: Northwind Goods partial refunds and exchanges

Status: DRAFT. Drafted by the intent interviewer from the Northwind Goods requirements draft (P1-P8) and a 10-question interview.
Not covered: systems and data, limits, not in scope, evidence, owner of the intent.
Ticket: not given. Follows: Northwind Goods partial refunds and exchanges (requirements draft).

## Problem
Not written yet. The author has not recorded what goes wrong today, who is affected or what it costs. See Open questions.

## Proposed outcome
Scope: Northwind Goods orders that contain more than one item.
- A customer can return any single item from an order without returning the rest of the order.
- The refund covers the returned items and the same share of any discount.
- The refund shows up on that order's page. It is for the individual item, not the whole order.
- A customer can return one item from a bundle. The refund is that item's share of the bundle price, based on the list prices of the items in the bundle.
- Items bought on final sale cannot be exchanged or refunded.
- A customer can exchange an item for an equivalent item instead of taking a refund. An equivalent item is the same product in a different size or color.
- If the exchange item costs more or less, the price difference is settled. If the store owes the customer money, the customer gets the difference back. If the customer owes money, the customer gets a payment link.
- Fairness check: in an exchange, the customer never pays more in total than they would with a return plus a new order.
- The exchange item ships within two business days of the return being approved.
- Each order can have one exchange. What counts as one exchange is not decided.

## Affected users and systems
- Users: customers who return or exchange items. The person who approves a return is not decided.
- Systems: the order page, where the refund shows up; payment links for customers who owe money. Other systems not covered.

## Constraints
None stated.

## Not in scope
Not given. See Open questions.

## Open questions
- What goes wrong today, for whom, and what does it cost? (owner: author of the requirements draft)
- Do discounted items that are not final sale follow different return or exchange rules? (owner: author of the requirements draft)
- Who approves a return? (owner: author of the requirements draft)
- What counts as one exchange? (owner: author of the requirements draft)
- How will someone tell that partial refunds and exchanges worked? (owner: author of the requirements draft)
- What does this intent not cover? (owner: author of the requirements draft)
- Who owns this intent? (owner: to be named)
