docs/update-design-decision-log
# Design Document — Mustard Seed Procurement Analytics

**Client Approval Status:** Pending  
**Last Updated / Date Sent to Client:** 27 Dec 2026  

---

## Data flow
- **Input files:** 12 monthly client procurement files (gate and mandi purchases), mandi lab/test result records (oil percentage), Bharatpur daily benchmark (modal) prices, and MSP centre data.
- **Cleaning steps:** Standardise dates, units, and mandi/centre names; join mandi purchase records with corresponding mandi test results; handle missing values; remove duplicates; strip any PII fields; and validate schema and ranges using Polars/pandas.
- **Output tables:** Cleaned Parquet files queried through DuckDB and served to the Streamlit dashboard, alongside a quarantine table for flagged/rejected records.

---

## Tables

### Raw tables
- `raw_procurement`: Unmodified monthly purchase records from gate and mandi buying (date, source, lot/transaction ID, quantity, price, oil percentage).
- `raw_mandi_test_results`: Lab/quality test results for mandi lots (date, mandi name, lot/transaction ID, tested oil percentage).
- `raw_market_prices`: Daily Bharatpur benchmark (modal) prices.
- `raw_msp_centres`: MSP procurement centre locations, active dates, and volumes.

### Clean tables
- `clean_procurement`: Deduplicated, type-cast procurement records with standardised dates and locations, enriched with mandi test results where applicable, validated oil-percentage values, and zero PII.
- `clean_market_prices`: Cleaned daily Bharatpur benchmark (modal) price series aligned to procurement dates.
- `mart_procurement_comparison`: Joined analytical table comparing gate and mandi buying prices against the Bharatpur benchmark on a 42% oil basis, alongside MSP centre volume impact.
- `quarantine_procurement`: Rejected or out-of-range records retained separately with failure reasons for audit and client review.

---

## Measures & Assumptions
- **42% oil-basis adjusted price:** Adjusts purchase price by **2% of the price for each full 1% of oil above or below 42%**, allowing fair comparison across lots:
  - Formula: `adjusted_price_42 = price * (1 + 0.02 * (42 - oil_pct))`
- **Bharatpur benchmark assumption:** The daily Bharatpur modal price is assumed to be quoted on a **42% oil basis** and is used directly as the 42%-basis benchmark for spread calculations.
- **Gate vs. Mandi vs. Bharatpur spread:** Difference between the 42% oil-basis gate price, 42% oil-basis mandi price (using mandi test results), and the Bharatpur benchmark (modal) price on the same date.
- **MSP centre volume impact:** Change in procurement volume (tonnes/quintals) in regions and periods where MSP centres are active versus inactive.

---

## Checks
Validation rules run via **pandera** / **Great Expectations** before writing to Parquet/DuckDB:
- **Schema & data types:** Required columns present; dates, prices, quantities, and oil percentages match expected numeric/date types.
- **Null & uniqueness checks:** No null values in key fields (`date`, `source`, `quantity`, `price`, `oil_pct`); no duplicate transaction records.
- **Range checks:** `quantity > 0`, `price > 0`, and `oil_pct` within realistic bounds of **38%–46%** (records outside 38%–46% are flagged and routed to `quarantine_procurement` rather than silently dropped).
- **Row accounting (reconciliation):** Full row-count reconciliation logged for every run (`raw_rows = clean_rows + duplicate_rows_removed + quarantined_rows`) so no records are lost silently.
- **Completeness check:** All 12 monthly input files loaded with expected row counts and no missing months; mandi test results matched against mandi purchase records with unmatched counts logged.
- **Referential check:** Procurement dates align with available Bharatpur benchmark price dates.
- **Privacy & PII check:** Automated verification ensuring no farmer names, phone numbers, or other personally identifiable information (PII) are present in any clean, mart, or dashboard output table.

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
main
