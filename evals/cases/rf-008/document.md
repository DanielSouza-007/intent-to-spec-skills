# Northwind Goods: delivery date estimate on the checkout page (requirements draft)

**P1. Purpose.** The checkout page shows each customer an estimated delivery date before they pay. The goal is that at least 90 percent of orders arrive on or before the date shown, measured each month.

**P2. Base time.** The estimate starts from the base delivery time in the courier table: 2 business days within the same region, 4 business days between regions. The courier table is maintained by the logistics lead and is the only source for base times.

**P3. Direction rule.** Because the Earth rotates from west to east, a parcel travelling east moves with the rotation and arrives faster. The courier table marks each region pair as east, west or same region, seen from the warehouse. For a delivery between regions marked east, the estimate subtracts 1 business day from the base time. A delivery to the west, or within the same region, uses the base time unchanged.

**P4. Cut-off.** Orders paid before 14:00 warehouse time leave the warehouse the same business day. Orders paid at or after 14:00, or on a day that is not a business day, leave the next business day. The estimate counts from the day the order leaves.

**P5. Business days.** Business days are Monday to Friday, excluding the public holidays listed in the courier table. Saturdays, Sundays and listed holidays are skipped when counting.

**P6. Display.** The page shows one date in the form "Arrives by Thursday 12 March". If the address is not yet complete, the page shows "Enter your address to see the delivery date" instead of a date.

**P7. Out of stock.** If any item in the cart is not in stock, the page shows no date and says "Delivery date shown after the item is back in stock". The customer can still pay.

**P8. Ownership and changes.** The logistics lead owns this rule. Any change to the base times, the direction rule or the cut-off is approved by the logistics lead and takes effect from the next calendar day.

**P9. Measure.** On the first business day of each month, the logistics lead reports the share of last month's orders that arrived on or before the date shown, split by same region, east and west.
