"""Load the twelve monthly files into DuckDB and reconcile row counts.
Usage: python src/load_raw.py <folder with the files as received>"""
import csv, hashlib, re, shutil, sys
from pathlib import Path
import duckdb
import pandas as pd

RAW = Path("data/raw")              # untouched copies (git-ignored)
DB = Path("data/harvestiq.duckdb")  # holds personal data (git-ignored)
LOG = Path("logs/load_log.csv")     # counts and checksums only
PURCHASE_TYPES = {"Kharid", "PUR", "Purchase"}


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_rows(path):
    with path.open(newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        return reader.fieldnames, list(reader)


def reason_to_set_aside(row, seen):
    key = tuple(row.values())
    if key in seen:
        return "exact duplicate"
    seen.add(key)
    if (re.search(r"\b(test|dummy|trial)\b", row["PARTY_NAME"], re.I)
            or "test" in row["TXN_NO"].lower()):
        return "test row"
    if row["TYPE"] in PURCHASE_TYPES:
        return ""
    if row["TYPE"] in {"Tel bikri", "Khal bikri", "Sale"}:
        return "sale, out of scope"
    raise SystemExit(f"Unknown TYPE: {row['TYPE']!r}")


def main(source):
    files = sorted(Path(source).glob("BOGM_sarson_20*.csv"))
    if len(files) != 12:
        raise SystemExit(f"Expected 12 files, found {len(files)}")
    for folder in (RAW, DB.parent, LOG.parent):
        folder.mkdir(parents=True, exist_ok=True)

    seen, columns, records, log = set(), None, [], []
    for src in files:
        raw = RAW / src.name
        if not raw.exists():
            shutil.copy2(src, raw)
        if sha256(src) != sha256(raw):
            raise SystemExit(f"{src.name}: raw copy differs from the received file")
        before = sha256(raw)

        names, rows = read_rows(raw)
        columns = columns or names
        if names != columns:
            raise SystemExit(f"{src.name}: columns differ")
        for number, row in enumerate(rows, start=1):
            if None in row or None in row.values():
                raise SystemExit(f"{src.name} row {number}: wrong field count")
            records.append({**row, "source_file": src.name, "source_row": number,
                            "set_aside_reason": reason_to_set_aside(row, seen)})
        log.append({"file": src.name, "file_rows": len(rows),
                    "sha256_before": before})

    frame = pd.DataFrame(records)
    con = duckdb.connect(str(DB))
    con.execute("CREATE OR REPLACE TABLE raw_transactions AS SELECT * FROM frame")

    for entry in log:
        raw_count, loaded, aside = con.execute(
            """SELECT count(*),
                      count(*) FILTER (WHERE set_aside_reason = ''),
                      count(*) FILTER (WHERE set_aside_reason <> '')
               FROM raw_transactions WHERE source_file = ?""",
            [entry["file"]]).fetchone()
        entry.update(raw_table_rows=raw_count, loaded=loaded, set_aside=aside,
                     difference=entry["file_rows"] - loaded - aside,
                     sha256_after=sha256(RAW / entry["file"]))
    con.close()

    pd.DataFrame(log).to_csv(LOG, index=False)
    for e in log:
        print(e["file"], e["file_rows"], e["raw_table_rows"], e["loaded"],
              e["set_aside"], e["difference"])
    bad = [e["file"] for e in log
           if e["difference"] or e["raw_table_rows"] != e["file_rows"]
           or e["sha256_before"] != e["sha256_after"]]
    if bad:
        raise SystemExit(f"Reconciliation failed: {bad}")
    print("OK:", sum(e["file_rows"] for e in log), "rows reconciled")


if __name__ == "__main__":
    main(sys.argv[1])
