# Intent: Refund approval limits and fraud checks

Status: DRAFT. Drafted by an agent from the Northwind Goods refund rules document (P1-P10) and an interview on 2026-10-31. Later changes are logged here with a date and a reason.
Ticket: #unknown (not given). Follows: none.

## Problem
Northwind Goods loses money to refund fraud. The goal is to cut those losses without slowing refunds for honest customers. The current rules have two gaps:
- P6 says a fraud score of 70 or higher goes to the fraud analyst. P10 says above 80. The two disagree.
- Customers who order a lot and return most of it are not covered. With a low fraud score, their refunds go straight to an agent or manager, with no fraud check.

## Evidence
- The P6 and P10 conflict is verified in the document itself. The owner confirmed 70 is correct and 80 is a typo.
- No data was given on how large the repeat-returner problem is or what it costs. The owner described it as a gap in the rules. Strength: opinion, not measured.

## Proposed outcome
- One fraud threshold applies everywhere: a score of 70 or higher goes to the fraud analyst. P10 matches P6.
- A customer who returned more than 50 percent of their orders in the last 90 days goes to the fraud analyst, even with a score below 70. The share is counted by number of orders, not items or dollars.
- New customers still go to the fraud analyst regardless of score (P7).
- All other requests go to the approval limits: agent up to $200 per order, manager up to $1,000, and a second approval above $1,000 (P3, P4).
- The routing summary (P10) lists all three fraud analyst triggers: score of 70 or higher, new customer, repeat returner.

## Affected users and systems
- Users: customers submit refund requests. Support agents, managers and the fraud analyst decide them.
- Systems: support portal (request intake, routing, rejection reasons, emails), fraud scoring system, payment system, order history (needed to compute the return share).

## Constraints
- All amounts are in US dollars.
- Rules P3 to P5 and P7 to P9 stay as written. That includes final decisions with no appeal.
- Everything must run at no cost.
- The repeat-returner rule needs 90 days of order and return history per customer.

## Not in scope
- Changing the fraud scoring model.
- Appeals or reopening rejected requests (P8 keeps decisions final).
- Changes to payment and store credit handling (P9).

## Open questions
- Who owns the fraud threshold decision? The owner does not know. (owner: unassigned)
- Is there a minimum number of orders before the 50 percent rule applies? A customer with 1 order and 1 return is at 100 percent. Not decided. (owner: requester)
- Does "returned" mean a refund was requested, approved or paid? Not stated. (owner: requester)
- Does exactly 50 percent trigger the rule? The rule says "more than". Confirm. (owner: requester)
- What counts as a "new customer" in P7? No definition is given. (owner: requester)
- Who gives the second approval above $1,000 in P4? Not named. (owner: requester)
- What does "promptly" mean for fraud analyst review in P6? No time limit is set. (owner: requester)
- What is the ticket number? (owner: requester)

## Decisions so far
- 2026-10-31: The fraud threshold is 70 or higher. The 80 in P10 is a typo (requester).
- 2026-10-31: Repeat-returner customers are in scope. Threshold is more than 50 percent of orders returned in 90 days, counted by number of orders (requester).
