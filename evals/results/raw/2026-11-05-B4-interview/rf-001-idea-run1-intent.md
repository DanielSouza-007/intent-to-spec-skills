# Intent: Online refund requests after delivery

Status: DRAFT. Drafted by an AI business analyst from the requester's one-line idea and an interview on 2026-11-05. Later changes are logged here with a date and a reason.
Ticket: # not yet assigned. Follows: none known.

<!--
Template v0 (ticket #26). Sections follow the playbook's Stage 1 intent: problem, proposed outcome,
affected users and systems, constraints, open questions. Status, ticket, not in scope, decisions and
evidence are this project's additions. Keep the whole file to about one page.
-->

## Problem
Customers ask for refunds by email. Per the requester, this causes a lot of back-and-forth for the support team. Cost is not quantified: there are no figures for staff time, lost customers or errors. Gift-order refunds are also described as "a headache", but what goes wrong with them today has not been pinned down.

## Evidence
- Requester's own account (secondhand, no data): refunds are requested by email and cause back-and-forth for support.
- No measured baseline exists for refund-related support emails, staff time or lost customers.

## Proposed outcome
- A customer with a website account can request a refund online after their order arrives, instead of by email.
- A request is allowed only within 30 days of delivery, for items in reasonable condition: unused, with original tags and packaging. Opened electronics count as used.
- Priya (support lead) approves or rejects every request.
- After approval, Tom (finance clerk) issues the money in the payment system within 5 business days of approval.
- For gift orders, the gift recipient (not the buyer) requests the refund, and it is paid as store credit to the recipient, not to the buyer's card.
- Success: refund-related support emails drop by half within 3 months of launch.

## Affected users and systems
- Users: customers (including gift recipients) submit requests. Priya reviews each request. Tom issues payments.
- Systems: the website's customer accounts; the payment system Tom uses; the system holding orders and delivery dates (unknown). How Priya and Tom see and act on requests is undecided.

## Constraints
- 30-day window from delivery; item condition rule as above; approval by Priya on every request; payout within 5 business days of approval.
- Launch date: not decided. Budget: not decided.
- Platform, technical and legal or privacy limits: unknown to the requester.

## Not in scope
Nothing has been explicitly excluded by the requester. Handling of undecided cases (see Open questions) is not specified here until decided.

## Open questions
- Are refunds allowed to be partial, or must they be full? (owner: requester, likely)
- What happens to the returned item? (owner: requester, likely)
- What happens to requests after 30 days? (owner: requester, likely)
- What happens to items not in reasonable condition? (owner: requester, likely)
- What happens for gift orders where the recipient's details are unknown? (owner: requester, likely)
- What happens after Priya rejects a request (for example, can the customer appeal)? (owner: requester, likely)
- What exactly goes wrong with gift-order refunds today? (owner: requester)
- Which system holds orders and delivery dates, and how do requests reach Priya and Tom? (owner: to be settled in plan review, with technical input)
- How many refund-related support emails are there today, to serve as the baseline for the 50% target? (owner: requester)
- Launch date and budget. (owner: requester)
- Any platform, privacy or legal limits on refunds and customer data. (owner: requester, to be checked in plan review)
- Final decision-maker and deadline for the undecided rules: requester said they would probably decide, but no date is set. (owner: requester)

## Decisions so far
- 2026-11-05: 30-day window from delivery; condition rule as stated; Priya approves every request; Tom issues payment within 5 business days of approval; gift refunds go to the recipient as store credit; success is a 50% drop in refund-related support emails within 3 months of launch (requester).
