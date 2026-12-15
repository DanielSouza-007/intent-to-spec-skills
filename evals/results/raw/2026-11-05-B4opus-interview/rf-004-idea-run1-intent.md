# Intent: Partial returns and item swaps

Status: DRAFT. Drafted by agent from the owner's one-line idea and a 10-question interview (2026-11-05). Later changes are logged here with a date and a reason.
Ticket: not assigned yet. Follows: none known.

## Problem
Customers cannot currently return only part of an order or swap one item for another. The owner wants them to be able to. The owner does not know how these requests are handled today, or what the current situation costs customers or the business. Both are still unknown and should not be assumed.

## Evidence (optional)
- None provided. The need is based on the owner's opinion. No data, complaints or metrics were given.

## Proposed outcome
- A customer can return some of the items in an order without returning the whole order.
- A customer can swap an item only for an equivalent item: the same product in a different size or color. Swaps for any other product are not allowed.
- Items bought on final sale cannot be returned or swapped. They are never eligible.
- When a returned item was part of a bundle, its refund is its share of the bundle price, based on the items' list prices. That is: item list price ÷ sum of the list prices of all items in the bundle × bundle price paid.
- When a swap changes the price, the support team settles the difference:
  - If the customer owes money, the customer gets a payment link by email.
  - If the store owes money, the customer gets a partial refund.
- If the replacement item is out of stock, the customer chooses one of two options: wait up to 14 days for it, or take a refund instead.

## Affected users and systems
- Users: customers who request returns or swaps. The support team, which settles price differences on swaps. The owner, who will likely make most of the open decisions.
- Systems: unknown. The owner does not know which platform, payment, order, inventory, email or helpdesk tools are used today, or which of them this feature must work with.

## Constraints
- Final-sale items are excluded from both returns and swaps, with no exceptions.
- Swaps are limited to the same product in a different size or color.
- Out-of-stock swaps have a waiting limit of 14 days.
- Bundle refunds must use the list-price proportional share described above.
- No other constraints (cost, timeline, policy, frozen systems) were given.

## Not in scope
- Returns or swaps of final-sale items.
- Swapping an item for a different product.
- Nothing else has been excluded yet. See open questions.

## Open questions
Unless noted otherwise, the owner is listed as owner. The owner said they will likely decide most of these but has not assigned them yet.
- How are partial returns and swaps handled today, and what does the current situation cost? (owner: store owner)
- Which systems does the store run on, and which ones must this feature work with? (owner: store owner)
- Is there a time limit for returning or swapping an item after purchase? (owner: store owner)
- What condition must an item be in to be returned or swapped? (owner: store owner)
- Do sale items that are not final sale follow the normal rules? (owner: store owner)
- Where does a customer start a return or swap (for example website, email, support)? (owner: store owner)
- Does anyone have to review or approve a return or swap before it goes ahead? If so, who? (owner: store owner)
- For a partial return, how is the refund paid back (original payment method, store credit, other)? Who issues it? (owner: store owner)
- Who pays return shipping, and how do returned items get back to the store? (owner: store owner)
- What happens if a customer chooses to wait for an out-of-stock item and it is still unavailable after 14 days? (owner: store owner)
- How long does the customer have to pay the price-difference link, and what happens if they don't pay? (owner: store owner)
- How is the bundle price share handled when only some items in a bundle are returned or swapped? Does the remaining bundle keep its price? (owner: store owner)
- How will success be measured, and what targets apply? (owner: store owner)
- Who makes each of the decisions above? Is it the owner alone, or are some delegated, for example to support? (owner: store owner)
- What else, if anything, should be left out of the first version? (owner: store owner)
- Which ticket number does this intent belong to? (owner: store owner)

## Decisions so far (optional)
- 2026-11-05: Final-sale items cannot be returned or swapped (store owner).
- 2026-11-05: Swaps are limited to the same product in a different size or color (store owner).
- 2026-11-05: The support team settles swap price differences. The customer gets a payment link by email if they owe money, or a partial refund if the store owes them (store owner).
- 2026-11-05: For an out-of-stock replacement, the customer chooses between waiting up to 14 days or taking a refund (store owner).
- 2026-11-05: A returned item from a bundle is refunded at its share of the bundle price, based on list prices (store owner).
