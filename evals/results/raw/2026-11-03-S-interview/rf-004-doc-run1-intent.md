# Intent: Partial refunds and exchanges for multi-item orders

Status: DRAFT. Drafted by the intent interviewer from the Northwind Goods requirements draft (P1-P8) and a 10-question interview.
Not covered: success measure, who approves a return, systems and data sources, return time window, what is out of scope, who owns this intent, and the support behind the stated rules.
Ticket: not given. Follows: none given.

## Problem
Northwind Goods lets customers buy orders with more than one item. The input describes how partial refunds and exchanges should work for these orders. The person has not written down what goes wrong today, who is hurt by it, or what it costs. The problem is unknown (see Open questions).

## Proposed outcome
What is true when this is done:
- A customer can return any single item from an order without returning the rest of the order.
- A customer can return one item from a bundle (two or more items sold at a single price) without returning the whole bundle.
- The refund for one bundle item is that item's share of the bundle price, worked out from the list prices of the items in the bundle.
- The refund covers the returned items and the same share of any discount.
- A customer can exchange an item for an equivalent item instead of taking a refund. An equivalent item is the same product in a different size or color.
- If the exchange item costs more or less, the price difference is settled.
- The exchange item ships within two business days of the return being approved.
- An exchange is fair when the customer never pays more in total than they would with a return plus a new order.
- If the wanted size or color is not available, the customer chooses between waiting up to 14 days for it to come back in stock or taking a refund.
- Each order can have one exchange.
- Items bought on final sale cannot be exchanged or refunded at all.

## Affected users and systems
- Users: customers of Northwind Goods with multi-item orders. Who approves returns is not decided.
- Systems: the systems or files that hold order, discount, list price and payment data are not known.

## Constraints
- Final sale items: no exchange, no refund.
- One exchange per order.
- Exchange fairness rule: total paid is never more than return plus a new order.
- Out-of-stock wait: up to 14 days.
- Shipping: within two business days of return approval.

## Not in scope
Nothing stated yet (see Open questions).

## Open questions
- What goes wrong today with partial returns, for whom, and what does it cost? (owner: the person who gave the input)
- How will anyone tell that this worked: which number, check or event, when, and who checks it? Not decided. (owner: the person who gave the input)
- Who approves a return, and what do they check? Not decided. (owner: the person who gave the input)
- Which systems or files hold the order, discount, list price and payment data? Unknown. (owner: to be named)
- How long after purchase can a customer return or exchange an item? Not decided. (owner: the person who gave the input)
- P2 says a customer can return a single item, and P5 says refunds are issued per order. How do these fit together? (owner: the person who gave the input)
- How is "the same share of any discount" worked out, and who pays or receives the price difference in an exchange? Not answered. (owner: to be named)
- Can a bundle item be exchanged, and what happens when a customer asks for a second exchange on one order? Not answered. (owner: to be named)
- What is out of scope, and who owns this intent? Not asked. (owner: to be named)
- What supports the rules as written, for example the list-price basis for bundle refunds? Not asked. (owner: to be named)
