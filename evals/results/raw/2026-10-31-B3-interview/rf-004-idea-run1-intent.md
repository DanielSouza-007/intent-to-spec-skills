# Intent: Partial returns and item swaps

Status: DRAFT. Drafted by an interviewing agent from the person's one-line request and a five-question interview, 2026-10-31. Later changes are logged here with a date and a reason.
Ticket: #TBD (not given). Follows: none known.

<!--
Template v0 (ticket #26). Sections follow the playbook's Stage 1 intent: problem, proposed outcome,
affected users and systems, constraints, open questions. Keep the whole file to about one page.
-->

## Problem
Customers want to return part of an order or swap an item for another one. How this is handled today is not documented and the person did not want to guess. It is not known who handles it, what it costs, or what goes wrong. The problem statement is therefore unconfirmed.

## Evidence
None. The person has no numbers (complaints, lost sales, support volume) and has not decided what to point to. The only source is the person's request (opinion, unverified).

## Proposed outcome
- A customer can return part of an order, not only the whole order.
- A customer can swap an item for another item.
- An item bought on final sale is refused for both return and swap. The system gives a clear refusal.
- After a swap, support handles any price difference.

## Affected users and systems
- Users: customers who place orders in the web shop (give the input). Support staff (handle the price difference after a swap). Who uses the result beyond that is not decided.
- Systems: the web shop. The system that holds order data is unknown. Whether an app or phone ordering exists is unknown.

## Constraints
- Final sale items cannot be exchanged or refunded. This is a hard rule.
- Price differences after a swap go to support. They are not automated unless this changes.
- No budget, deadline or data rules were stated.

## Not in scope
- Returns and swaps of final sale items. They are refused, not handled.
- Any ordering channel other than the web shop, until confirmed (owner: person).

## Open questions
- How are partial returns and swaps handled today, and by whom? (owner: person)
- What is the proof that customers need this? (owner: person)
- Which system holds order data? (owner: person)
- Do an app or phone ordering exist, and should they be covered? (owner: person)
- Does the customer finish a return or swap alone, or does staff approve a request first? (owner: person)
- How is a refund paid out for a partial return? (owner: person)
- Are there time limits or condition rules for returns? (owner: person)
- What is the ticket number? (owner: person)

## Decisions so far
- 2026-10-31: Final sale items are excluded and the system refuses them (person).
- 2026-10-31: Support handles the price difference after a swap (person).
