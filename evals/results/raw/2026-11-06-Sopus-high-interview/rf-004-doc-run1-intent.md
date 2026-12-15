# Intent: Northwind Goods partial refunds and exchanges

Status: DRAFT. Drafted by the intent interviewer from the Northwind Goods requirements draft (P1-P8) and a 10-question interview.
Not covered: systems and data, assumptions and evidence, limits, not in scope, owner of the intent.
Ticket: not given. Follows: none given.

## Problem
Not stated. The draft describes partial refunds and exchanges for Northwind Goods orders that contain more than one item (P1). The author has not yet written down what goes wrong today, for whom, or what it costs. See Open questions.

## Proposed outcome
- A customer can return any single item from an order without returning the rest of the order (P2).
- A customer can return items from the same order at different times. Each item is refunded on its own.
- "Refunds are issued per order" (P5) means the refund shows up on that order's page. It does not mean the whole order has to be returned.
- A refund covers the returned items and the same share of any discount (P5). How the discount share is worked out is not decided.
- Some products are sold as a bundle of two or more items at a single price (P3). A customer can return one item from a bundle. They get back that item's share of the bundle price, worked out from the list prices of the items in the bundle.
- Items bought on final sale cannot be exchanged or refunded at all.
- A customer can exchange an item for an equivalent item instead of taking a refund (P4). An equivalent item is the same product in a different size or color.
- If the exchange item costs more or less, the price difference is settled (P5).
- The exchange item ships within two business days of the return being approved (P6).
- In an exchange, the customer never pays more in total than they would by returning the item and placing a new order (P7, "fair").
- Each order can have one exchange (P8).

## Affected users and systems
- Users: customers who return or exchange items. Support handles exchange price differences. The person who approves a return is not decided.
- Systems: the order page, where refunds show up. Other systems and data sources were not covered.

## Constraints
None stated. Cost, time, data and frozen items were not covered in the interview.

## Not in scope
Not stated. Not covered in the interview.

## Open questions
- What goes wrong today, for whom, and what it costs? (owner: draft author)
- How will the author tell that partial refunds and exchanges work as intended? No success numbers or targets yet. (owner: draft author)
- Who approves a return? This sets the start of the two-business-day shipping window in P6. (owner: draft author)
- How is "the same share of any discount" in P5 worked out for returned items? (owner: draft author)
- What happens when a customer asks for a second exchange on the same order? (owner: draft author)
- Who owns this intent? (owner: to be named)
