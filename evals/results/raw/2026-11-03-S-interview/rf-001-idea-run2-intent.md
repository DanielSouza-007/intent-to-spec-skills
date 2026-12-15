# Intent: Online refund requests after delivery

Status: DRAFT. Drafted by the intent interviewer from a one-line request ("We want customers to be able to ask for a refund online after their order arrives.") and an 8-question interview.
Not covered: limits (cost, time, data, frozen items), what is out of scope, which systems besides the payment system are touched, who owns this intent, and what supports the claim that gift purchases cause trouble.
Ticket: not given. Follows: none given.

## Problem
Customers email support to ask for refunds after their order arrives. The person wants fewer of those emails. They have not looked closely at what goes wrong today, so the specific failure and its cost are not known. They also said gift purchases are "a bit of a headache" but do not know how often this causes trouble.

## Evidence
- The person states that customers email support about refunds. No count or baseline was given.

## Proposed outcome
- A customer can ask for a refund online after their order arrives.
- A request is eligible only if it comes within 30 days of delivery and the item is in reasonable condition. Reasonable condition means unused, with original tags and packaging. Opened electronics count as used.
- Priya (support lead) approves every request.
- For a non-gift order, Tom (finance clerk) issues the money in the payment system. It goes back to the card. Any part paid with store credit goes back as store credit.
- For a gift purchase, the recipient can request the refund. It is paid as store credit to the recipient, not to the buyer's card.
- Success: refund-related support emails drop by half within 3 months of launch. Check, and who checks it: not stated.

## Affected users and systems
- Users: customers who request refunds, gift recipients, Priya (approves), Tom (issues money).
- Systems: the payment system. Others not named.

## Constraints
None stated.

## Not in scope
Not stated.

## Open questions
- What exactly goes wrong today with refund requests, and what does it cost? (owner: the person who gave the input)
- How often do gift purchases cause trouble today? (owner: to be named)
- How is the delivery date known, for the 30-day check? (owner: to be named)
- What happens to the item once a refund is requested? (owner: to be named)
- What happens to a request that Priya does not approve? (owner: to be named)
- What happens to a request that comes in after 30 days? (owner: to be named)
- What is the current number of refund-related support emails, as a baseline for the "half" target? (owner: to be named)
