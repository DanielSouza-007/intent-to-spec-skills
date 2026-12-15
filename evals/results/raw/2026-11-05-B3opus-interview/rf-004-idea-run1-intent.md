# Intent: Partial returns and like-for-like swaps

Status: DRAFT. Drafted by an AI interviewer on 2026-11-05 from the requester's one-line request ("Customers should be able to return part of an order or swap an item for another one.") and a follow-up interview. Later changes are logged here with a date and a reason.
Ticket: not yet assigned. Follows: none known.

## Problem
Customers cannot easily return only part of an order, or swap one item for a different size or colour of the same product. The goal is for them to do this "without a hassle". How these requests are handled today, and who bears the cost (customers, support, warehouse, finance), is not yet known.

## Evidence (optional)
- Opinion: the requester believes the current experience is not hassle-free. There is no data yet on volume, complaints or handling cost.

## Proposed outcome
- A customer can return some items from an order and keep the rest, and is refunded only for the returned items.
- A customer can swap an item for the same product in a different size or colour. A swap for a different product is not offered.
- If the swapped item costs more, the customer receives an email with a payment link for the difference. If it costs less, the customer receives a partial refund for the difference. Support settles the difference.
- Items bought on final sale cannot be returned or swapped. The customer is told this clearly, and no refund or exchange is issued.
- Customers report that starting a partial return or swap is easy. How this is measured is still open.

## Affected users and systems
- Users: customers who start returns or swaps; support staff who settle price differences and possibly set up requests; probably warehouse staff (receiving returns, sending replacements) and finance (refunds and payments). This needs to be confirmed.
- Systems: unknown. The order, payment and support tools have not yet been identified. The requester will check.

## Constraints
- Final-sale items are fully excluded from returns and swaps.
- Swaps are limited to the same product in a different size or colour.
- Price differences are settled by support: a payment link by email if the customer owes money, a partial refund if the store owes money.
- The process must be easy for customers.

## Not in scope
- Swapping an item for a different product.
- Returns or exchanges of final-sale items.
- Changes to full-order returns, unless they are affected as a side effect. This needs to be confirmed.

## Open questions
- Which systems handle orders, payments and support today? (owner: requester)
- How does a customer start a request: self-service from their account or order page, through support, or both? (owner: requester)
- What is the return/swap window after delivery, for example 14 or 30 days? (owner: requester)
- Must returned or swapped items be unused with tags attached? (owner: requester)
- Is every discounted item "final sale", or only items that are explicitly marked final sale? (owner: requester)
- How is the problem handled today, and who bears the cost? Is there any data on volume or complaints? (owner: requester, with support)
- What happens if the requested size or colour is out of stock: offer a refund, wait for restock, or something else? (owner: requester)
- Who pays return and replacement shipping? (owner: requester)
- Are refunds paid to the original payment method or as store credit? (owner: requester)
- How will "easy for customers" be measured? (owner: requester)
- Ticket number and the person who will accept this intent. (owner: requester)

## Decisions so far (optional)
- 2026-11-05: Final-sale items cannot be returned or swapped at all (requester).
- 2026-11-05: Swaps only for the same product in a different size or colour. Support settles price differences with a payment link or a partial refund (requester).
