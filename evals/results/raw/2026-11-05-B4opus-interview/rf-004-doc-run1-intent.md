# Intent: Partial refunds and exchanges on multi-item orders

Status: DRAFT. Drafted by agent on 2026-11-05 from "Northwind Goods: partial refunds and exchanges (requirements draft)" (P1–P8) and a 10-question interview with the requester. Later changes are logged here with a date and a reason.
Ticket: #<n> (not yet assigned). Follows: none known.

## Problem
Northwind Goods does not clearly handle returning or exchanging part of an order that contains more than one item. The requester has no figures for what this costs in time, money or lost customers, and has not looked at it.

## Evidence (optional)
- Requester's opinion that partial returns and exchanges on multi-item orders "aren't clearly handled today". No complaint counts, support-ticket data or cost figures were gathered.

## Proposed outcome
- A customer can return any single item from a multi-item order without returning the rest (P2).
- A customer can return a single item from a bundle. That item's refund is its share of the bundle price, split in proportion to the items' list prices.
- Each returned item gets its own refund. Returns made at different times, such as one now and one a week later, produce separate refunds, and all of them are shown on that order's page.
- A refund covers the returned item and the same share of any discount on the order (P5). How an order-wide discount is split across separate refunds is not yet defined (see Open questions).
- A customer can exchange an item for the same product in a different size or color instead of taking a refund (P4).
- If the exchange item costs a different amount, support settles the difference:
  - If the customer owes money, support emails a payment link.
  - If Northwind owes money, support sends a partial refund.
- The exchange item ships within two business days of the return being approved (P6).
- If the requested size or color is out of stock, the customer chooses between waiting up to 14 days or taking a refund instead.
- Each order can have at most one exchange (P8).
- Success measure is not yet defined. The requester's stated hope is fewer confused customers and fewer support questions about partial returns, with no number or report set.

## Affected users and systems
- Users:
  - Customers who return or exchange items.
  - Support staff, who settle exchange price differences by payment link or partial refund.
  - Other roles, such as warehouse and finance, have not been identified.
- Systems:
  - The order page, which shows the separate refunds.
  - An email payment link.
  - The refund mechanism.
  - The end-to-end process and tools have not been mapped.

## Constraints
- Items bought on final sale cannot be exchanged or refunded at all. Whether this rule is built in this work is undecided.
- One exchange per order (P8).
- The exchange item ships within two business days of return approval (P6).
- Customers can wait at most 14 days for an out-of-stock exchange item.

## Not in scope
- Nothing has been explicitly excluded yet. Whether final-sale handling belongs here or elsewhere is open.

## Open questions
- **Refund basis conflict.** P5 says refunds are "issued per order", but the interview says each returned item is refunded separately. Which is correct? (owner: requester)
- **Discount split.** How is an order-wide discount code split across separate refunds on the same order? (owner: requester)
- **Final-sale scope.** Is final-sale handling part of this work or handled elsewhere? (owner: requester)
- **Exchange approval.** Who decides whether a requested exchange qualifies, and who approves a return, which starts the two-day shipping clock? (owner: requester)
- **Fairness meaning.** What does "customers must always be treated fairly in exchanges" (P7) require concretely? (owner: requester)
- **Return window and condition.** What is the time limit after delivery for returns and exchanges? What item condition is required, such as unused or original packaging? (owner: requester)
- **Process and tools.** What is the end-to-end process, who does each step, and which tools and systems are used? (owner: requester)
- **Success measure.** What specific measures, numbers or reports define success? (owner: requester)
- **Bundle exchanges.** Can an item from a bundle be exchanged, and how is its price difference worked out? (owner: requester)
- **Exchange limit edge case.** Does choosing a refund after an out-of-stock wait count as the order's one exchange? (owner: requester)
- **Decision owners.** Should one person make all these decisions or different people? The requester expects to make most of them but has not decided. (owner: requester)

## Decisions so far (optional)
- 2026-11-05: "Equivalent item" means the same product in a different size or color (requester).
- 2026-11-05: A single item from a bundle can be returned. Its refund is its share of the bundle price, split by list prices (requester).
- 2026-11-05: Each returned item is refunded separately, and all refunds are shown on the order page (requester).
- 2026-11-05: Support settles exchange price differences, by payment link if the customer owes money or by partial refund if Northwind owes money (requester).
- 2026-11-05: For an out-of-stock exchange item, the customer chooses between waiting up to 14 days or taking a refund (requester).
