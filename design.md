# Design Document — Mustard Seed Procurement Analytics

**Client Approval Status:** Pending  
**Date Sent to Client:** [25 DEC 20226]  

---

## Data flow
- **Input files:** 12 monthly client procurement files (gate and mandi purchases) plus Bharatpur benchmark price and MSP centre data.
- **Cleaning steps:** Standardise dates, units, and mandi/centre names; handle missing values; remove duplicates; and validate schema using Polars/pandas.
- **Output tables:** Cleaned Parquet files queried through DuckDB and served to the Streamlit dashboard.

---

## Tables

### Raw tables
- `raw_procurement`: Unmodified monthly purchase records from gate and mandi buying (date, source, quantity, price, oil percentage).
- `raw_market_prices`: Daily Bharatpur benchmark prices.
- `raw_msp_centres`: MSP procurement centre locations, active dates, and volumes.

### Clean tables
- `clean_procurement`: Deduplicated, type-cast procurement records with standardised dates, locations, and validated oil-percentage values.
- `clean_market_prices`: Cleaned daily Bharatpur benchmark price series aligned to procurement dates.
- `mart_procurement_comparison`: Joined analytical table comparing gate and mandi buying prices against the Bharatpur benchmark on a 42% oil basis, alongside MSP centre volume impact.

---

## Measures
- **42% oil-basis adjusted price:** Adjusts purchase price by **2% of the price for each full 1% of oil above or below 42%**, allowing fair comparison across lots.
- **Gate vs. Mandi vs. Bharatpur spread:** Difference between the 42% oil-basis gate price, mandi price, and the Bharatpur benchmark price on the same date.
- **MSP centre volume impact:** Change in procurement volume (tonnes/quintals) in regions and periods where MSP centres are active versus inactive.

---

## Checks
Validation rules run via **pandera** / **Great Expectations** before writing to Parquet/DuckDB:
- **Schema & data types:** Required columns present; dates, prices, quantities, and oil percentages match expected numeric/date types.
- **Null & uniqueness checks:** No null values in key fields (`date`, `source`, `quantity`, `price`, `oil_pct`); no duplicate transaction records.
- **Range checks:** `quantity > 0`, `price > 0`, and `oil_pct` within realistic bounds (e.g., 30%–50%).
- **Completeness check:** All 12 monthly input files loaded with expected row counts and no missing months.
- **Referential check:** Procurement dates align with available Bharatpur benchmark price dates.
