# Intent: Customer refund requests

Status: DRAFT. Drafted by an agent from "Northwind Goods: refund requests (requirements draft)" on 2026-10-31. Later changes are logged here with a date and a reason.
Ticket: #unknown (not given). Follows: none.

## Problem
Northwind Goods is a small online store. The draft says how a customer asks for a refund after an order arrives, but it does not say what fails today or what it costs. Assumption: no defined refund process exists, or it is informal. The draft also contradicts itself on the refund window (30 days in P2, 14 days in P6). Building from it as written would force the agent to guess.

## Proposed outcome
- A customer can submit a refund request with an order number and a reason. A request missing either is not accepted.
- A request inside the eligibility window is accepted. A request outside it is declined with a stated reason. The window length is unresolved (see Open questions).
- The refund amount for a defective item is the full price.
- The refund amount for any other item is the price minus a 10 percent restocking fee.
- The refund is paid to the original payment method.
- The customer gets one email when the request is received and one when the refund is issued.
- "Simple and fast" is turned into checkable targets before build (see Open questions).

## Affected users and systems
- Users: customers give the input and receive the refund and emails. Assumption: store staff handle returns and exceptions. The draft does not say.
- Systems: order records (delivery date, price, payment method), the payment provider, and email sending. None are named in the draft. Assumption: no new paid service is added.

## Constraints
- Refunds go to the original payment method only.
- Restocking fee is 10 percent, on non-defective items only.
- Items must be returned in reasonable condition. The term is undefined.
- Cost must stay at zero for new tooling.

## Not in scope
- Exchanges, store credit and partial refunds. The draft does not mention them. Raise a new ticket if wanted.
- Return shipping, labels and warehouse handling. Not described.
- Fraud checks and chargebacks. Not described.

## Open questions
- Is the window 30 days (P2) or 14 days (P6)? (owner: requirements author)
- Is processing automatic or manual? Who approves, and what happens to a request that is declined? (owner: requirements author)
- Who decides "reasonable condition" and "defective", and on what evidence? (owner: store owner)
- Is the refund issued when the request is approved or when the item is received back? (owner: store owner)
- Does the refund cover shipping and tax? Does the 10 percent fee apply to them? (owner: store owner)
- What are the targets for "simple and fast" (for example form steps, hours to refund)? (owner: requirements author)
- Which date starts the window, and where does it come from? (owner: settled in plan review)
- What happens if the original payment method is no longer valid? (owner: store owner)
- What evidence shows the problem is real (volume of requests, complaints, cost)? (owner: requirements author)
- What is the ticket number? (owner: requirements author)
