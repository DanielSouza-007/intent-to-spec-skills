# Intent: Partial refunds and exchanges for multi-item orders

Status: DRAFT. Drafted by an agent from the "Northwind Goods: partial refunds and exchanges (requirements draft)" document (P1-P8). Later changes are logged here with a date and a reason.
Ticket: not given (see Open questions). Follows: none given.

## Problem
The draft covers orders with more than one item. It does not say what fails today. Inferred, not stated: customers cannot return one item, or swap it, without handling the whole order. Cost and affected volume are not given.

## Evidence
None provided. The source is a requirements draft with no data, complaints or metrics. Strength: opinion. The inferred problem above is unverified.

## Proposed outcome
Taken from the draft:
- A customer can return a single item from a multi-item order and keep the rest (P2).
- A customer can exchange an item for an equivalent item instead of a refund (P4).
- A refund covers the returned items plus the same share of any order discount (P5).
- If the exchange item costs more or less, the price difference is settled (P5).
- The exchange item ships within two business days of return approval (P6).
- An order allows at most one exchange (P8).

Not yet checkable, because the draft gives no rule: bundle returns (P3) and fair treatment (P7). See Open questions.

## Affected users and systems
- Users: customers who return or exchange items. Staff who approve returns. Roles for staff are not named.
- Systems: not named. Likely order, refund, payment, inventory and shipping functions. This is an inference. Owner to confirm.

## Constraints
- Rules from the draft: one exchange per order (P8), shipping within two business days of approval (P6), discount share applied pro rata (P5).
- No budget, deadline, tax, legal or payment-provider limits were given.
- Everything runs free, per the project rules.

## Not in scope
- Nothing is excluded in the draft. Proposed exclusions, pending owner confirmation: full-order returns, returns of single-item orders, and refunds to a different payment method.

## Open questions
- What ticket number and increment does this belong to? (owner: requester)
- What problem and evidence justify this work? (owner: requester)
- P2 says any single item can be returned. P5 says refunds are issued per order. Is a refund one payment per order, or one per return? (owner: requester)
- P3: can one item of a bundle be returned? If yes, how is its price set when the bundle has one price? If no, what happens to the bundle? (owner: requester)
- P5: how is "the same share of any discount" calculated? By item price as a share of order subtotal? Does it cover order-level and item-level discounts alike? (owner: requester)
- P4: what makes an item "equivalent"? Same product in another size or color, or any item in the same price band? (owner: requester)
- P5: how is the price difference settled? Extra charge, refund, or store credit? On which payment method? (owner: requester)
- P6: who approves a return, by what criteria, and how fast? When does the clock start for a two-day shipping promise if the item is out of stock? (owner: requester)
- P7: "Fair" has no testable definition. Which concrete rules does it stand for? Examples: price changes since purchase, sale items, stock shortage. (owner: requester)
- P8: does "one exchange" mean one item, or one exchange request that may include several items? (owner: requester)
- Is there a return window, a restocking fee, a shipping cost for returns, or a tax rule? None are in the draft. (owner: requester)
- Which systems and teams are touched, and who owns each? (owner: requester)
