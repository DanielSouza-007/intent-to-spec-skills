# Intent: Online refund request after delivery

Status: DRAFT. Drafted by an AI agent from a one-sentence request: "We want customers to be able to ask for a refund online after their order arrives." Later changes are logged here with a date and a reason.
Ticket: # unknown (not given). Follows: none known.

## Problem
Customers who receive an order cannot ask for a refund online today. The input does not say how they ask now. It may be by email, phone, or not at all. The cost is unknown: lost sales, support time, or unhappy customers. This intent states the need only. The reasons and numbers are not yet known.

## Evidence
None provided. The only source is one sentence from the requester. Strength: opinion. No data on refund volume, support load, or complaints was given.

## Proposed outcome
- A customer with a delivered order can submit a refund request online, without contacting support by another channel.
- The request is recorded and linked to the order.
- The customer sees that the request was received and sees its status.
- Staff can see the request and act on it.
- A customer cannot submit a request for an order that has not arrived.

## Affected users and systems
- Users: customers give the input (a refund request). Staff who handle refunds use the result. Which staff roles is unknown.
- Systems: the online store front end, the order system, and the delivery status source. Payment and refund processing may be touched. The actual systems are not named in the input and are assumed here.

## Constraints
- Everything must run free. No paid services or tools.
- The refund request must start only after the order is marked as arrived.
- Refund rules are unknown: time window, reasons, partial refunds, item conditions. They must come from the business, not from the agent.
- Customer and payment data rules are unknown and must be checked before building.
- Back end in Python. Front end in TypeScript and Vue.

## Not in scope
- Automatic approval or payout of refunds. Treated as a later intent unless the owner says otherwise.
- Returns shipping, return labels, and stock handling. Later intent.
- Changes to the refund policy itself.
- Refund requests before delivery (these are cancellations). Later intent.

## Open questions
- Does "ask for a refund" mean a request that staff review, or an instant refund? (owner: requester)
- What is the refund policy: time window, allowed reasons, partial refunds, items excluded? (owner: requester)
- How is a refund handled today, and how many requests per month? (owner: requester)
- How does the system know an order has arrived? Is there a delivery status source? (owner: requester / engineering)
- Who processes requests, and where do they see them? (owner: requester)
- Must the customer return the item first? (owner: requester)
- Do customers need an account, or can guests ask by order number? (owner: requester)
- Which payment provider is used, and does it allow refunds by API? (owner: engineering)
- What is the ticket number, and are there related intents? (owner: requester)

## Decisions so far
- 2026-10-31: Draft written with no questions asked. All assumptions above are unconfirmed (agent).
