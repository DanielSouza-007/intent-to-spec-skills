# Intent: Customer refund requests

Status: DRAFT. Drafted by an agent from the Northwind Goods refund requirements draft and an interview with the requester. Later changes are logged here with a date and a reason.
Ticket: unknown. Follows: none.

## Problem
Customers email support often about refunds. The requester has not looked at the emails in detail, so the cause is not known. Today Priya (support lead) approves every refund request and Tom (finance clerk) issues the money in the payment system. Where the delay or confusion sits is not yet known.

## Evidence
- Customers email support a lot about refunds. Strength: secondhand. Not counted or sampled.
- Gift purchases cause trouble. Strength: secondhand. No detail given.
- No baseline exists for refund-related support emails or for time to refund.

## Proposed outcome
- A customer can submit a refund request in under 3 minutes.
- A refund is issued within 5 business days of approval.
- Refund-related support emails drop by half within 3 months of launch.
- A request needs an order number and a reason.
- Requests made within 30 days of delivery are accepted for review. Later requests are declined.
- A defective item gets the full price back. Any other item gets the price back minus a 10 percent restocking fee.
- The refund goes to the original payment method.
- The customer gets one email when the request is received and one when the refund is issued.

## Affected users and systems
- Users: customers (submit requests, receive emails). Priya (approves). Tom (issues refunds).
- Systems: the payment system, the support email inbox, and whatever holds order and delivery data. The last one is not yet named.

## Constraints
- Refund window is 30 days from delivery.
- Items must be returned in reasonable condition. The term is not yet defined.
- Refunds go to the original payment method.
- Current approval and payout roles (Priya, Tom) are the starting point. Whether they change is not decided.

## Not in scope
- Gift purchases. The requester called them a headache but gave no rules. Needs its own decision or intent.
- The 14-day limit in P6. It is obsolete and removed.

## Open questions
- What should the agent build: a request form, automated decisions, the emails, or a mix? (owner: requester)
- What are the main reasons customers email support about refunds today? (owner: requester, by sampling recent emails)
- Does Priya still approve every request, or should some be decided automatically? (owner: requester)
- Who decides that an item is defective, and on what proof? (owner: requester with Priya)
- What counts as "reasonable condition" for a returned item? (owner: requester)
- Who pays return shipping, and does the refund wait for the item to arrive? (owner: requester)
- What is the current count of refund-related support emails, to measure the halving against? (owner: requester)
- Which system holds order and delivery dates? (owner: requester)
- What is the ticket number, and who accepts this intent? (owner: requester)

## Decisions so far
- 2026-10-31: The limit is 30 days from delivery. The 14 days in P6 is left over from an old policy and is wrong (requester).
- 2026-10-31: Success is measured by submit time under 3 minutes, refund within 5 business days of approval, and refund-related support emails halved within 3 months of launch (requester).
