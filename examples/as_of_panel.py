"""What was on file at each month end: the table a backtest needs.

For every company and month end, the latest annual revenue dated on or before
that day. Joining on the period end instead would use figures nobody could
read yet.

    pip install pit-fundamentals pandas
    python examples/as_of_panel.py
"""

import pandas as pd

import pit_fundamentals as pf

TICKERS = ["AAPL", "005930.KS", "2330.TW", "E00414.JP"]

rows = pd.concat([pf.to_df(pf.fundamentals(t, metric="revenue")) for t in TICKERS])
annual = rows[(rows["fp"] == "FY") & (rows["basis"] == "consolidated")].copy()
annual["filed"] = pd.to_datetime(annual["filed"])

days = pd.DataFrame({"day": pd.date_range("2025-01-31", "2025-12-31", freq=pd.offsets.MonthEnd())})
grid = days.merge(pd.DataFrame({"t": TICKERS}), how="cross")

panel = pd.merge_asof(
    grid.sort_values("day"),
    annual[["t", "filed", "fy", "end", "v", "u"]].sort_values("filed"),
    left_on="day",
    right_on="filed",
    by="t",
)

print("Fiscal year of the annual report on file at each month end")
print(panel.pivot(index="day", columns="t", values="fy").to_string())
