# Estonian company accounts in Python: e-Business Register reports by registry code

Key figures from the annual reports (majandusaasta aruanded) filed with the Estonian e-Business Register (e-äriregister, RIK), by registry code. About 330,000 companies, associations and foundations, financial years from 2019.

```bash
pip install pit-fundamentals
```

## Find the company, by registry code or name

The search needs no key.

```python
import pit_fundamentals as pf

for c in pf.search("Telia Eesti", market="EE")[:3]:
    print(c["ticker"], c["name"])
```

```text
10234957.EE Telia Eesti AS
```

## Latest figures

The public key `demo` is built into the client, so this runs without an account.

```python
import pit_fundamentals as pf

snap = pf.latest("10234957.EE", as_of="2026-12-24")   # Telia Eesti AS
for field in ("revenue", "operating_income", "net_income", "assets", "employees"):
    f = snap[field]
    print(f"{field:16} {f['value']:>12,} {f['unit']}  period to {f['end']}, submitted {f['filed']}")
```

```text
revenue           363,164,000 EUR  period to 2025-12-31, submitted 2026-06-30
operating_income   86,806,000 EUR  period to 2025-12-31, submitted 2026-06-30
net_income         69,590,000 EUR  period to 2025-12-31, submitted 2026-06-30
assets            372,013,000 EUR  period to 2025-12-31, submitted 2026-06-30
employees               1,287 FTE  period to 2025-12-31, submitted 2026-06-30
```

## Revenue by year

```python
import pit_fundamentals as pf

rows = pf.fundamentals("10234957.EE", metric="revenue", as_of="2026-12-24")
for r in rows[:5]:
    print(r["fy"], f"{r['v']:>12,}", r["u"], "period to", r["end"], "submitted", r["filed"])
```

```text
2025  363,164,000 EUR period to 2025-12-31 submitted 2026-06-30
2024  379,313,000 EUR period to 2024-12-31 submitted 2025-06-30
2023  384,006,000 EUR period to 2023-12-31 submitted 2024-06-27
2022  364,554,000 EUR period to 2022-12-31 submitted 2023-06-30
2021  354,607,000 EUR period to 2021-12-31 submitted 2022-06-30
```

## With curl

```bash
curl -H "Authorization: Bearer demo" \
  "https://www.tradingagentapp.com/api/v1/fundamentals?ticker=10234957.EE&view=latest&as_of=2026-12-24"
```

## Fields, and the line of the report each one is

| Field | Line in the report | Telia Eesti AS |
|---|---|---:|
| `revenue` | Müügitulu | 363,164,000 EUR |
| `operating_income` | Ärikasum (kahjum) | 86,806,000 EUR |
| `net_income` | Aruandeaasta kasum (kahjum) | 69,590,000 EUR |
| `assets` | Kokku varad | 372,013,000 EUR |
| `equity` | Kokku omakapital | 151,234,000 EUR |
| `current_liabilities` | Kokku lühiajalised kohustised | 162,062,000 EUR |
| `non_current_liabilities` | Kokku pikaajalised kohustised | 58,717,000 EUR |
| `staff_costs` | Tööjõukulud | 77,387,000 EUR |
| `employees` | Töötajate keskmine arv taandatuna täistööajale | 1,287 FTE |

Period to 2025-12-31, dated 2026-06-30, read on 2026-12-24.

## What to know

- `filed` is the day the register records the report as submitted.
- Where a consolidated report gives the group's figures, they are separate rows: `basis` is `consolidated`.
- `employees` is in full-time equivalents.
- An association's or foundation's total income is given as `revenue` and its net assets as `equity`.
- Some reports, among them those of banks and listed groups, are not included. Updated monthly.

## Questions

**Is there an API for the Estonian business register's annual reports?**

Yes. This one takes a registry code (registrikood) and returns the key figures of each report since financial year 2019, with the day it was submitted.

**Under what licence is the Estonian data?**

RIK publishes it under Creative Commons Attribution 4.0, and it stays under that licence here: credit RIK as the notice below does.

More on this market: https://www.tradingagentapp.com/private-companies/estonia. How every market dates a figure: https://www.tradingagentapp.com/fundamentals/methodology. [All 14 markets](../README.md#markets).

## Source notice

It comes with every reply. Keep it with any copy of the figures.

> Source: Estonian e-Business Register, Registrite ja Infosüsteemide Keskus (RIK), open data: annual reports data, basic data and register of shareholders — CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/) — last updated 2026-12-13 / Adapted by WU Capital Limited (Trading Agent Data): figures selected, dated, checked and converted to our schema; values calculated by us as the Source Conditions Schedule describes; natural persons left out. Not endorsed by RIK. Original data: https://avaandmed.ariregister.rik.ee/en/downloading-open-data
