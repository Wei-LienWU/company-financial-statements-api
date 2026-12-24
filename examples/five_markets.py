"""One request, five filing systems: the same fields for each.

    python examples/five_markets.py
"""

import pit_fundamentals as pf

COMPANIES = {
    "AAPL": "Apple, SEC 10-K",
    "E00414.JP": "ITO EN, EDINET",
    "005930.KS": "Samsung Electronics, DART",
    "0403091220.BE": "Solvay SA, National Bank of Belgium",
    "10234957.EE": "Telia Eesti, Estonian e-Business Register",
}

for ticker, label in COMPANIES.items():
    revenue = pf.latest(ticker)["revenue"]
    print(
        f"{ticker:14} {revenue['value']:>25,.0f} {revenue['unit']}"
        f"  {revenue['basis']:12} period to {revenue['end']}, filed {revenue['filed']}  {label}"
    )
