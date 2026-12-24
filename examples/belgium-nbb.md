# Belgian annual accounts in Python: National Bank of Belgium filings by enterprise number

The annual accounts (jaarrekeningen, comptes annuels) that Belgian companies deposit with the Central Balance Sheet Office of the National Bank of Belgium, by KBO/BCE enterprise number. About 724,000 companies, most of them private, from April 2019.

```bash
pip install pit-fundamentals
```

## Find the company, by enterprise number or name

The search needs no key.

```python
import pit_fundamentals as pf

for c in pf.search("Umicore", market="BE")[:3]:
    print(c["ticker"], c["name"])
```

```text
0401574852.BE UMICORE
0731571921.BE UMICORE HOLDING BELGIUM
0801174864.BE Umicore Battery Materials
```

## Latest figures

The public key `demo` is built into the client, so this runs without an account.

```python
import pit_fundamentals as pf

snap = pf.latest("0403091220.BE", as_of="2026-12-24")   # Solvay
for field in ("assets", "equity", "current_assets", "operating_income", "net_income"):
    f = snap[field]
    print(f"{field:16} {f['value']:>20,} {f['unit']}  period to {f['end']}, filed {f['filed']}")
```

```text
assets               4,879,966,599.32 EUR  period to 2025-12-31, filed 2026-05-26
equity               1,628,871,282.96 EUR  period to 2025-12-31, filed 2026-05-26
current_assets         822,972,807.48 EUR  period to 2025-12-31, filed 2026-05-26
operating_income       -24,562,073.02 EUR  period to 2025-12-31, filed 2026-05-26
net_income              59,125,942.21 EUR  period to 2025-12-31, filed 2026-05-26
```

## Total assets by year, with the deposit date

```python
import pit_fundamentals as pf

rows = pf.fundamentals("0403091220.BE", metric="assets", as_of="2026-12-24")
for r in rows[:5]:
    print(r["fy"], f"{r['v']:>18,.0f}", r["u"], "deposited", r["filed"])
```

```text
2025      4,879,966,599 EUR deposited 2026-05-26
2024      5,575,920,247 EUR deposited 2025-05-16
2023      5,579,233,996 EUR deposited 2024-05-31
2022     15,945,581,825 EUR deposited 2023-05-11
2021     15,382,576,445 EUR deposited 2022-05-12
```

## With curl

```bash
curl -H "Authorization: Bearer demo" \
  "https://www.tradingagentapp.com/api/v1/fundamentals?ticker=0403091220.BE&view=latest&as_of=2026-12-24"
```

## Fields, and the line of the report each one is

| Field | Line in the report | Solvay |
|---|---|---:|
| `assets` | Totaal van de activa / Total de l’actif | 4,879,966,599.32 EUR |
| `equity` | Eigen vermogen / Capitaux propres | 1,628,871,282.96 EUR |
| `liabilities` | Total liabilities, provisions included | 3,251,095,316.36 EUR |
| `current_assets` | Vlottende activa / Actifs circulants | 822,972,807.48 EUR |
| `cash` | Liquide middelen / Valeurs disponibles | 59,873,293.47 EUR |
| `revenue` | Omzet / Chiffre d’affaires | 72,242,404.23 EUR |
| `staff_costs` | Bezoldigingen, sociale lasten en pensioenen / Rémunérations, charges sociales et pensions | 112,097,487.72 EUR |
| `operating_income` | Bedrijfswinst (Bedrijfsverlies) / Bénéfice (Perte) d’exploitation | -24,562,073.02 EUR |
| `pretax_income` | Winst (Verlies) van het boekjaar vóór belasting / Bénéfice (Perte) de l’exercice avant impôts | 63,080,131.52 EUR |
| `net_income` | Winst (Verlies) van het boekjaar / Bénéfice (Perte) de l’exercice | 59,125,942.21 EUR |

Period to 2025-12-31, dated 2026-05-26, read on 2026-12-24.

## What to know

- The accounts are the legal entity's own, never a group's. A holding company shows its own assets and revenue.
- Abbreviated and micro accounts may state gross profit in place of turnover. Then `gross_profit` is there and `revenue` is not.
- `filed` is the day the accounts were deposited with the National Bank.
- The ticker is the ten-digit enterprise number without dots, and `.BE`.
- Detailed lines (staff costs, inventories, trade receivables) start in April 2022. Updated weekly.

## Questions

**Is there an API for Belgian annual accounts?**

Yes. This one takes an enterprise number and returns the figures of every deposit since April 2019 in one reply, under the field names used for thirteen other markets, each with its deposit date.

**When are Belgian accounts filed?**

Within 30 days of approval, and seven months after the year end at the latest. In accounts for 2024 the median deposit came 209 days after the year end ([filing times](https://www.tradingagentapp.com/research/annual-accounts-filing-times)).

More on this market: https://www.tradingagentapp.com/private-companies/belgium. How every market dates a figure: https://www.tradingagentapp.com/fundamentals/methodology. [All 14 markets](../README.md#markets).

## Source notice

It comes with every reply. Keep it with any copy of the figures.

> Source: National Bank of Belgium, Central Balance Sheet Office (Balanscentrale) — last updated 2026-12-22 / Processed by WU Capital Limited (Trading Agent Data); not endorsed by the National Bank of Belgium.
