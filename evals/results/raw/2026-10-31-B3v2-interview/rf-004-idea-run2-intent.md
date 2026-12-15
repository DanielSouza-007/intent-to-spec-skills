# Intent: Self-service partial returns and swaps

Status: DRAFT. Drafted by an agent from an interview with the store owner (2026-10-31). Later changes are logged here with a date and a reason.
Ticket: not yet assigned. Follows: none.

## Problem
Customers of the online store cannot return part of an order or swap an item for another one on their own. How these requests are handled today is not documented, so the current cost and effort are unknown. The owner wants customers to do this themselves.

## Proposed outcome
- A customer can start a return for one or more items in an order, without returning the whole order.
- A refunded item shows as refunded on that order's page.
- A customer can start a swap for an item. The replacement is the same product in a different size or color.
- A customer cannot start a return or a swap for an item bought on final sale. The option is not offered, or is refused.

## Affected users and systems
- Users: customers who buy from the online store start the request and see the result. Who handles requests on the business side is not decided.
- Systems: the order page and order data. Payment and inventory systems are likely touched but not confirmed.

## Constraints
- Final sale items can never be returned, refunded or exchanged.
- A swap is limited to the same product in another size or color. A different product is not a swap.
- Cost, deadline and any return time window are not stated.

## Not in scope
- Swapping for a different product.
- Any change to how final sale items are marked or sold, beyond blocking returns and swaps for them.

## Open questions
- Does a refund go back to the original card or become store credit? (owner: store owner)
- Who on the business side handles or approves these requests today, and should they approve new ones? (owner: store owner)
- How are returns and swaps handled today, and how often do they happen? (owner: store owner)
- Is there a time limit after purchase for a return or swap? (owner: store owner)
- What happens if the wanted size or color is out of stock? (owner: store owner)
- Can a customer return part of a quantity of one line item? (owner: settled in the plan review)
- Who pays return shipping? (owner: store owner)

## Decisions so far
- 2026-10-31: Final sale items cannot be exchanged or refunded, and the customer cannot start either (store owner).
- 2026-10-31: A refunded item shows on the order's page (store owner).
- 2026-10-31: A swap means the same product in a different size or color (store owner).
