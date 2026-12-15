# Intent: Partial returns and item swaps

Status: DRAFT. Drafted by the interview agent from the person's request and a 6-question interview on 2026-10-31. Later changes are logged here with a date and a reason.
Ticket: #unknown (owner: requester to supply). Follows: none known.

<!--
Template v0 (ticket #26). Keep the whole file to about one page.
-->

## Problem
Customers cannot return one item or swap one item without dealing with the whole order. The requester does not know exactly how the process works today. The requester wants customers to handle a single item on its own.

## Evidence
- The requester's wish is stated as opinion. It is not backed by data.
- No numbers exist on lost sales, support tickets, or whole-order cancellations from this problem. None are tracked.
- Current behavior is not verified. Whether partial returns are impossible or only awkward today is unknown.

## Proposed outcome
- A customer can return one item from an order without affecting the other items.
- A customer can swap one item for the same product in a different size or color.
- Sale items cannot be swapped or refunded. The customer sees this clearly.
- If a swap changes the price, support settles the difference. If the customer owes money, support emails a payment link. If the business owes money, support sends a partial refund.

## Affected users and systems
- Users: customers start returns and swaps. Support staff settle price differences. Whether support can also start a return for a customer is not decided.
- Systems: order records, the item sale status flag, and payment and refund handling. The email step for payment links. The place where customers start the request (app or website) is not decided.

## Constraints
- Everything runs free. No paid services.
- Sale items are final. No swap, no refund.
- Swaps are limited to the same product in another size or color.
- Price differences are settled by support, not automatically.

## Not in scope
- Swapping for a different product.
- Returns and swaps of sale items.
- Automatic settling of price differences. Support does this by hand for now.
- Measuring the cost of the current problem. No ticket yet.

## Open questions
- What is the time limit for returns and swaps, if any? (owner: requester)
- Where do customers start a request: app, website, or both? (owner: requester)
- Can support start a return or swap on behalf of a customer? (owner: requester)
- How does the process work today? (owner: requester, or settled in the plan review)
- How are refunds paid, and when? For example, to the original payment method. (owner: requester)
- What condition must a returned item be in? (owner: requester)
- Who pays return shipping? (owner: requester)
- What happens if the swapped size or color is out of stock? (owner: requester)
- What is the ticket number? (owner: requester)

## Decisions so far
- 2026-10-31: Sale items cannot be swapped or refunded (requester).
- 2026-10-31: Swaps are the same product in a different size or color only (requester).
- 2026-10-31: Support settles price differences by payment link or partial refund (requester).
- 2026-10-31: Customers are the main users of this feature (requester).
