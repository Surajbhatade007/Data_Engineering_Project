# HarvestIQ Release 1.0: Decision Log

**Confirmed**: answered by the client in writing. **Assumption**: our working choice until the client agrees. **Pending**: awaited.

| No. | Decision | Status |
|---|---|---|
| D01 | RATE is the final rate after the oil premium or deduction. No worked slip will be sent; we work from the data. | Confirmed |
| D02 | 42% basis price = rate per quintal ÷ (1 + 0.02 × n), where n is the full per cents above or below 42. | Assumption (our formula, from BRD rule 3 and D01) |
| D03 | Untested lots count in volume and are left out of the 42% price comparison. | Assumption |
| D04 | Mandi lots were tested on arrival at the mill; results are in the same file. | Confirmed |
| D05 | Compare Nadbai purchases with the Bharatpur price and show them separately. | Assumption |
| D06 | Use the previous trading day when Bharatpur has no price. | Assumption |
| D07 | Weight weekly average prices by quantity. | Assumption |
| D08 | Compare MSP weeks with the weeks just before and after. | Assumption |
| D09 | Days to pay = PAY_DATE − TXN_DATE; a blank means unpaid. | Assumption |
| D10 | Margins, storage return and rejection are not needed. | Confirmed |
| D11 | Oil and cake sales are left out; context only. | Confirmed |
| D12 | Work from the files as they are and record assumptions for undecided points. | Confirmed |
| D13 | QTY is the weight before the moisture deduction; apply BRD rule 4. | Assumption |
| D14 | Use OIL_PCT, not GRADE; GRADE never fills a missing reading. | Assumption |
| D15 | Blank MARKET is "unknown": counted in volume, left out of gate against mandi. | Assumption |
| D16 | Take MSP weeks from official centre dates, not the "MSP centre band" remark. | Assumption |
| D17 | Tara means Taramira and is shown apart. | Assumption |
| D18 | Keep and flag transaction numbers that have conflicting details. | Assumption |
| D19 | Flag amount mismatches and check tenfold cases before using them in prices. | Assumption |
| D20 | Flag payments dated before purchase and leave them out of average days to pay. | Assumption |
| D21 | Blank farmer code is "unknown"; keep shared codes as recorded and flag them. | Assumption |
| D22 | Use the purchase register format Rakesh ji shares; do not propose a new one. | Confirmed |
| D23 | Receive the purchase register format through the Team Workspace. | Pending |
| D24 | Do not assume the lab register's "Slip" is the same as TXN_NO. | Assumption |
