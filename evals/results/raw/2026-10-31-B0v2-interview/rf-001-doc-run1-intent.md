# Intent: Customer refund requests

Status: DRAFT. Drafted by an agent from the "Northwind Goods: refund requests (requirements draft)" document. Later changes are logged here with a date and a reason.
Ticket: # not given. Follows: none known.

## Problem
A Northwind Goods customer who receives an order has no defined way to ask for a refund. The draft describes the rules but leaves several unclear or in conflict. If built as written, the store cannot tell which requests to accept, and customers cannot tell what they will get back. The cost of the problem (volume, lost sales, support load) is not stated.

## Evidence
- Source is one requirements draft. Strength: opinion, not verified. No order, refund or complaint data is given.
- The draft contradicts itself on the time limit: P2 says 30 days from delivery, P6 declines requests after 14 days.

## Proposed outcome
- A customer can submit a refund request with an order number and a reason.
- A request is accepted only inside the refund window (length to be settled, see Open questions).
- A late request is declined, and the customer is told.
- A defective item is refunded at full price. Any other item is refunded at price minus a 10 percent restocking fee.
- The refund is paid to the original payment method.
- The customer gets an email when the request is received and another when the refund is issued.
- The flow is simple and fast. This must be turned into a checkable measure first (see Open questions).

## Affected users and systems
- Users: customers submit requests and get the refund and emails. Store staff handle returns and approvals (inferred, the draft does not name them).
- Systems: order records, payment processing, email sending. Which ones exist today is not stated.

## Constraints
- Window is counted from delivery, not order date.
- Request must include order number and reason.
- Returned items must be in "reasonable condition" (undefined).
- Refund goes to the original payment method only.
- Restocking fee is 10 percent, and does not apply to defective items.

## Not in scope
Not covered by the draft. Inferred, to confirm in plan review:
- Exchanges, store credit and partial refunds.
- Return shipping labels and cost.
- Fraud checks and abuse limits.
- Orders paid by a method that cannot be refunded.

## Open questions
- Is the window 30 days (P2) or 14 days (P6)? (owner: requirements author)
- What does "processed" mean in P3? Is approval automatic or does a person review each request? (owner: requirements author)
- Who decides an item is defective, and on what proof? (owner: requirements author)
- What is "reasonable condition", and who judges it? What happens if the item fails the check? (owner: requirements author)
- Does the refund happen before or after the item is received back? (owner: requirements author)
- Who pays return shipping? Is it refunded? (owner: requirements author)
- What is "simple and fast" as a measure, such as time to issue a refund or steps for the customer? (owner: requirements author)
- Is the 10 percent fee taken from the item price only, or from tax and shipping too? Are original shipping costs refunded? (owner: requirements author)
- What happens to a late request besides a decline? Is there an appeal or exception path? (owner: requirements author)
- Which systems exist today for orders, payments and email? (owner: settled in plan review)
- What is the ticket number? (owner: requirements author)

## Decisions so far
None.
