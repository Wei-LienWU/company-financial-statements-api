# Latvian company annual reports in Python: Register of Enterprises by registration number

Balance sheet and income statement totals from the annual reports (gada pārskati) held by the Register of Enterprises of the Republic of Latvia, by registration number. About 148,000 companies, periods ending in 2020 or later.

```bash
pip install pit-fundamentals
```

## Find the company, by registration number or name

The search needs no key.

```python
import pit_fundamentals as pf

for c in pf.search("Latvijas Mobilais Telefons", market="LV")[:3]:
    print(c["ticker"], c["name"])
```

```text
50003050931.LV "Latvijas Mobilais Telefons" SIA
```

## Latest figures

The public key `demo` is built into the client, so this runs without an account.

```python
import pit_fundamentals as pf

snap = pf.latest("50003050931.LV", as_of="2026-12-24")   # Latvijas Mobilais Telefons
for field in ("revenue", "pretax_income", "net_income", "assets", "employees"):
    f = snap[field]
    print(f"{field:13} {f['value']:>12,} {f['unit']}  period to {f['end']}, recorded {f['filed']}")
```

```text
revenue        333,777,108 EUR  period to 2025-12-31, recorded 2026-05-08
pretax_income   37,990,955 EUR  period to 2025-12-31, recorded 2026-05-08
net_income      33,408,731 EUR  period to 2025-12-31, recorded 2026-05-08
assets         413,571,314 EUR  period to 2025-12-31, recorded 2026-05-08
employees            1,354 persons  period to 2025-12-31, recorded 2026-05-08
```

## The company and its group, side by side

```python
import pit_fundamentals as pf

rows = pf.fundamentals("50003050931.LV", metric="revenue", as_of="2026-12-24")
for r in rows[:6]:
    print(r["fy"], f"{r['basis']:12}", f"{r['v']:>12,}", r["u"], "recorded", r["filed"])
```

```text
2025 solo          196,917,697 EUR recorded 2026-05-08
2025 consolidated  333,777,108 EUR recorded 2026-05-08
2024 solo          183,778,011 EUR recorded 2025-05-16
2024 consolidated  308,608,021 EUR recorded 2025-05-16
2023 solo          175,061,607 EUR recorded 2024-05-10
2023 consolidated  310,269,201 EUR recorded 2024-05-10
```

## With curl

```bash
curl -H "Authorization: Bearer demo" \
  "https://www.tradingagentapp.com/api/v1/fundamentals?ticker=50003050931.LV&view=latest&as_of=2026-12-24"
```

## Fields, and the line of the report each one is

| Field | Line in the report | Latvijas Mobilais Telefons (group) |
|---|---|---:|
| `revenue` | Neto apgrozījums | 333,777,108 EUR |
| `pretax_income` | Peļņa vai zaudējumi pirms uzņēmumu ienākuma nodokļa | 37,990,955 EUR |
| `net_income` | Pārskata gada peļņa vai zaudējumi | 33,408,731 EUR |
| `assets` | Aktīvu kopsumma | 413,571,314 EUR |
| `equity` | Pašu kapitāls | 200,374,273 EUR |
| `current_assets` | Apgrozāmie līdzekļi | 131,102,673 EUR |
| `current_liabilities` | Īstermiņa kreditori | 98,982,546 EUR |
| `non_current_liabilities` | Ilgtermiņa kreditori | 114,214,495 EUR |
| `inventories` | Krājumi | 18,331,070 EUR |
| `employees` | Vidējais darbinieku skaits | 1,354 persons |

Period to 2025-12-31, dated 2026-05-08, read on 2026-12-24.

## What to know

- `filed` is the day the register recorded the report. It is never before the filing; the register does not state how long after.
- Where a consolidated report exists, the group's figures are separate rows, and `latest()` returns the group's.
- Amounts are in euros.
- Individual merchants, farms, associations and foundations are not included.
- Updated monthly.

## Questions

**Is there an API for Latvian annual reports?**

Yes. This one takes an eleven-digit registration number and returns the figures of each annual report for periods ending in 2020 or later.

**Does it have quarterly figures?**

No. Latvian companies file once a year, and the data follows the filings.

More on this market: https://www.tradingagentapp.com/private-companies/latvia. How every market dates a figure: https://www.tradingagentapp.com/fundamentals/methodology. [All 14 markets](../README.md#markets).

## Source notice

It comes with every reply. Keep it with any copy of the figures.

> Source: Uzņēmumu reģistrs (Register of Enterprises of the Republic of Latvia), datasets "Gada pārskatu finanšu dati", "Uzņēmumu reģistrs" and "Maksātnespējas procesi", open data on data.gov.lv — CC0 1.0 (https://creativecommons.org/publicdomain/zero/1.0/) — last updated 2026-12-08 / Adapted by WU Capital Limited (Trading Agent Data): figures selected, dated, checked and converted to our schema; values calculated by us as the Source Conditions Schedule describes; natural persons left out. This copy is supplied under the Trading Agent Data licence (https://www.tradingagentapp.com/licences), not under CC0. Not endorsed by the Register of Enterprises.
