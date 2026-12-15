# Intent: Customer refund requests

Status: DRAFT. Drafted by an AI agent from the "Northwind Goods: refund requests (requirements draft)" document, P1 to P8. Later changes are logged here with a date and a reason.
Ticket: #unassigned. Follows: none known.

## Problem
Northwind Goods is a small online store. The source draft describes how a customer asks for a refund after an order arrives. It does not say what happens today, who is hurt by the current state, or what that costs. The draft also contradicts itself on the request window (30 days in P2, 14 days in P6). Nothing can be built until that is settled.

## Evidence
- The source draft is the only evidence. It is a requirements document, not data. Strength: secondhand.
- No order, refund or complaint data was provided.

## Proposed outcome
- A customer can submit a refund request with an order number and a reason. A request missing either is not accepted.
- A request inside the allowed window is accepted. A request outside it is declined. The window length is not settled (see Open questions).
- Refund amount for a defective item is the full price.
- Refund amount for any other item is the price minus a 10 percent restocking fee.
- The refund is paid to the original payment method.
- The customer gets an email when the request is received and another when the refund is issued.
- The refund flow feels simple and fast. P5 gives no measure, so this is not checkable yet.

## Affected users and systems
- Users: customers give the input and receive the refund. Staff who review or process requests are implied by P3 but not named.
- Systems: order records, the payment provider and an email sender. None are named in the draft. Their identity and access are unknown.

## Constraints
- Refunds go only to the original payment method (P7).
- The restocking fee is fixed at 10 percent for non-defective items (P4).
- Items must be returned in reasonable condition (P4). The term is undefined.
- Budget, deadline and tech platform: not stated.

## Not in scope
The draft does not mention these. They are out of scope until the requirements author says otherwise:
- Exchanges and store credit.
- Refunds of shipping cost.
- Partial-quantity refunds.
- Chargebacks and disputes.
- Returns logistics (labels, carrier, receiving).

## Open questions
- Is the request window 30 days (P2) or 14 days (P6)? The two cannot both hold. (owner: requirements author)
- Is the window counted from delivery date in both cases? (owner: requirements author)
- What does "processed" in P3 mean? Is approval automatic or manual, and who approves? (owner: requirements author)
- Who decides that an item is defective, and on what proof? (owner: requirements author)
- What counts as "reasonable condition", and what happens to a returned item that fails it? (owner: requirements author)
- Does the refund wait for the item to arrive back, or is it issued on approval? (owner: requirements author)
- Can a request be rejected for reasons other than the window? What does the customer see then? (owner: requirements author)
- What are the measurable targets for "simple and fast" in P5? (owner: requirements author)
- Which order, payment and email systems does Northwind use? (owner: requirements author)
- What if the original payment method is no longer valid? (owner: requirements author)
- Which ticket number applies? (owner: project lead)
