# Intent: Order returns and item swaps

Status: DRAFT. Drafted by agent from a one-line request ("Customers should be able to return part of an order or swap an item for another one."). Later changes are logged here with a date and a reason.
Ticket: unknown (no number given). Follows: none known.

## Problem
Customers cannot return part of an order or swap one item for another. The request implies that today they must return the whole order, or contact support, or cannot do it at all. Which of these is true is not known. The cost is also not known. Likely costs are lost sales, support workload and unhappy customers.

## Evidence
None provided. The only source is a one-line request. Strength: opinion. No data on return volume, support tickets or lost sales has been seen.

## Proposed outcome
- A customer can pick one or more items from a past order and request a return for only those items.
- A customer can pick an item from a past order and request a swap for a different item.
- The customer sees the status of each return or swap request.
- The order record shows which items were kept, returned or swapped.
- The refund or charge difference for a partial return or swap is shown to the customer before they confirm.

## Affected users and systems
- Users: customers who place orders (give the input and see the result). Staff who handle returns and refunds (likely, not confirmed).
- Systems: order data, inventory, payments and refunds, customer-facing order page, email or notifications. Exact systems are unknown. No codebase has been reviewed.

## Constraints
- Cost: everything must run free. No paid services.
- Stack: Python for back end, TypeScript + Vue for front end.
- Return rules (time window, item condition, fees, who pays shipping) are not defined.
- Payment and refund handling rules are not known.
- Any architecture change needs approval before work starts.

## Not in scope
- Full order cancellation before shipping (not requested; raise as a separate ticket if wanted).
- Changes to how orders are placed.
- Physical return logistics such as shipping labels and carrier integration, unless the owner says otherwise.

## Open questions
- What is the ticket number, and is this part of an existing increment? (owner: requester)
- Who are the customers and what system holds orders today? (owner: requester)
- What happens today when a customer wants a partial return or swap? (owner: requester)
- What are the return rules: time window, item condition, non-returnable items, fees? (owner: business owner)
- Can a swap be for any item, or only the same product in another size or color? (owner: business owner)
- If the swap item costs more or less, how is the difference paid or refunded? (owner: business owner)
- Is a refund automatic or does staff approve each request? (owner: business owner)
- How are refunds issued, and through which payment provider? (owner: requester)
- Should returned items go back into stock automatically? (owner: business owner)
- Is there data on current return volume to size the work? (owner: requester)
