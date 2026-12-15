# Northwind Goods: refund request form (requirements draft)

**P1. Purpose.** This document describes the form a customer fills in to ask for a refund at Northwind Goods. The goal is that at least 90 percent of requests arrive complete on the first try.

**P2. Fields.** The form has four required fields: order number, item, reason and email address. The reason is chosen from a fixed list: defective, wrong item, changed mind or other.

**P3. Validation.** The form checks that the order number exists and that the order was delivered within the last 30 days. If a check fails, the form shows a message that names the failed check and does not submit the request.

**P4. Submission.** When all checks pass, the form creates a refund record with the status Received and shows the customer a confirmation with the record number.

**P5. Ownership.** The support team lead owns the form and approves any change to its fields.

**P6. Handoff.** A support agent picks up each Received record within one business day and sets it to Approved or Declined. A decline needs a written note.

**P7. Several items.** The customer selects one item per request. To return several items, the customer submits one request for each item.

**P8. Measure.** Each month, the support team lead reports the share of requests that arrived complete on the first try.
