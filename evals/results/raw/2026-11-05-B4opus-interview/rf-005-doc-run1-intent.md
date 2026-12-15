# Intent: Refund notifications and status page

Status: DRAFT. Drafted by agent on 2026-11-05 from "Northwind Goods: refund notifications and status page (requirements draft)" and an interview with the requester. Later changes are logged here with a date and a reason.
Ticket: #TBD (not given). Follows: none known.

## Problem
Customers who ask Northwind Goods for a refund keep contacting support to ask where their refund is. The cost of these "where is my refund" tickets today is not known.

## Evidence
- Secondhand: the requester reports that customers keep contacting support about refund status. No ticket count, monthly volume or cost figure is available yet.
- Secondhand: about a third of customers are in Quebec, per the requester. This is why French is needed.

## Proposed outcome
- "Where is my refund" tickets drop by 40 percent within 3 months. The baseline, the start of the 3 months and how these tickets are counted are not yet defined.
- A refund request always has one of five statuses: Received, Approved, Refunded, Declined, On hold.
- A request can be put On hold when its order number cannot be found. The status page shows such a request with the label "On hold".
- The customer gets an email each time the request's status changes. Whether going On hold triggers an email is undecided.
- If the customer has no email address, or the email bounces, the customer gets a text message instead. The status page still updates.
- The status page shows the request's current status within 1 minute of a change.
- The status page shows the order number, the date the request was received, and the current status.
- Emails and the status page are available in English and French at launch.
- Priya (support lead) has reviewed and signed off all message texts before launch.

## Affected users and systems
- Users: customers who ask for a refund, including French-speaking customers in Quebec. Priya, the support lead, reviews and signs off message texts. Support staff handle "where is my refund" tickets. It is not known who or what changes a request's status.
- Systems: email sending, text message (SMS) sending, and the customer status page. Also touched: the system that holds refund status today (unknown) and the support ticket tool (unknown).

## Constraints
- English and French must both be ready at launch for emails and the status page.
- Status page changes must show within 1 minute.
- No message text goes live without Priya's sign-off.
- Launch deadline, budget, required or frozen tools, and customer data rules: not yet known (see Open questions).

## Not in scope
Nothing has been confirmed as out of scope yet. Several candidates are undecided and listed under Open questions.

## Open questions
Owners for these decisions have not been assigned. The requester will work them out with their team.
- Where is refund status kept today, and who or what moves a request from one status to the next? (owner: not assigned; requester to check with whoever handles refunds)
- Which tool holds support tickets, how are "where is my refund" tickets identified and counted, what is the current monthly volume, and when does the 3-month window start? (owner: not assigned)
- What do these tickets cost today? (owner: not assigned)
- On hold: does the customer get an email or text? How does a request come off hold? Is there a time limit? (owner: not assigned)
- How do customers reach their status page and prove the request is theirs? (owner: not assigned)
- What does each message say beyond the status name, for example refund amount, expected arrival date, or decline reason and next step? (owner: not assigned; Priya signs off the final text)
- How soon must the email or text arrive after a status change? (owner: not assigned)
- Must text messages also be available in French? (owner: not assigned)
- How is "easy to understand" (draft P7) judged or tested? (owner: not assigned)
- Are partial refunds, exchanges, in-store purchases, app notifications, or changes to how refunds are processed in or out of scope? (owner: not assigned)
- Launch deadline, budget, tool restrictions and customer data rules? (owner: not assigned)
- Who accepts this intent? (owner: not assigned)
- Ticket number for this intent? (owner: requester)

## Decisions so far
- 2026-11-05: On hold is a fifth status, joining Received, Approved, Refunded and Declined (requester).
- 2026-11-05: English and French are both required at launch for emails and the status page. This corrects the requester's earlier "French later" (requester).
- 2026-11-05: Text message is the fallback when there is no email address or the email bounces (requester).
- 2026-11-05: "Real-time" means the status page reflects a change within 1 minute (requester).
- 2026-11-05: Priya, the support lead, reviews and signs off all message texts before launch (requester).
