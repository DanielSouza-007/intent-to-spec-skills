# Intent: Partial returns and item swaps

Status: DRAFT. Drafted by the intent interviewer from a one-line idea ("Customers should be able to return part of an order or swap an item for another one") and a 9-question interview.
Not covered: limits on cost, time and data; what is out of scope; what supports the idea (evidence).
Ticket: to be named. Follows: none given.

## Problem
Customers should be able to return part of an order or swap an item for another one. The person has not looked into how these cases are handled today, who is affected, or what it costs. The problem is not yet described.

## Proposed outcome
- A customer can return part of an order.
- A customer can swap an item for an equivalent item. Equivalent means the same product in a different size or color.
- Items bought on final sale cannot be exchanged or refunded at all.
- A customer never pays more in total than they would by returning the item and placing a new order.
- Support settles any price difference. If the customer owes money, support emails a payment link. If the shop owes the customer, support sends a partial refund.

How success will be measured is not decided (see Open questions).

## Affected users and systems
- Users: customers ask for the return or swap. Support handles each request and settles the price difference.
- Systems: not known. The systems that hold order and payment records have not been identified.
- What support works from when handling a request is not decided.

## Constraints
- Final sale items cannot be exchanged or refunded.
- A swap must be for an equivalent item (same product, different size or color).
- The customer's total must never exceed the total of returning the item and placing a new order.
- No other rules are decided.

## Not in scope
Nothing stated yet.

## Open questions
- What goes wrong today with partial returns and swaps, who is affected, and what it costs? (owner: the person)
- How will success be measured, and who checks it? (owner: the person)
- How long do customers have to ask for a return or swap? (owner: the person, probably; not settled)
- What does support do with requests that break the rules, other than final sale items? (owner: the person, probably; not settled)
- What does support work from when handling a request? (owner: the person, probably; not settled)
- Which systems hold the order and payment records that this touches? (owner: to be named)
- Who decides the open rules above? (owner: the person said they would probably decide, but have not settled it)
- What is out of scope? (owner: the person)
