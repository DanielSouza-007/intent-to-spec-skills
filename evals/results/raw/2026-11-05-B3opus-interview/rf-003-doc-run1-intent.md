# Intent: Fix and clarify refund approval and fraud check rules

Status: DRAFT. Drafted by agent from the person's policy document "Northwind Goods - Refund Approval Limits and Fraud Checks" (P1–P10) and an interview on 2026-11-05. Later changes are logged here with a date and a reason.
Ticket: #TBD. Follows: Northwind Goods - Refund Approval Limits and Fraud Checks (policy document).

## Problem
The refund policy contradicts itself and leaves key rules undefined. P6 sends requests with a fraud score of 70 or higher to the fraud analyst, but P10 says only scores above 80 go there. "New customer" (P7), "promptly" (P6) and the second approver for refunds above $1,000 (P4) are not defined. There is also no rule for customers who order a lot and return most of it. Staff and any system built from this document could route requests differently, which risks letting fraud through or delaying refunds for honest customers. That works against the policy's goal of cutting fraud losses without slowing honest refunds.

## Evidence (optional)
- Verified primary: the P6 and P10 thresholds conflict in the document. The person confirmed that 70 or higher is correct and that the 80 in P10 is a typo.
- Opinion (person): customers who return more than 50% of their orders over 90 days are a fraud risk. No loss data has been provided yet.

## Proposed outcome
- P10 sends requests with a fraud score of 70 or higher to the fraud analyst, matching P6. No paragraph contradicts another.
- P7 defines a new customer as one whose first order was less than 60 days before the refund request. Account age does not count.
- A new rule sends requests from customers who returned more than 50% of their orders in the last 90 days to the fraud analyst, whatever their fraud score.
- P6 says the fraud analyst reviews flagged requests within 1 business day.
- P4 names the finance director (Maria) as the second approver for refunds above $1,000.
- P10's routing summary lists all three fraud analyst triggers: score of 70 or higher, new customer, and high return rate.

## Affected users and systems
- Users: customers who request refunds; support agents, managers, the fraud analyst and the finance director (Maria), who apply the rules; the policy owner, who approves the changes.
- Systems: the policy document. These systems apply the rules but are not changed by this intent: the support portal (requests, routing, rejection reasons, emails), the fraud scoring system and the payment system.

## Constraints
- All amounts are in US dollars.
- Rules the person did not ask to change stay as they are: the $200 agent limit per order total (P3), the $200–$1,000 manager band (P4), final rejections with no appeal (P8), and payment within 3 business days with a store credit fallback (P9).
- The fraud analyst review happens before any approval step.

## Not in scope
- Changing the support portal routing logic or the fraud scoring system to enforce these rules. The agent recommends a later intent once the policy is accepted (owner: policy owner).
- Changing approval amounts, the appeal policy or payment timing.

## Open questions
- Can the same manager give both approvals for a refund above $1,000, or must they be different people? Does the manager review count as the first of the two approvals? (owner: policy owner)
- What happens if the fraud analyst does not review a request within 1 business day? Options include escalating it, sending it to a backup analyst, or holding it. (owner: policy owner)
- For the 50% return rule, does a partial return count as a returned order? Is the 90 days measured back from the refund request date? (owner: policy owner)
- Do the manager limits in P4 also apply to the total of all refunds on the same order, as P3 does for agents? (owner: policy owner)
- Should a later intent change the support portal to enforce these rules? (owner: policy owner)
- What is the ticket number? (owner: policy owner)

## Decisions so far (optional)
- 2026-11-05: The fraud review threshold is a score of 70 or higher. P10's "above 80" is a typo to be fixed (person).
- 2026-11-05: A customer is new if their first order was less than 60 days ago (person).
- 2026-11-05: Customers who return more than 50% of their orders over 90 days go to the fraud analyst, whatever their score (person).
- 2026-11-05: The second approval for refunds above $1,000 comes from the finance director, Maria (person).
- 2026-11-05: The fraud analyst's review deadline is 1 business day (person).
- 2026-11-05: This intent covers only the policy document. The person left the build scope to the agent, and the agent recommends fixing the rules first (agent; pending the person's acceptance).
