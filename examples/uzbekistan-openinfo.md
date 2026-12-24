# Uzbek company accounts by API: openinfo.uz annual reports by tax number

The annual reports that Uzbek joint-stock companies, banks and insurers publish on the Unified Corporate Information Portal (openinfo.uz), by nine-digit tax number (INN, STIR). About 600 issuers, financial years from 2015, in soum.

```bash
pip install pit-fundamentals
```

## Find the company, by tax number or name

The search needs no key.

```python
import pit_fundamentals as pf

for c in pf.search("Uzbektelecom", market="UZ")[:3]:
    print(c["ticker"], c["name"])
```

```text
203366731.UZ "O'zbektelekom" aksiyadorlik kompaniyasi
```

## Latest figures

This request needs no key either: the MCP server answers for every company with its most recent reported year.

```python
from mcp_request import call_tool   # examples/mcp_request.py, standard library only

reply = call_tool("get_latest_fundamentals", ticker="203366731.UZ")   # Uzbektelecom
for field in ("revenue", "operating_income", "net_income", "assets", "equity"):
    f = reply["data"][field]
    print(f"{field:16} {f['value']:>18,} {f['unit']}  period to {f['end']}, dated {f['filed']}")
```

```text
revenue          10,512,797,471,000 UZS  period to 2025-12-31, dated 2026-07-10
operating_income  1,431,367,549,000 UZS  period to 2025-12-31, dated 2026-07-10
net_income          590,906,080,000 UZS  period to 2025-12-31, dated 2026-07-10
assets           13,530,348,888,000 UZS  period to 2025-12-31, dated 2026-07-10
equity            3,030,753,112,000 UZS  period to 2025-12-31, dated 2026-07-10
```

## With curl

```bash
curl https://www.tradingagentapp.com/api/mcp \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"get_latest_fundamentals","arguments":{"ticker":"203366731.UZ"}}}'
```

## Fields, and the line of the report each one is

| Field | Line in the report | Uzbektelecom |
|---|---|---:|
| `revenue` | Line 010, Чистая выручка от реализации продукции (net sales) | 10,512,797,471,000 UZS |
| `gross_profit` | Line 030, Валовая прибыль (убыток) от реализации продукции (gross profit) | 3,783,149,387,000 UZS |
| `operating_income` | Line 100, Прибыль (убыток) от основной деятельности (operating profit) | 1,431,367,549,000 UZS |
| `pretax_income` | Line 240, Прибыль (убыток) до уплаты налога на прибыль (profit before tax) | 742,054,818,000 UZS |
| `net_income` | Line 270, Чистая прибыль (убыток) отчётного периода (net profit) | 590,906,080,000 UZS |
| `assets` | Line 400, Всего по активу баланса (total assets) | 13,530,348,888,000 UZS |
| `liabilities` | Line 770, Обязательства, итого (total liabilities) | 10,499,595,776,000 UZS |
| `equity` | Line 480, Источники собственных средств, итого (total equity) | 3,030,753,112,000 UZS |
| `current_assets` | Line 390, Текущие активы, итого (current assets) | 2,907,855,651,000 UZS |
| `inventories` | Line 140, Товарно-материальные запасы, всего (inventories) | 889,252,507,000 UZS |

Period to 2025-12-31, dated 2026-07-10, read on 2026-12-24.

## What to know

- The accounts are the issuer's own, under the national accounting standards. Reports under IFRS are not included.
- `filed` is the latest of the day the issuer published the report, the day the portal approved it and the day it was last changed there.
- The forms are in thousands of soum. The figures here are in soum.
- The form for banks has no revenue line, so a bank has no `revenue`.
- Updated monthly.

## Questions

**Is there an API for financial statements of companies in Uzbekistan?**

Yes. This one takes a tax number and returns the figures of the annual reports on openinfo.uz under English field names, with the same schema as thirteen other markets.

**Can I use the Python client for Uzbekistan?**

Yes, with a key of your own: `pf.latest("203366731.UZ")`. The public demo key has no Uzbek company in it, so the example above asks the MCP server, which needs no key.

More on this market: https://www.tradingagentapp.com/use-cases/uzbekistan-financial-statements-api. How every market dates a figure: https://www.tradingagentapp.com/fundamentals/methodology. [All 14 markets](../README.md#markets).

## Source notice

It comes with every reply. Keep it with any copy of the figures.

> Source: Unified Corporate Information Portal openinfo.uz (https://openinfo.uz), National Agency for Prospective Projects of the Republic of Uzbekistan — last updated 2026-12-13 / Adapted by WU Capital Limited (Trading Agent Data): figures selected, dated, checked and converted to our schema; values calculated by us as the Source Conditions Schedule describes; natural persons left out. This copy is supplied under the Trading Agent Data licence (https://www.tradingagentapp.com/licences). Not endorsed by the Agency.
