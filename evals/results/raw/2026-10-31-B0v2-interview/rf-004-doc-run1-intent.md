# Intent: Partial refunds and exchanges for multi-item orders

Status: DRAFT. Drafted by an AI agent from the requirements draft "Northwind Goods: partial refunds and exchanges" (P1-P8). Later changes are logged here with a date and a reason.
Ticket: not given. Follows: none known.

<!--
Template v0 (ticket #26). Sections follow the playbook's Stage 1 intent: problem, proposed outcome,
affected users and systems, constraints, open questions. Status, ticket, not in scope, decisions and
evidence are this project's additions. Keep the whole file to about one page.
-->

## Problem
Northwind Goods orders can contain more than one item. The source says customers can return a single item and can exchange an item. It does not say what happens today. Inferred: customers cannot yet return one item or exchange one item without handling the whole order. The cost is not stated.

## Evidence
None given. The source is a requirements draft. Its strength is opinion or forecast. No data on return volume, current handling, or complaints was supplied.

## Proposed outcome
- A customer can return any single item from a multi-item order without returning the rest (P2).
- A customer can exchange an item for an equivalent item instead of a refund (P4).
- A refund is issued per order. It covers the returned items plus the same share of any discount (P5).
- If the exchange item costs more or less, the price difference is settled (P5).
- The exchange item ships within two business days of return approval (P6).
- Each order allows one exchange (P8).

## Affected users and systems
- Users: customers who return or exchange items (input). Support or fulfillment staff who approve returns and ship exchange items (inferred, not stated).
- Systems: order records, refund and payment handling, discount calculation, inventory and shipping. Exact systems are not named in the source. All are inferred.

## Constraints
- Refund must follow the per-order basis and the proportional discount rule in P5.
- Exchange shipping target is two business days from approval (P6).
- One exchange per order (P8).
- Everything runs free. No paid services.
- Cost, deadline, and data rules are not stated.

## Not in scope
- Nothing is excluded in the source. Proposed: changes to the original purchase flow, and non-exchange refund policy beyond P5. To be confirmed.

## Open questions
- How are bundles (P3) returned or exchanged? Can one item leave a bundle? How is the bundle price split across items? P3 states no rule. (owner: product owner)
- What does "the same share of any discount" mean exactly? Share by item price, by quantity, or other? (owner: product owner)
- What is an "equivalent item"? Same product in another size or color, same price tier, or other? Who decides? (owner: product owner)
- P7 "treated fairly" is not testable. Which concrete rules define fair? (owner: product owner)
- P8: does "one exchange per order" count one item or one transaction? What happens if the exchange item is also returned? (owner: product owner)
- P5 says "per order" but P2 and P4 work per item. Is the refund one payment per order, or one per return? (owner: product owner)
- What if the exchange item is out of stock? P6 assumes availability. (owner: product owner)
- Is there a return window, condition check, or shipping cost rule? Not in the source. (owner: product owner)
- Who approves a return, and how? (owner: product owner)
- Ticket number and the person accepting this intent. (owner: requester)
- Settled in the plan review: which systems hold orders and refunds today.

## Decisions so far
- None.
