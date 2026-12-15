# Northwind Goods - Refund Approval Limits and Fraud Checks

**P1. Purpose.** This document sets the rules for approving customer refunds at Northwind Goods and for running fraud checks on refund requests. The goal is to cut refund fraud losses without slowing down refunds for honest customers.

**P2. Refund request.** The customer submits a refund request in the support portal. The request holds the order number, the items to refund and a short reason written by the customer. The request is then scored and routed as set out below.

**P3. Agent approval limit.** A support agent may approve or reject a refund of $200 or less. The limit applies to the total of all refunds on the same order. All amounts in this document are in US dollars, and all Northwind Goods orders are priced in US dollars.

**P4. Manager approval limit.** A manager approves or rejects refunds above $200 up to and including $1,000. A refund above $1,000 is first reviewed by a manager and then needs a second approval before it is paid.

**P5. Fraud score.** When a request is submitted, the fraud scoring system gives it a score from 0 to 100. A higher score means a higher fraud risk.

**P6. Fraud review.** A request with a fraud score of 70 or higher goes to the fraud analyst before any approval step. The fraud analyst reviews flagged requests promptly. The analyst either clears the request, which then follows P3 and P4, or blocks it, which rejects it.

**P7. New customers.** A request from a new customer goes to the fraud analyst regardless of its fraud score.

**P8. Rejected requests.** When an agent, manager or fraud analyst rejects or blocks a request, they pick a reason from the rejection reason list in the portal. The portal emails that reason to the customer. The decision is final, and the customer cannot reopen or appeal the request.

**P9. Payment.** The payment system refunds the original payment method within 3 business days of final approval. If that payment fails, the payment system issues the amount as Northwind Goods store credit, and the portal emails the customer.

**P10. Routing summary.** Requests with a fraud score above 80, and requests from new customers, go to the fraud analyst. All other requests go straight to the approval limits in P3 and P4.
