# DART financial statements in Python: Korean listed companies, English field names

The consolidated statements (연결재무제표) in the annual reports (사업보고서) that Korean listed companies file on DART, the disclosure system of the Financial Supervisory Service, by stock code. About 2,500 companies of KOSPI and KOSDAQ, some since delisted, from 2016. Each figure is the one first filed.

```bash
pip install pit-fundamentals
```

## Find the company, by stock code or name

The search needs no key.

```python
import pit_fundamentals as pf

for c in pf.search("Samsung Electronics", market="KR")[:3]:
    print(c["ticker"], c["name"])
```

```text
005930.KS Samsung Electronics
```

## Latest figures

The public key `demo` is built into the client, so this runs without an account.

```python
import pit_fundamentals as pf

snap = pf.latest("005930.KS", as_of="2026-12-24")   # Samsung Electronics
for field in ("revenue", "operating_income", "net_income", "assets", "equity"):
    f = snap[field]
    print(f"{field:16} {f['value']:>19,} {f['unit']}  period to {f['end']}, filed {f['filed']}")
```

```text
revenue          333,605,938,000,000 KRW  period to 2025-12-31, filed 2026-03-10
operating_income  43,601,051,000,000 KRW  period to 2025-12-31, filed 2026-03-10
net_income        45,206,805,000,000 KRW  period to 2025-12-31, filed 2026-03-10
assets           566,942,110,000,000 KRW  period to 2025-12-31, filed 2026-03-10
equity           436,320,337,000,000 KRW  period to 2025-12-31, filed 2026-03-10
```

## Revenue by year, with the receipt number of each report

```python
import pit_fundamentals as pf

rows = pf.fundamentals("005930.KS", metric="revenue", as_of="2026-12-24")
for r in rows[:5]:
    print(r["fy"], f"{r['v']:>19,}", r["u"], "filed", r["filed"], "receipt", r["src"])
```

```text
2025 333,605,938,000,000 KRW filed 2026-03-10 receipt 20260310002820
2024 300,870,903,000,000 KRW filed 2025-03-11 receipt 20250311001085
2023 258,935,494,000,000 KRW filed 2024-03-12 receipt 20240312000736
2022 302,231,360,000,000 KRW filed 2023-03-07 receipt 20230307000542
2021 279,604,799,000,000 KRW filed 2022-03-08 receipt 20220308000798
```

The receipt number (접수번호) opens the report itself: `https://dart.fss.or.kr/dsaf001/main.do?rcpNo=` followed by the number.

## With curl

```bash
curl -H "Authorization: Bearer demo" \
  "https://www.tradingagentapp.com/api/v1/fundamentals?ticker=005930.KS&view=latest&as_of=2026-12-24"
```

## Fields, and the line of the report each one is

| Field | Line in the report | Samsung Electronics |
|---|---|---:|
| `revenue` | 매출액 (revenue) | 333,605,938,000,000 KRW |
| `gross_profit` | 매출총이익 (gross profit) | 131,370,425,000,000 KRW |
| `operating_income` | 영업이익 (operating profit) | 43,601,051,000,000 KRW |
| `net_income` | 당기순이익 (profit for the year) | 45,206,805,000,000 KRW |
| `assets` | 자산총계 (total assets) | 566,942,110,000,000 KRW |
| `liabilities` | 부채총계 (total liabilities) | 130,621,773,000,000 KRW |
| `equity` | 자본총계 (total equity) | 436,320,337,000,000 KRW |
| `current_assets` | 유동자산 (current assets) | 247,684,612,000,000 KRW |
| `current_liabilities` | 유동부채 (current liabilities) | 106,411,348,000,000 KRW |
| `inventories` | 재고자산 (inventories) | 52,636,828,000,000 KRW |
| `cash_flow_operating` | 영업활동현금흐름 (cash flow from operating activities) | 85,315,148,000,000 KRW |
| `capex` | 유형자산의 취득 (purchase of property, plant and equipment) | 47,522,179,000,000 KRW |

Period to 2025-12-31, dated 2026-03-10, read on 2026-12-24.

## What to know

- `filed` is the date of the original report's DART receipt (접수일자).
- When a report is amended (기재정정), the original's figures, date and receipt number stay. A later correction neither replaces nor joins them.
- Income figures come from the income statement and balance-sheet figures from the balance sheet, under K-IFRS.
- `u` is the currency of the report: won, and CNY, HKD or JPY for some foreign companies listed in Korea.
- A figure that the original filing does not give in structured form is left out. Updated weekly.

## Questions

**How is this different from OpenDART?**

OpenDART's request for full statements (`fnlttSinglAcntAll`) takes a company, a business year and a report type. Here one request returns every year of a company, under the field names used for all 14 markets, and a report amended later does not change what an earlier date returns.

**When do Korean annual reports arrive?**

In accounts for 2024, the median report reached DART 78 days after the year end, and nine in ten were there by day 80 ([filing times in 12 markets](https://www.tradingagentapp.com/research/annual-accounts-filing-times)).

More on this market: https://www.tradingagentapp.com/use-cases/south-korea-financial-statements-api. How every market dates a figure: https://www.tradingagentapp.com/fundamentals/methodology. [All 14 markets](../README.md#markets).

## Source notice

It comes with every reply. Keep it with any copy of the figures.

> Source: Financial Supervisory Service (Korea), OpenDART (https://opendart.fss.or.kr) — last updated 2026-12-22 / Processed by WU Capital Limited (Trading Agent Data); not endorsed by the Financial Supervisory Service.
