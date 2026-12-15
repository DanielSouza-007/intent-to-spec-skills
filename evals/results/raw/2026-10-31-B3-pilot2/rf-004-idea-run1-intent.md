# Intent: Partial returns and item swaps

Status: DRAFT. Drafted by an AI interviewer from the person's input and a 4-question interview. Later changes are logged here with a date and a reason.
Ticket: not assigned yet. Follows: none known.

## Problem
Northwind Goods customers should be able to return part of an order or swap an item for another one. The person does not know how this works today, so the current gap, who it affects and what it costs are not established.

## Proposed outcome
- A customer can return one or more items from an order without returning the whole order.
- A customer can swap an item for a different item.
- Items bought on final sale cannot be returned, refunded or exchanged. The site blocks both actions for them.
- For a swap with a price difference, support settles it:
  - If the customer owes money, they get an emailed payment link.
  - If the store owes money, the customer gets a partial refund.
- In a swap, the customer never pays more in total than if they had returned the item and placed a new order.
- The refund shows on the order's page.

## Affected users and systems
- Users: customers of the Northwind Goods website give the input. Support staff settle swap price differences.
- Systems: the website, order pages, email (payment links), and the payment and refund process. Exact systems and files are not yet identified.

## Constraints
- Final sale items are excluded from returns and swaps with no exception.
- The total-cost rule for swaps must hold: no more than return plus new order.
- Everything runs free, so no paid services.

## Not in scope
- Returns and swaps of final sale items.
- Anything beyond the above (for example shipping labels, warehouse handling, restocking) has not been discussed. It is not covered until the person says so.

## Open questions
- How do customers return or swap today, if at all? (owner: person)
- Where does a customer start a return or swap? (owner: person)
- Does money go back to the original payment method or become store credit? (owner: person)
- Is there a time limit for returns and swaps? (owner: person)
- Does a swap allow only the same product in another size or color, or any other item? (owner: person)
- Does support approve each return and swap, or are they automatic unless final sale? (owner: person)
- How is a final sale item marked in the order data? (owner: settled in the plan review)

## Decisions so far
- 2026-10-31: Final sale items are excluded from both returns and swaps (person).
- 2026-10-31: Support settles swap price differences, using a payment link or a partial refund (person).
- 2026-10-31: Customers never pay more in total than return plus new order (person).
