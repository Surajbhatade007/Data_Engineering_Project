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
| D25 | Client approved starting the first slice, based on a design summary; full document not opened. | Confirmed |
| D26 | No build past the first slice until the client approves the next step. | Confirmed |
| D27 | Bharatpur modal price is treated as already on the 42% basis. | Assumption: unconfirmed, accepted by client for now (27 Dec 2026) |
| D28 | Full per cents are counted toward zero from 42 (42.5% and 41.5% get no adjustment). | Assumption |
| D29 | Oil bounds are 38.0% to 46.0% inclusive; outside lots count in volume, not in price comparison. | Assumption: unconfirmed |
| D30 | Sale rows are set aside as out of scope; exact duplicates and test rows are set aside. | Assumption |
| D31 | 27 Dec 2026: client cleared the first slice, based on the revised text and summary; full document not opened. No build past it until she approves the next step. | Confirmed |
| D32 | Blank moisture gets no weight deduction and is flagged. | Assumption |
| D33 | Sarson, SARSO, Mustard and Rai are all mustard. | Assumption |
| D34 | Year-first dates are read as written; all others are read day-first. | Assumption |
| D35 | Client received the pull request and documents on the design; design still not approved. First slice only until written approval. | Confirmed |
| D36 | Client (Pooja) asked for a list of villages with the best oil content (relates to R18). We propose a ranked village table with tested-lot counts; client's decision awaited. | Pending |
| D37 | Suresh Garg asked to show the average premium only, not deductions. We propose this as a display change, with lot counts, and keep checking and storing deductions (R17); confirmation awaited. | Pending |
