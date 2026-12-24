# MOPS data in Python: quarterly financial statements of Taiwanese companies

The statements that Taiwanese companies file with the Market Observation Post System (MOPS, 公開資訊觀測站), by stock code, with English field names. About 3,100 companies: listed on TWSE, traded on TPEx or the emerging market, or public without a listing, some since delisted. Quarterly from 2013.

```bash
pip install pit-fundamentals
```

## Find the company, by stock code or name

The search needs no key.

```python
import pit_fundamentals as pf

for c in pf.search("MediaTek", market="TW")[:3]:
    print(c["ticker"], c["name"])
```

```text
2454.TW MediaTek
```

## Latest figures

The public key `demo` is built into the client, so this runs without an account.

```python
import pit_fundamentals as pf

snap = pf.latest("2330.TW", as_of="2026-12-24")   # TSMC
for field in ("revenue", "operating_income", "net_income", "assets", "equity"):
    f = snap[field]
    print(f"{field:16} {f['value']:>18,} {f['unit']}  period to {f['end']}, dated {f['filed']}")
```

```text
revenue           1,494,243,284,000 TWD  period to 2026-09-30, dated 2026-11-16
operating_income    876,445,164,000 TWD  period to 2026-09-30, dated 2026-11-16
net_income          763,340,827,000 TWD  period to 2026-09-30, dated 2026-11-16
assets           10,052,887,514,000 TWD  period to 2026-09-30, dated 2026-11-16
equity            7,043,227,430,000 TWD  period to 2026-09-30, dated 2026-11-16
```

## Quarters and full years

```python
import pit_fundamentals as pf

rows = pf.fundamentals("2330.TW", metric="revenue", as_of="2026-12-24")
for r in rows[:7]:
    print(r["fy"], r["fp"], f"{r['v']:>17,}", r["u"], "period to", r["end"], "dated", r["filed"])
```

```text
2026 Q3 1,494,243,284,000 TWD period to 2026-09-30 dated 2026-11-16
2026 Q2 1,270,380,250,000 TWD period to 2026-06-30 dated 2026-08-14
2026 Q1 1,134,103,440,000 TWD period to 2026-03-31 dated 2026-05-15
2025 Q3   989,918,318,000 TWD period to 2025-09-30 dated 2025-11-14
2025 Q2   933,791,869,000 TWD period to 2025-06-30 dated 2025-08-14
2025 Q1   839,253,664,000 TWD period to 2025-03-31 dated 2025-05-15
2025 FY 3,809,054,272,000 TWD period to 2025-12-31 dated 2026-03-31
```

## With curl

```bash
curl -H "Authorization: Bearer demo" \
  "https://www.tradingagentapp.com/api/v1/fundamentals?ticker=2330.TW&view=latest&as_of=2026-12-24"
```

## Fields, and the line of the report each one is

| Field | Line in the report | TSMC |
|---|---|---:|
| `revenue` | 營業收入 (operating revenue) | 1,494,243,284,000 TWD |
| `gross_profit` | 營業毛利（毛損） (gross profit) | 992,378,650,000 TWD |
| `operating_income` | 營業利益（損失） (operating income) | 876,445,164,000 TWD |
| `pretax_income` | 稅前淨利（淨損） (profit before tax) | 911,038,770,000 TWD |
| `net_income` | 本期淨利（淨損） (net income) | 763,340,827,000 TWD |
| `eps` | 基本每股盈餘 (basic earnings per share) | 29.43 TWD/shares |
| `assets` | 資產總計 (total assets) | 10,052,887,514,000 TWD |
| `liabilities` | 負債總計 (total liabilities) | 3,009,660,084,000 TWD |
| `equity` | 權益總計 (total equity) | 7,043,227,430,000 TWD |
| `cash` | 現金及約當現金 (cash and cash equivalents) | 3,621,893,991,000 TWD |
| `trade_receivables` | 應收帳款淨額 (accounts receivable, net) | 475,311,759,000 TWD |
| `inventories` | 存貨 (inventories) | 427,753,380,000 TWD |
| `cash_flow_operating` | 營業活動之淨現金流入（流出） (cash flow from operating activities, annual) | 2,274,975,625,000 TWD |

