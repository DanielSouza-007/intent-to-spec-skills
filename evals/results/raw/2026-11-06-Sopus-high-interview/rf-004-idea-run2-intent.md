# Intent: Partial returns and item swaps

Status: DRAFT. Drafted by the intent interviewer from the person's one-line input and a 10-question interview.
Not covered: assumptions, limits, not in scope, owner of the intent.
Ticket: not given.

## Problem
The person wants customers to be able to return part of an order, or swap an item for another one. What goes wrong today, how often it comes up and what it costs have not been tracked.

## Proposed outcome
- A customer can return part of an order. They get the refund for the item they send back.
- For an item in a bundle, the refund is the item's share of the bundle price, based on the items' list prices.
- A customer can swap an item only for the same product in a different size or color.
- Sale items are final sale. They cannot be exchanged or refunded.
- If the size or color the customer wants is not available, the customer chooses: wait up to 14 days for it to come back in stock, or take a refund instead.
- On a swap, support settles any price difference. If the customer owes money, support emails a payment link. If the business owes money, support sends a partial refund.

## Affected users and systems
- Users: customers, who ask for the return or swap. Support, who settles the price difference on a swap. The doers of the other steps are not decided.
- Systems: orders and list prices are needed. Where they come from and how they are stored is not known. Payment links are sent by email.

## Constraints
- Sale items are final sale: no exchange, no refund.
- No cost, time, data or other limits were stated.

## Not in scope
Not stated. See Open questions.

## Open questions
- What goes wrong today, how often does it come up, and what does it cost? (owner: the person)
- How will anyone tell this worked, and who checks it? (owner: the person)
- Is there a time limit to return or swap an item? (owner: the person)
- Does the item's condition decide whether it can be returned or swapped? (owner: the person)
- Apart from sale items and the same-product rule for swaps, what else decides whether an item can be returned or swapped? (owner: the person)
- Where do the orders and the list prices used for bundle refunds come from, and how are they stored? (owner: the person)
- Who does each step from the customer's request to the refund or the other item, apart from support settling the price difference? (owner: the person)
- What happens if the wanted size or color does not come back in stock within the 14 days? (owner: the person)
- Who pays for return shipping? (owner: the person)
- What does this intent not cover? (owner: the person)
- Who owns this intent and accepts it? (owner: to be named)
