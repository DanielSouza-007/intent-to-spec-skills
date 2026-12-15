# Intent: Partial returns and swaps

Status: DRAFT. Drafted by the intent interviewer from the person's one-line input and a 10-question interview.
Not covered: assumptions, limits, boundaries beyond final sale, owner of the intent.
Ticket: not given.

## Problem
Not stated. The person has not written down what goes wrong today. Known: customers want to return part of an order or swap an item for another one, and the person wants that to work properly.

## Proposed outcome
- A customer can return part of an order.
- A customer can return just one item from a bundle. They get back that item's share of the bundle price, based on the list prices of the items in the bundle.
- A customer can swap an item for an equivalent item. Equivalent means the same product in a different size or color.
- In a swap, the amount owed is the price difference between the item bought and the item swapped to. If the customer owes money, support emails a payment link. If the customer is owed money, support sends a partial refund.
- If the equivalent item is not available, the customer chooses between waiting up to 14 days for it to come back in stock or taking a refund.
- Items bought on final sale cannot be returned, exchanged or refunded.
- Success check: the customer never pays more in total than they would with a return plus a new order.

## Affected users and systems
- Users: customers make return and swap requests. Support handles the money side of a swap: payment links and partial refunds. Other doers not decided.
- Systems: not decided. Support sends the payment link and the partial refund; the tools for this are not known.

## Constraints
None stated.

## Not in scope
- Returns and swaps of items bought on final sale.

## Open questions
- What goes wrong today, for whom, and what it costs? (owner: the person)
- Which items count as bought on final sale? (owner: the person)
- What time limits apply to returns and swaps? (owner: the person)
- What item condition rules apply? (owner: the person)
- In a swap, which prices count for the price difference? (owner: the person)
- Who checks that a customer never pays more than a return plus a new order, and how? (owner: the person)
- Who receives a return or swap request, and who ships the new item? Who does the other steps? (owner: the person)
- Which tools, files and services are involved, including the source of list prices, the payment link and the partial refund? (owner: the person)
- What happens if the item does not come back in stock within 14 days? (owner: the person)
- Who owns this intent? (owner: to be named)
