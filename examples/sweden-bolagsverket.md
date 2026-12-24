# Swedish annual reports in Python: Bolagsverket accounts by organisation number

Figures from the annual reports (årsredovisningar) submitted digitally to Bolagsverket, the Swedish Companies Registration Office, by organisation number. About 590,000 limited companies, from 2020.

```bash
pip install pit-fundamentals
```

## Find the company, by organisation number or name

The search needs no key.

```python
import pit_fundamentals as pf

for c in pf.search("Apoteket Gode Herden", market="SE")[:3]:
    print(c["ticker"], c["name"])
```

```text
5568502453.SE Apoteket Gode Herden AB
```

## Latest figures

The public key `demo` is built into the client, so this runs without an account.

```python
import pit_fundamentals as pf

snap = pf.latest("5568502453.SE", as_of="2026-12-24")   # Apoteket Gode Herden AB
for field in ("revenue", "operating_income", "net_income", "assets", "employees"):
    f = snap[field]
    print(f"{field:16} {f['value']:>11,} {f['unit']}  period to {f['end']}, dated {f['filed']}")
```

```text
revenue           36,457,012 SEK  period to 2025-12-31, dated 2026-05-17
operating_income   1,167,672 SEK  period to 2025-12-31, dated 2026-05-17
net_income           871,402 SEK  period to 2025-12-31, dated 2026-05-17
assets             8,952,529 SEK  period to 2025-12-31, dated 2026-05-17
employees                  7 persons  period to 2025-12-31, dated 2026-05-17
```

## Revenue by year

```python
import pit_fundamentals as pf

rows = pf.fundamentals("5568502453.SE", metric="revenue", as_of="2026-12-24")
for r in rows[:5]:
    print(r["fy"], f"{r['v']:>11,}", r["u"], "period to", r["end"], "dated", r["filed"])
```

```text
2025  36,457,012 SEK period to 2025-12-31 dated 2026-05-17
2024  37,004,865 SEK period to 2024-12-31 dated 2025-03-30
2023  32,649,950 SEK period to 2023-12-31 dated 2024-06-16
2022  29,483,547 SEK period to 2022-12-31 dated 2023-06-18
2021  28,494,977 SEK period to 2021-12-31 dated 2022-05-08
```

## With curl

```bash
curl -H "Authorization: Bearer demo" \
  "https://www.tradingagentapp.com/api/v1/fundamentals?ticker=5568502453.SE&view=latest&as_of=2026-12-24"
```

## Fields, and the line of the report each one is

| Field | Line in the report | Apoteket Gode Herden AB |
|---|---|---:|
| `revenue` | Nettoomsättning | 36,457,012 SEK |
| `operating_income` | Rörelseresultat | 1,167,672 SEK |
| `pretax_income` | Resultat före skatt | 1,106,159 SEK |
| `net_income` | Årets resultat | 871,402 SEK |
| `assets` | Summa tillgångar | 8,952,529 SEK |
| `equity` | Summa eget kapital | 3,571,319 SEK |
| `untaxed_reserves` | Summa obeskattade reserver | 965,000 SEK |
| `current_liabilities` | Summa kortfristiga skulder | 3,090,675 SEK |
| `staff_costs` | Personalkostnader | 3,564,309 SEK |
| `employees` | Medelantalet anställda | 7 persons |

Period to 2025-12-31, dated 2026-05-17, read on 2026-12-24.

## What to know

- `filed` is the Sunday that ends the week in which Bolagsverket's file places the report: the registration day or up to six days after it.
- `untaxed_reserves` (obeskattade reserver) is a field of its own, outside both equity and liabilities.
- `employees` is the average number of employees.
- Reports filed on paper or as a PDF are not in Bolagsverket's files, so a company that is not here may still have filed.
- Updated monthly.

## Questions

**Is there an API for Swedish annual reports?**

Yes. This one takes an organisation number and returns the figures of each digital annual report since 2020, under English field names, in Swedish kronor.

**How is the organisation number written?**

Ten digits without the hyphen, and `.SE`: 556850-2453 is `5568502453.SE`.

More on this market: https://www.tradingagentapp.com/private-companies/sweden. How every market dates a figure: https://www.tradingagentapp.com/fundamentals/methodology. [All 14 markets](../README.md#markets).

## Source notice

It comes with every reply. Keep it with any copy of the figures.

> Source: data from Bolagsverket (Swedish Companies Registration Office) and Statistics Sweden (SCB), high-value datasets: digitally submitted annual reports and company data — CC0 1.0 (https://creativecommons.org/publicdomain/zero/1.0/) — last updated 2026-12-15 / Adapted by WU Capital Limited (Trading Agent Data): figures selected, dated, checked and converted to our schema; values calculated by us as the Source Conditions Schedule describes; natural persons left out. This copy is supplied under the Trading Agent Data licence (https://www.tradingagentapp.com/licences), not under CC0. Not endorsed by Bolagsverket or SCB.
