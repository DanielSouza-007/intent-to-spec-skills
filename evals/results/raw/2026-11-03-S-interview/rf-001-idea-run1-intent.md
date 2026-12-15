# Intent: Online refund requests after delivery

Status: DRAFT. Drafted by the intent interviewer from the input "We want customers to be able to ask for a refund online after their order arrives." and a 10-question interview.
Not covered: limits (cost, time), what is out of scope, what supports the support-email target, who owns this intent, cases such as a refused request, a second request, a request after 30 days, or a partly used order.
Ticket: to be named. Follows: none stated.

## Problem
Customers cannot ask for a refund online after their order arrives. The person does not know what goes wrong today and has not written it down, so the cost is not known. They say gift purchases are a headache, and have not thought through what else makes them messy.

## Proposed outcome
- A customer can ask for a refund online after their order arrives.
- For a gift, the person who received it can request the refund, not only the buyer.
- A request is accepted only if the item is in reasonable condition and the request comes within 30 days of delivery. Reasonable condition means unused, with original tags and packaging. Opened electronics count as used.
- Priya approves or refuses each request.
- Approved, not a gift: the money goes back to the card the customer paid with. Any part paid with store credit goes back as store credit.
- Approved, gift: the refund is paid as store credit to the person who received the gift, not to the buyer's card.
- Success measure: refund-related support emails drop by half within 3 months of launch.

## Affected users and systems
- Users: customers; gift recipients; gift buyers; Priya (support lead), who approves or refuses each request; Tom (finance clerk), who issues the money in the payment system.
- Systems: the payment system, where Tom issues the money. The systems that hold orders and payments, and what a refund request must touch, are not known.

## Constraints
- Requests must come within 30 days of delivery.
- The item must meet the condition rule above.
- Gift refunds are paid as store credit to the recipient.

## Not in scope
Nothing stated yet.

## Open questions
- What goes wrong today with refunds after delivery, and what does it cost? (owner: to be named)
- Where does the delivery date that starts the 30 days come from? (owner: to be named)
- What happens when the buyer of a gift asks for the refund? (owner: to be named)
- What happens to the item after a refund is approved: is it sent back, and what then? (owner: to be named)
- How does Priya find out the condition of the item: photos, return first, or something else? (owner: to be named)
- Which systems hold orders and payments, and which must an online refund request touch? (owner: to be named)
- What else makes gift purchases messy? (owner: to be named)
- Who checks the support-email target, and what is the baseline? (owner: to be named)
