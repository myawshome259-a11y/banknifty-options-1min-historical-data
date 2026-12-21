# BANKNIFTY Options 1-Minute Historical Data Sample (Parquet and CSV)

Real historical **BANKNIFTY options 1-minute data** from [Options Data](https://optionsdata.shop): one trading day (8 Sep 2026), three monthly option expiries, three BANKNIFTY futures months and the BANKNIFTY index, as **Apache Parquet** and **CSV**.

- Full packs and prices: [optionsdata.shop/packs](https://optionsdata.shop/packs)
- Free samples by email: [optionsdata.shop/sample](https://optionsdata.shop/sample)
- Column layouts explained: [optionsdata.shop/free/schema](https://optionsdata.shop/free/schema)
- Coverage by instrument and date: [optionsdata.shop/coverage](https://optionsdata.shop/coverage)
- BANKNIFTY options historical data: [optionsdata.shop/data/banknifty-options-historical-data](https://optionsdata.shop/data/banknifty-options-historical-data)

## Summary

| Item | Value |
|---|---|
| Instrument | BANKNIFTY |
| Contents | BANKNIFTY options, futures and spot |
| Bar size | 1-minute |
| Trading day(s) | 2026-09-08 |
| Option expiries | 23-NOV-2026, 27-OCT-2026, 29-SEP-2026 |
| Options strike range | 43,500 to 69,000 |
| Parquet files | 7 |
| CSV files | 7 |
| Total rows | 96,737 |
| Schema | Layout A |

Row counts, expiries, strike ranges and timestamps below were computed directly from the Parquet files in this repository.

## Files

| File | Type | Expiry | Rows | Strikes | Contracts | Strike range | First bar | Last bar |
|---|---|---|---|---|---|---|---|---|
| `BANKNIFTY_FUT_1min_2026-09-08_exp2026-09-29.parquet` | FUT | 29-SEP-2026 | 376 |  |  |  | 2026-09-08 09:15:00 | 2026-09-08 15:30:00 |
| `BANKNIFTY_FUT_1min_2026-09-08_exp2026-10-27.parquet` | FUT | 27-OCT-2026 | 385 |  |  |  | 2026-09-08 09:15:00 | 2026-09-08 15:39:00 |
| `BANKNIFTY_FUT_1min_2026-09-08_exp2026-11-23.parquet` | FUT | 23-NOV-2026 | 385 |  |  |  | 2026-09-08 09:15:00 | 2026-09-08 15:39:00 |
| `BANKNIFTY_OPT_1min_2026-09-08_exp2026-09-29.parquet` | OPT | 29-SEP-2026 | 59,597 | 110 | 170 | 43,500 to 69,000 | 2026-09-08 09:15:00 | 2026-09-08 15:39:00 |
| `BANKNIFTY_OPT_1min_2026-09-08_exp2026-10-27.parquet` | OPT | 27-OCT-2026 | 28,659 | 52 | 79 | 49,500 to 65,000 | 2026-09-08 09:15:00 | 2026-09-08 15:39:00 |
| `BANKNIFTY_OPT_1min_2026-09-08_exp2026-11-23.parquet` | OPT | 23-NOV-2026 | 6,960 | 15 | 20 | 50,000 to 60,000 | 2026-09-08 09:15:00 | 2026-09-08 15:39:00 |
| `BANKNIFTY_SPOT_1min_2026-09-08.parquet` | SPOT |  | 375 |  |  |  | 2026-09-08 09:15:00 | 2026-09-08 15:29:00 |

Total: 96,737 rows.

Every Parquet file has a CSV copy with the same rows and columns in `csv/` (same file name, `.csv` extension).

## Schema

Timestamps are Indian Standard Time (IST), stored without a time zone, and mark the **start** of the bar: the `09:15:00` row of a 1-minute file covers 09:15:00 to 09:15:59 IST. One file holds one trading day and, for options and futures, one expiry. File names follow `<UNDERLYING>_<OPT|FUT|SPOT>_<1min|1sec>_<YYYY-MM-DD>[_exp<EXPIRY>].parquet`.

### Options files (13 columns)

| Column | Type | Description |
|---|---|---|
| `close` | double | Last traded price in the bar |
| `datetime` | timestamp[us] | Bar start, IST |
| `exchange_code` | string | `NFO` (NSE F&O) or `BFO` (BSE F&O) |
| `expiry_date` | string | Contract expiry, `DD-MON-YYYY` |
| `high` | double | Highest traded price in the bar |
| `low` | double | Lowest traded price in the bar |
| `open` | double | First traded price in the bar |
| `open_interest` | int64 | Open interest at the bar |
| `product_type` | string | `Options` |
| `right` | string | `Call` or `Put` |
| `stock_code` | string | Underlying |
| `strike_price` | double | Strike price |
| `volume` | int64 | Volume traded in the bar |

### Futures files (11 columns)

| Column | Type | Description |
|---|---|---|
| `close` | double | Last traded price in the bar |
| `datetime` | timestamp[us] | Bar start, IST |
| `exchange_code` | string | `NFO` (NSE F&O) or `BFO` (BSE F&O) |
| `expiry_date` | string | Contract expiry, `DD-MON-YYYY` |
| `high` | double | Highest traded price in the bar |
| `low` | double | Lowest traded price in the bar |
| `open` | double | First traded price in the bar |
| `open_interest` | int64 | Open interest at the bar |
| `product_type` | string | `Futures` |
| `stock_code` | string | Underlying |
| `volume` | int64 | Volume traded in the bar |

### Spot / index files (8 columns)

| Column | Type | Description |
|---|---|---|
| `timestamp` | timestamp[us] | Bar start, IST |
| `open` | double | Index open of the bar |
| `high` | double | Index high |
| `low` | double | Index low |
| `close` | double | Index close |
| `volume` | int64 | Always 0 (an index does not trade) |
| `atm_strike` | double | At-the-money strike for the bar |
| `straddle` | double | ATM call close + ATM put close |

## Quickstart

```bash
pip install pandas pyarrow duckdb
git clone https://github.com/myawshome259-a11y/banknifty-options-1min-historical-data.git
cd banknifty-options-1min-historical-data
```

**pandas**

```python
import pandas as pd

df = pd.read_parquet("parquet/BANKNIFTY_OPT_1min_2026-09-08_exp2026-09-29.parquet")
print(df.shape)
print(df.head())

# One contract through the day
call = df[(df.strike_price == 55000) & (df.right == "Call")].sort_values("datetime")

# Same data from CSV
csv = pd.read_csv("csv/BANKNIFTY_OPT_1min_2026-09-08_exp2026-09-29.csv", parse_dates=["datetime"])
```

**DuckDB (query every options file at once)**

```python
import duckdb

duckdb.sql("""
    SELECT strike_price, "right", count(*) AS bars, sum(volume) AS volume
    FROM 'parquet/BANKNIFTY_OPT_*.parquet'
    GROUP BY strike_price, "right"
    ORDER BY volume DESC
    LIMIT 10
""").show()
```

**PyArrow**

```python
import pyarrow.parquet as pq

t = pq.read_table("parquet/BANKNIFTY_OPT_1min_2026-09-08_exp2026-09-29.parquet")
print(t.schema)
print(t.num_rows)
```

The script [`examples/quickstart.py`](examples/quickstart.py) loads every file with pandas and DuckDB and prints row counts.

## FAQ

**What is in this BANKNIFTY 1-minute data sample?**  
96,737 rows of BANKNIFTY options, futures and spot: 7 Parquet files and 7 CSV files, trading day(s) 2026-09-08, options strikes 43,500 to 69,000.

**What file format is used?**  
Apache Parquet, with CSV copies. Paid packs ship as Parquet, one file per trading day and expiry; CSV is available on request.

**Does the data include expired contracts?**  
Yes. Files are split by expiry, including expiries that have since expired, which is what options backtests need.

**Where does the data come from?**  
Sourced from the exchanges; we don't disclose the feed.

**What time zone are the timestamps in?**  
Indian Standard Time (IST, UTC+05:30), stored without a time zone. Each timestamp is the start of the bar.

**How do I open the files?**  
With pandas (`pd.read_parquet`), Polars, DuckDB, PyArrow, or any Parquet reader. CSV copies open in Excel or any text tool.

**Can I get a free sample by email?**  
Yes, at [optionsdata.shop/sample](https://optionsdata.shop/sample).

**Where can I buy full historical packs?**  
At [optionsdata.shop/packs](https://optionsdata.shop/packs). Coverage by instrument is at [optionsdata.shop/coverage](https://optionsdata.shop/coverage).

## Links

- Options Data: [https://optionsdata.shop](https://optionsdata.shop)
- Packs: [https://optionsdata.shop/packs](https://optionsdata.shop/packs)
- Samples: [https://optionsdata.shop/sample](https://optionsdata.shop/sample)
- Schema: [https://optionsdata.shop/free/schema](https://optionsdata.shop/free/schema)
- Coverage: [https://optionsdata.shop/coverage](https://optionsdata.shop/coverage)
- All index options samples (NIFTY, BANKNIFTY, SENSEX, FINNIFTY): [combined samples repository](https://github.com/myawshome259-a11y/nse-options-historical-data-samples)

---
Evaluation samples from Options Data. Not affiliated with NSE or BSE.
