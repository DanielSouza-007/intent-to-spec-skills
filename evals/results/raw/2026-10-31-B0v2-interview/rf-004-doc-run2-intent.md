# Intent: Partial refunds and exchanges for multi-item orders

Status: DRAFT. Drafted by an agent from the "Northwind Goods: partial refunds and exchanges (requirements draft)", points P1 to P8. Later changes are logged here with a date and a reason.
Ticket: #unknown (see Open questions). Follows: none known.

## Problem
The draft does not state the problem. Inferred, not confirmed: customers with multi-item orders cannot return one item or swap it for another. They may have to return the whole order or get no remedy. The cost is not stated.

## Evidence
No data was given. The only source is a requirements draft. Strength: opinion. No error rates, return volumes, complaints or support tickets are cited. Nothing here shows how often the case occurs.

## Proposed outcome
- A customer can return one item from a multi-item order and keep the rest (P2).
- The refund for returned items equals their price plus the same share of any order discount (P5).
- A customer can exchange an item for an equivalent item instead of a refund (P4).
- If the exchange item costs more or less, the price difference is settled (P5).
- The exchange item ships within two business days of return approval (P6).
- An order allows at most one exchange (P8).
- Bundle items follow a rule that the owner still has to define (P3, see Open questions).

## Affected users and systems
- Users: customers who place and return orders. Staff who approve returns are implied by P6 but not named.
- Systems: not named in the input. Likely order, refund, payment, discount, inventory and shipping functions. This is an inference. Confirm before work starts.

## Constraints
- Cost: everything runs free. No paid services.
- Deadline, data limits and frozen areas: none stated.
- Rules from the draft: the two-business-day ship time (P6) and one exchange per order (P8).

## Not in scope
- Nothing is excluded in the input. Candidates to exclude, pending the owner: return windows, return shipping costs, store credit, and full-order returns that already work today.
- P7 ("treated fairly") is not testable as written. It is held back until it is turned into concrete rules (see Open questions).

## Open questions
- What is the ticket number? (owner: requester)
- What problem does this solve, and how often does it occur? (owner: requester)
- P2 says one item can be returned. P5 says refunds are per order. Is the refund per item, per order, or per return event? (owner: requester)
- Can one item of a bundle be returned? If yes, how is the bundle price split across items? (owner: requester)
- How is the discount share computed: proportional to item price? What if removing the item drops the order below a discount threshold? (owner: requester)
- What is "equivalent"? Same product in another size or color, same price, or same category? (owner: requester)
- How is a price difference settled: extra charge, partial refund, or credit? To which payment method? (owner: requester)
- Does "one exchange per order" mean one item or one exchange event? Can a customer both exchange one item and refund another on the same order? (owner: requester)
- What does "return approved" mean, and who approves? Does the exchange ship before the return arrives? (owner: requester)
- What happens if the exchange item is out of stock? (owner: requester)
- What concrete rules replace "treated fairly" in P7? (owner: requester)
- Are there a return window, return shipping fees, tax handling and refund timing rules? (owner: requester)
- Which systems are involved? (settled in the plan review)

## Decisions so far
- 2026-10-31: Draft written from the requirements text only. No decisions made (agent).
