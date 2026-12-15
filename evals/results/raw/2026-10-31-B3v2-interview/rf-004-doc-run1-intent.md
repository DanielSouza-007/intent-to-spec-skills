# Intent: Partial refunds and exchanges for multi-item orders

Status: DRAFT. Drafted by an AI agent from the Northwind Goods requirements draft (P1-P8) and a 5-question interview on 2026-10-31. Later changes are logged here with a date and a reason.
Ticket: unknown (see Open questions). Follows: none known.

## Problem
Customers with multi-item orders want to return one item or exchange it for an equivalent item. Today support settles the price difference by hand. The cost of this is not measured. The person does not know what goes wrong today, how often, or what it costs.

## Evidence
- Secondhand: support handles price differences by hand (from the person).
- No data on wrong refund amounts, complaints, support time or volume. The problem size is unverified.

## Proposed outcome
- A customer can return a single item from a multi-item order without returning the rest.
- Returning one item from a bundle refunds a share of the bundle price, split by the list prices of the items in it.
- A customer can exchange an item for an equivalent item instead of a refund.
- The refund for returned items includes the same share of any discount. This applies to discount types still to be decided.
- In an exchange, the customer never pays more in total than by returning the item and placing a new order. This can be checked by comparing the two totals.
- If the customer owes money, support emails a payment link. If Northwind owes money, support sends a partial refund.
- Items bought on final sale cannot be refunded or exchanged.
- Each order allows one exchange.
- The exchange item ships within two business days of return approval.

## Affected users and systems
- Users: customers who return or exchange items (input). Support staff who settle price differences (use the result).
- Systems: the checkout and returns system, and the support process for payment links and partial refunds. Which of these changes is undecided.

## Constraints
- Everything runs free. No paid services.
- Stack: Python for back end, TypeScript and Vue for front end.
- Final sale items are excluded.
- Refund rules for discounts other than final sale are not decided. Do not invent them.

## Not in scope
- Refunds or exchanges of final sale items (they are not allowed).
- Rules for discount types other than final sale, until the person decides them.
- Fixing any wrong amounts in past refunds. No data exists on them.

## Open questions
- What should be built: a tool for support staff, a change to the customer side, or both? (owner: person, before the plan review)
- What goes wrong today, how often, and what does it cost? (owner: person, to gather from support)
- How are other discounts (not final sale) shared across returned items? (owner: person)
- What does "equivalent item" mean? Same product, same price, same category? (owner: person)
- P5 says refunds are issued per order, but P2 and the bundle answer imply per item. Is the final rule per item with the discount share applied? (owner: person)
- Does a bundle bought partly on sale follow the final sale rule for the whole bundle or only some items? (owner: person)
- Can an exchange item be unavailable, and what happens then given the two-day shipping rule in P6? (owner: person)
- Is a return window limit needed? None is stated. (owner: person)
- What is the ticket number? (owner: person)

## Decisions so far
- 2026-10-31: Partial return of a bundle is allowed. Refund is a share of the bundle price by list prices (person).
- 2026-10-31: Final sale items cannot be refunded or exchanged (person).
- 2026-10-31: "Fair" in an exchange means the customer never pays more in total than by returning and reordering (person).
- 2026-10-31: Support emails a payment link if the customer owes, and sends a partial refund if Northwind owes (person).
