# Intent: Partial refunds and exchanges for multi-item orders

Status: DRAFT. Drafted by an agent from the requester's requirements draft (P1-P8) and a three-question interview. Later changes are logged here with a date and a reason.
Ticket: # unknown (see Open questions). Follows: none known.

## Problem
Northwind Goods orders can contain more than one item. The requester wants customers to return one item, or exchange it, without handling the whole order. The requester has not written down what goes wrong today. This intent states the wanted behavior, not a measured failure.

## Evidence
None. The requester has no numbers on how often this happens or who it affects most. The only source is the requirements draft, which is opinion about a wanted feature. Treat the need as unverified.

## Proposed outcome
- A customer can return one item from an order without returning the rest.
- Returning one item from a bundle is allowed. The refund is that item's share of the bundle price, split by the items' list prices.
- The refund covers the returned items plus the same share of any order discount.
- A customer can exchange an item for an equivalent item instead of a refund. Any price difference is settled.
- Items bought on final sale cannot be refunded or exchanged. The request is refused.
- The exchange item ships within two business days of the return being approved.
- Each order allows one exchange. A second exchange on the same order is refused.

## Affected users and systems
- Users: customers who give the return or exchange request and receive the refund or item. Staff who approve returns are likely users (inferred, not stated).
- Systems: order records, refund and discount calculation, bundle pricing, exchange shipping. Specific tools and services are not named in the draft.

## Constraints
- Everything must run free of cost.
- Refund amounts must follow the bundle and discount rules above exactly.
- Final sale items are always excluded.
- No cost, time or data limits were stated.

## Not in scope
- Refund rules for sale pricing other than final sale. The requester has decided nothing on this. It needs a later decision or intent.
- Anything not in P1-P8.

## Open questions
- Who is the owner, and what is the ticket number? (owner: requester)
- P5 says refunds are issued "per order", but P2 allows single-item returns. Is the refund per order, per item, or both? (owner: requester)
- How is the refund worked out for a bundle bought on sale, or for a non-final sale item? (owner: requester)
- What is an "equivalent" item? Same product in another size or color, same price, or something else? (owner: requester)
- P7 says customers must be treated "fairly" in exchanges. What observable rule makes this testable? (owner: requester)
- If the exchange item is out of stock, what happens against the two-day shipping promise? (owner: requester)
- Is there a return window, and how is the refund paid (original payment method or credit)? (owner: requester)
- Does a bundle with one final sale item block the whole bundle or only that item? (owner: requester)
- Does a partial return plus an exchange on the same order count as the one allowed exchange? (owner: requester)
- What problem exists today, and how often? (owner: requester)

## Decisions so far
- 2026-10-31: Partial returns of a bundle are allowed. Refund is the item's share of the bundle price by list price (requester).
- 2026-10-31: Final sale items cannot be refunded or exchanged (requester).