Period to 2026-09-30, dated 2026-11-16, read on 2026-12-24. Figures the quarterly report does not carry are the last full year's.

## What to know

- Income figures are single quarters. The reports state year-to-date totals, so a second-quarter report covers six months; here the second quarter is three. Do not difference neighbouring quarters again.
- The full year is a row of its own (`fp` is `FY`). The fourth quarter of an income figure is that year less its three quarters.
- `filed` is the statutory deadline of the report, moved to the next business day when it falls on a day off. It is not the day the company filed. A company that files on time has published by then.
- `basis` is `consolidated`, or `solo` for a company with no subsidiaries, which files individual statements.
- Records from the MOPS archive are not open data. Keep the source notice below with any copy.
- Updated weekly for the main figures of listed companies, and after each quarterly deadline for the rest.

## Questions

**Is there an API for MOPS filings in English?**

Yes, this one: the figures of MOPS filings by stock code, under English field names, in New Taiwan dollars, with every quarter since 2013 in one request. Company names are the Chinese names on file, and the larger companies also answer to their English name.

**Does it cover companies that are not listed?**

Yes. OTC (上櫃), emerging-market (興櫃) and public companies without a listing (公開發行) are in the same data.

More on this market: https://www.tradingagentapp.com/use-cases/taiwan-financial-statements-api. How every market dates a figure: https://www.tradingagentapp.com/fundamentals/methodology. [All 14 markets](../README.md#markets).

## Source notice

It comes with every reply. Keep it with any copy of the figures.

> 臺灣證券交易所 2026 上市公司綜合損益表(一般業)、上市公司綜合損益表(金融業)、上市公司綜合損益表(證券期貨業)、上市公司綜合損益表(金控業)、上市公司綜合損益表(保險業)、上市公司綜合損益表(異業)、上市公司資產負債表(一般業)、上市公司資產負債表(金融業)、上市公司資產負債表(證券期貨業)、上市公司資產負債表(金控業)、上市公司資產負債表(保險業)、上市公司資產負債表(異業)（臺灣證券交易所 OpenAPI t187ap06_L、t187ap07_L，v1）。此開放資料依政府資料開放授權條款 (Open Government Data License) 進行公眾釋出，使用者於遵守本條款各項規定之前提下，得利用之。政府資料開放授權條款：https://data.gov.tw/license — last updated 2026-12-23 / 本資料由 WU Capital Limited（Trading Agent Data）擷取、欄位對應、格式轉換，並以同年度已儲存之前期數值自累計數相減換算為單季數；內容如與原始資料有出入，以臺灣證券交易所公告為準，亦不代表臺灣證券交易所之立場。 — Taiwan Stock Exchange, 2026, listed-company statements of comprehensive income and balance sheets, all six industry formats (OpenAPI t187ap06_L, t187ap07_L, v1), released under the Open Government Data License. Processed by WU Capital Limited (Trading Agent Data): fields mapped and reformatted, and cumulative year-to-date income figures converted to single quarters by subtracting the earlier quarters of the same year. Where it differs from the original data, the Taiwan Stock Exchange's publication prevails; not endorsed by the Taiwan Stock Exchange.
>
> 資料來源：臺灣證券交易所公開資訊觀測站（MOPS）財務報告 XBRL 檔案（https://mops.twse.com.tw） — Source: Taiwan Stock Exchange, Market Observation Post System (MOPS), XBRL financial reports — last updated 2026-12-23 / 本資料由 WU Capital Limited（Trading Agent Data）擷取、欄位對應及格式轉換；內容如與原始申報有出入，以公開資訊觀測站公告為準，亦不代表臺灣證券交易所之立場。政府資料開放授權條款僅適用於臺灣證券交易所 OpenAPI 資料。 — Processed by WU Capital Limited (Trading Agent Data): fields mapped and reformatted. Where it differs from the original filing, the filing on MOPS prevails; not endorsed by the Taiwan Stock Exchange. The Open Government Data License applies only to Taiwan Stock Exchange OpenAPI data.
