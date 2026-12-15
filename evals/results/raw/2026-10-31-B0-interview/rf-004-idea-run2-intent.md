# Intent: Partial returns and item swaps

Status: DRAFT. Drafted by Claude from a one-line request: "Customers should be able to return part of an order or swap an item for another one." Later changes are logged here with a date and a reason.
Ticket: unknown (no number given). Follows: none known.

## Problem
Goal: let customers return only some items of an order, or exchange an item for a different one.

Assumption: today a customer cannot do this on their own. The input does not say what happens now. It may be all-or-nothing returns, support-only handling, or no returns at all.

Cost of the problem is unknown. Likely effects are extra support work, lost sales when a customer cannot swap, and whole-order returns where a partial one would do.

## Evidence (optional)
None provided. The request is a single sentence with no data, tickets, or customer quotes. Treat the problem as unverified opinion until someone supplies evidence.

## Proposed outcome
- A customer can select one or more items, or a quantity of an item, from an existing order and request a return for only those.
- A customer can request a swap of an ordered item for another item.
- The order shows which items were kept, returned, or swapped, and the current state of each request.
- The refund or payment difference for a return or swap is calculated and shown to the customer before they confirm.
- The rest of the order stays unchanged by a partial return or swap.

These outcomes are inferred from the request. Detail beyond the one sentence is a guess and needs confirmation.

## Affected users and systems
- Users: customers who place orders (give the input and use the result). Staff who handle returns and refunds are likely affected. Their role is not stated.
- Systems: unknown. Likely touched are the order data, the checkout and payment or refund flow, inventory, and customer email or notices. No code or system was named, so none is confirmed.

## Constraints
- None stated. Cost, deadline, and data rules are unknown.
- Everything runs free (standing project rule).
- Money movement (refunds, charges) is a sensitive area. Any payment provider limits are unknown.

## Not in scope
Nothing was excluded by the requester. Proposed exclusions, pending confirmation:
- Full-order cancellation before shipping (existing flow, if any).
- Warranty claims and damaged-goods claims.
- Changes to the return policy itself (time window, fees).

## Open questions
- Is there a ticket number for this work? (owner: requester)
- What can customers do today with returns and swaps? (owner: requester)
- Is there evidence the problem is real, such as support volume or lost sales? (owner: requester)
- What is the existing system: shop platform, order data, payment provider? (owner: requester)
- What is the return policy: time window, item condition, restocking fees, refund method? (owner: business owner)
- For swaps: can the customer pick any item, or only another size or color of the same product? (owner: business owner)
- How are price differences handled in a swap, in both directions? (owner: business owner)
- Does a return or swap need staff approval, or is it automatic? (owner: business owner)
- Who pays return shipping, and does the system need to create labels? (owner: business owner)
- How is inventory updated on a return or swap, and when? (owner: settled in the plan review)
- Does this cover guest orders and logged-in customers, or only one? (owner: requester)
