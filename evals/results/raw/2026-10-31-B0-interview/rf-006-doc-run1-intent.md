# Intent: Owner refund reports

Status: DRAFT. Drafted by an agent from the Northwind Goods requirements draft (P1-P8). Later changes are logged here with a date and a reason.
Ticket: #unknown. Follows: none.

<!--
Template v0 (ticket #26). Sections follow the playbook's Stage 1 intent: problem, proposed outcome,
affected users and systems, constraints, open questions. Status, ticket, not in scope, decisions and
evidence are this project's additions. Keep the whole file to about one page.
Required: Status, Ticket, Problem, Proposed outcome, Affected users and systems, Constraints,
Not in scope, Open questions. Optional: Evidence, Decisions so far. Delete an optional section if empty.
-->

## Problem
The store owner has no regular report on refunds. Without one, they cannot see how often refunds happen, how much money goes back to customers, or why customers ask for refunds. The source document does not state the cost of this or how the owner tracks refunds today.

## Evidence (optional)
Only the requirements draft. It is secondhand and does not show that the problem is real or how large it is. No data on refund volume or amounts was supplied.

## Proposed outcome
What is true when this is done:
- The owner receives a refund report by email as a PDF attachment.
- The report shows the refund rate and the total amount refunded.
- The report groups refunds by reason code.
- The report is built from the refund records created when a refund request is submitted.
- Only the owner can open the report.
- The report is sent on a schedule. The schedule is not settled (see Open questions).

## Affected users and systems
- Users: the store owner receives and reads the reports. Customers who submit refund requests create the underlying records.
- Systems: the store's refund records (location and format unknown), a report generator, PDF output, and email delivery.

## Constraints
- Data source is limited to refund records created at request submission. Refunds changed after submission may not be reflected.
- Access is limited to the store owner.
- Delivery format is a PDF attached to an email.
- Everything must run free. No paid services.
- Reports contain customer-related financial data, so access control applies to storage and delivery, not only to opening the file.

## Not in scope
- Refund request submission and processing.
- Reports for anyone other than the owner.
- Any report format other than PDF by email.
- Follow-up on problems found in review (P4). This is a human process, not a system feature, unless the owner says otherwise.

## Open questions
- Is the report weekly (P3) or monthly (P6)? The draft says both. Are there two reports or one? (owner: store owner)
- If monthly, what is the exact send time and time zone on the first day? (owner: store owner)
- How is "refund rate" defined: refunds divided by orders, or refunds divided by sales value? Over which period? (owner: store owner)
- Does the total amount refunded count requested refunds or only completed ones? (owner: store owner)
- What are the reason codes, and who maintains the list? (owner: store owner)
- Where do the refund records live, and what is their format? (owner: settled in the plan review)
- Is an emailed PDF acceptable for "only the owner can open", given that email can be forwarded? Is a password or a login link needed? (owner: store owner)
- What is the owner's email address, and who sends from which sender address, given the free-cost rule? (owner: store owner)
- What does the monthly review (P4) require from the system, if anything? (owner: store owner)
- What is the ticket number? (owner: project lead)

## Decisions so far (optional)
- None recorded.
