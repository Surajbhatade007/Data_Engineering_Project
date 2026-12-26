# HarvestIQ Phase 1: Work Division

**Client:** Braj Oil and General Mills Pvt. Ltd.
**Prepared by:** Prabhavani
**Status:** PROPOSED. Change to AGREED once all four members have confirmed.

## Area owners

| Area | Owner | Backup | What the owner delivers | Due |
|---|---|---|---|---|
| Loading | Suraj | Yogasree | All 12 monthly files loaded unchanged into raw Parquet and DuckDB tables, with a row count for each file | 3 Jan |
| Validation | Yogasree | Suraj | pandera checks including the 38.0% to 46.0% oil bounds (D29), flagged and set-aside rows with reasons (D18 to D21, D30), and raw rows reconciled to loaded plus set-aside rows | 3 Jan |
| Market data | Kartik | Prabhavani | Bharatpur daily prices, official MSP centre dates, and the previous-trading-day rule (D06), with the modal price treated as already on the 42% basis (D27) | 10 Jan |
| Dashboard | Prabhavani | Kartik | Streamlit dashboard comparing gate, mandi and Bharatpur prices on the 42% oil basis, plus the effect of MSP centres on volume | 21 Jan |

## Support roles

| Role | Member |
|---|---|
| Client contact and decision log | Kartik |
| Repository and environment | Suraj |
| Design document | Yogasree |
| Work division and task tracking | Prabhavani |

## Handovers

1. Loading gives raw tables to Validation.
2. Validation gives clean tables to Dashboard.
3. Market data gives clean price and MSP tables to Dashboard.
4. The 42% oil-basis price is calculated once, in the clean tables (D02, D28). The dashboard reads it and does not recalculate it.

## Working rules

- The first data slice may start (D25). Nobody builds past it until the client approves the next step (D26), so the due dates after it depend on that approval.
- Replies to the client go through Kartik only.
- No farmer names, phone numbers or client data files go into the repository.
- Each owner works on a branch and opens a pull request. The backup reviews it before merge.
- Any new assumption goes into `docs/decision_log.md` before it is used in code.
- An owner who is blocked for more than one day tells the team chat.

## Confirmation

| Member | Confirmed (date) |
|---|---|
| Kartik | |
| Suraj | |
| Yogasree | |
| Prabhavani | |
