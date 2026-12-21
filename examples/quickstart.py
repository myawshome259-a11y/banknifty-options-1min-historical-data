"""BANKNIFTY 1-minute options sample: load every file and print rows. Run from the repository root:

    pip install pandas pyarrow duckdb
    python examples/quickstart.py
"""
import glob

import duckdb
import pandas as pd

total = 0
for path in sorted(glob.glob("parquet/*.parquet")) + sorted(glob.glob("csv/*.csv")):
    df = pd.read_parquet(path) if path.endswith(".parquet") else pd.read_csv(path)
    total += len(df)
    print(f"{path}: {len(df):,} rows, {len(df.columns)} columns")
print(f"Total: {total:,} rows across Parquet + CSV")

duckdb.sql("""
    SELECT strike_price, "right", count(*) AS bars, sum(volume) AS volume
    FROM 'parquet/BANKNIFTY_OPT_*.parquet'
    GROUP BY strike_price, "right"
    ORDER BY volume DESC
    LIMIT 10
""").show()
