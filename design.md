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

---

**Mandi test results:** each mandi lot's test result is read from its own row. A lot with no test result is not compared on the oil basis. It still counts in volume and is listed separately with the reason "not tested".

**Bharatpur benchmark (unconfirmed assumption):** we treat the modal price as already on a 42% oil basis. The client has not confirmed this.

**Row accounting:** the current data has 4,468 rows. Every row ends as loaded, corrected, or set aside with a reason. raw_rows = clean_rows + duplicate_rows_removed + quarantined_rows, where clean_rows covers loaded and corrected rows, and the other two are set aside.
