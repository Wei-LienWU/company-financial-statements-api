# Slovak financial statements in Python: RÚZ register filings by IČO

Figures from the financial statements (účtovné závierky) in the Register of Financial Statements (Register účtovných závierok, RÚZ), by IČO. About 372,000 companies and other legal persons, financial years from 2019.

```bash
pip install pit-fundamentals
```

## Find the company, by IČO or name

The search needs no key.

```python
import pit_fundamentals as pf

for c in pf.search("Kia Sales Slovakia", market="SK")[:3]:
    print(c["ticker"], c["name"])
```

```text
35942894.SK Kia Sales Slovakia s. r. o.
```

## Latest figures

The public key `demo` is built into the client, so this runs without an account.

```python
import pit_fundamentals as pf

snap = pf.latest("35942894.SK", as_of="2026-12-24")   # Kia Sales Slovakia
for field in ("revenue", "operating_income", "net_income", "assets", "equity"):
    f = snap[field]
    print(f"{field:16} {f['value']:>12,} {f['unit']}  period to {f['end']}, dated {f['filed']}")
```

```text
revenue           198,175,633 EUR  period to 2025-12-31, dated 2026-06-18
operating_income    4,107,079 EUR  period to 2025-12-31, dated 2026-06-18
net_income          3,181,157 EUR  period to 2025-12-31, dated 2026-06-18
assets             57,464,050 EUR  period to 2025-12-31, dated 2026-06-18
equity             29,775,250 EUR  period to 2025-12-31, dated 2026-06-18
```

## Revenue by year, with the register's statement ID

```python
import pit_fundamentals as pf

rows = pf.fundamentals("35942894.SK", metric="revenue", as_of="2026-12-24")
for r in rows[:5]:
    print(r["fy"], f"{r['v']:>12,}", r["u"], "dated", r["filed"], "statement", r["src"])
```

```text
2025  198,175,633 EUR dated 2026-06-18 statement 6940076
2024  206,774,151 EUR dated 2025-07-09 statement 6538509
2023  224,556,851 EUR dated 2024-07-05 statement 6087945
2022  178,451,599 EUR dated 2023-07-02 statement 5689645
2021  135,998,029 EUR dated 2022-06-29 statement 5227650
```

## With curl

```bash
curl -H "Authorization: Bearer demo" \
  "https://www.tradingagentapp.com/api/v1/fundamentals?ticker=35942894.SK&view=latest&as_of=2026-12-24"
```

## Fields, and the line of the report each one is

| Field | Line in the report | Kia Sales Slovakia |
|---|---|---:|
| `revenue` | Čistý obrat | 198,175,633 EUR |
| `operating_income` | Výsledok hospodárenia z hospodárskej činnosti | 4,107,079 EUR |
| `pretax_income` | Výsledok hospodárenia pred zdanením | 4,333,548 EUR |
| `net_income` | Výsledok hospodárenia po zdanení | 3,181,157 EUR |
| `assets` | Spolu majetok | 57,464,050 EUR |
| `equity` | Vlastné imanie | 29,775,250 EUR |
| `liabilities` | Total liabilities, accruals included | 27,688,800 EUR |
| `current_assets` | Obežný majetok | 55,830,513 EUR |
| `inventories` | Zásoby | 29,433,403 EUR |
| `staff_costs` | Osobné náklady | 3,184,763 EUR |

Period to 2025-12-31, dated 2026-06-18, read on 2026-12-24.

## What to know

- `filed` is never before the day the statement was filed, and usually a day or so after it.
- Where a company files a consolidated statement in structured form, the group's figures are separate rows.
- Micro entities (`annual/micro`) have no net-turnover line; their revenue is sales of goods plus sales of own products and services.
- Companies that report under IFRS file their statements as a PDF, which carries no structured figures, so they are not included.
- The ticker is the eight-digit IČO, leading zeros kept, and `.SK`. Updated monthly.

## Questions

**Is there an API for Slovak financial statements?**

Yes. This one takes an IČO and returns the figures of each statement since financial year 2019 under named fields, so there are no table positions to map.

**Which accounting rules apply?**

Slovak accounting rules, on the register's standard forms for entrepreneurs and for non-profit organisations. Amounts are in euros.

More on this market: https://www.tradingagentapp.com/private-companies/slovakia. How every market dates a figure: https://www.tradingagentapp.com/fundamentals/methodology. [All 14 markets](../README.md#markets).

## Source notice

It comes with every reply. Keep it with any copy of the figures.

> Source: Ministry of Finance of the Slovak Republic, Register účtovných závierok (RÚZ), RÚZ Open API — CC0 1.0 (https://creativecommons.org/publicdomain/zero/1.0/) — last updated 2026-12-02 / Adapted by WU Capital Limited (Trading Agent Data): figures selected, dated, checked and converted to our schema; values calculated by us as the Source Conditions Schedule describes; natural persons left out. This copy is supplied under the Trading Agent Data licence (https://www.tradingagentapp.com/licences), not under CC0. Not endorsed by the Ministry of Finance of the Slovak Republic.
