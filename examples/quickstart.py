"""Find a company, read its latest figures, then its history.

    pip install pit-fundamentals
    python examples/quickstart.py
"""

import pit_fundamentals as pf

# 1. A name, a securities code or a registration number gives the ticker.
for company in pf.search("Samsung Electronics", market="KR"):
    print(company["ticker"], company["name"])

# 2. The latest value of each metric, with the date it was on file.
snapshot = pf.latest("005930.KS")
for field in ("revenue", "operating_income", "net_income", "assets"):
    f = snapshot[field]
    print(f"{field:17} {f['value']:>22,} {f['unit']}  year to {f['end']}, filed {f['filed']}")

# 3. The history of one metric, newest first.
rows = pf.fundamentals("005930.KS", metric="revenue")
for r in rows:
    print(r["fy"], f"{r['v']:>22,}", r["u"], "filed", r["filed"])

# 4. The source notice that goes with the figures.
print(rows.attribution["KR"])
