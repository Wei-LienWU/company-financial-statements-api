# Danish company accounts in Python: annual reports by CVR number

Figures from the annual reports (årsrapporter) that the Danish Business Authority (Erhvervsstyrelsen) publishes, by CVR number. About 553,000 companies, most of them private, from June 2012.

```bash
pip install pit-fundamentals
```

## Find the company, by CVR number or name

The search needs no key.

```python
import pit_fundamentals as pf

for c in pf.search("LEGO", market="DK")[:3]:
    print(c["ticker"], c["name"])
```

```text
54562519.DK LEGO A/S
12458339.DK LEGO Fonden
44478145.DK LEGO House A/S
```

## Latest figures

The public key `demo` is built into the client, so this runs without an account.

```python
import pit_fundamentals as pf

snap = pf.latest("29800758.DK", as_of="2026-12-24")   # NRE Group A/S
for field in ("revenue", "gross_profit", "net_income", "assets", "equity"):
    f = snap[field]
    print(f"{field:12} {f['value']:>13,} {f['unit']}  period to {f['end']}, published {f['filed']}")
```

```text
revenue         11,001,000 DKK  period to 2026-04-30, published 2026-07-09
gross_profit     4,941,000 DKK  period to 2026-04-30, published 2026-07-09
net_income       2,424,000 DKK  period to 2026-04-30, published 2026-07-09
assets         416,032,000 DKK  period to 2026-04-30, published 2026-07-09
equity          95,779,000 DKK  period to 2026-04-30, published 2026-07-09
```

## Revenue by year, and an irregular year

```python
import pit_fundamentals as pf

rows = pf.fundamentals("29800758.DK", metric="revenue", as_of="2026-12-24")
for r in rows[-6:]:
    print(r["fy"], f"{r['form']:9}", f"{r['v']:>12,}", r["u"], "period to", r["end"], "published", r["filed"])
```

```text
2021 annual      12,436,000 DKK period to 2021-04-30 published 2021-07-08
2020 annual      14,986,000 DKK period to 2020-04-30 published 2020-12-22
2019 annual/4m    4,577,000 DKK period to 2019-04-30 published 2019-10-15
2018 annual          76,000 DKK period to 2018-12-31 published 2019-05-28
2017 annual          85,000 DKK period to 2017-12-31 published 2018-06-15
2016 annual          74,000 DKK period to 2016-12-31 published 2017-06-01
```

`annual/4m` marks a financial year of four months, after a change of year end.

## With curl

```bash
curl -H "Authorization: Bearer demo" \
  "https://www.tradingagentapp.com/api/v1/fundamentals?ticker=29800758.DK&view=latest&as_of=2026-12-24"
```

## Fields, and the line of the report each one is

| Field | Line in the report | NRE Group A/S |
|---|---|---:|
| `revenue` | Nettoomsætning | 11,001,000 DKK |
| `gross_profit` | Bruttofortjeneste | 4,941,000 DKK |
| `operating_income` | Resultat af primær drift | -1,462,000 DKK |
| `net_income` | Årets resultat | 2,424,000 DKK |
| `assets` | Aktiver i alt | 416,032,000 DKK |
| `equity` | Egenkapital | 95,779,000 DKK |
| `liabilities` | Total liabilities, provisions included | 320,253,000 DKK |
| `long_term_debt` | Langfristede gældsforpligtelser | 169,510,000 DKK |

Period to 2026-04-30, dated 2026-07-09, read on 2026-12-24.

## What to know

- `filed` is the day the register published the report.
- A company in reporting class B may publish gross profit in place of revenue. Then `gross_profit` is there and `revenue` is not.
- A parent under Danish GAAP usually appears with its own figures. A company that reports under IFRS (`annual/ifrs`) appears with the group's.
- Danish data must not be used for direct marketing (CVR Act, section 19).
- Updated weekly.

## Questions

**Is there an API for Danish annual accounts (regnskabsdata)?**

Yes. This one takes a CVR number and returns the figures of every published report since 2012 in one reply, so there is no XBRL to read. Each figure carries the day it was published.

**Are private companies included?**

Yes. An ApS or an A/S files its annual report whether or not it is listed, and nearly all the companies here are not.

More on this market: https://www.tradingagentapp.com/private-companies/denmark. How every market dates a figure: https://www.tradingagentapp.com/fundamentals/methodology. [All 14 markets](../README.md#markets).

## Source notice

It comes with every reply. Keep it with any copy of the figures.

> Source: Erhvervsstyrelsen (Danish Business Authority), offentliggjorte årsrapporter (distribution.virk.dk) — last updated 2026-12-22 / Indeholder data, som benyttes i henhold til vilkår for brug af danske offentlige data. CVR-numre: Det Centrale Virksomhedsregister (CVR); virksomhedsnavne som angivet i årsrapporterne. Reklamebeskyttelse: alle virksomheder behandles som reklamebeskyttede (CVR-loven § 19); data må ikke bruges til direkte markedsføring. Processed by WU Capital Limited (Trading Agent Data); not endorsed by Erhvervsstyrelsen. All entities are treated as advertising-protected (Danish CVR Act, section 19); not for direct marketing.
