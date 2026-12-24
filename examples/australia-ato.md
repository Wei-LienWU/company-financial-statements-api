# Australian corporate tax data by API: ATO transparency reports by ABN

Total income, taxable income and tax payable of about 6,500 large entities, as the Australian Taxation Office publishes them each year in its Corporate Tax Transparency report, by ABN. Income years from 2013–14.

```bash
pip install pit-fundamentals
```

## Find the company, by ABN or name

The search needs no key.

```python
import pit_fundamentals as pf

for c in pf.search("Woolworths Group", market="AU")[:3]:
    print(c["ticker"], c["name"])
```

```text
88000014675.AU WOOLWORTHS GROUP LIMITED
```

## Latest figures

This request needs no key either: the MCP server answers for every company with its most recent reported year.

```python
from mcp_request import call_tool   # examples/mcp_request.py, standard library only

reply = call_tool("get_latest_fundamentals", ticker="88000014675.AU")   # Woolworths Group
for field in ("tax_total_income", "tax_taxable_income", "tax_payable"):
    f = reply["data"][field]
    print(f"{field:18} {f['value']:>15,} {f['unit']}  period to {f['end']}, dated {f['filed']}")
```

```text
tax_total_income    59,470,797,770 AUD  period to 2025-06-30, dated 2026-10-13
tax_taxable_income   2,133,911,000 AUD  period to 2025-06-30, dated 2026-10-13
tax_payable            622,390,740 AUD  period to 2025-06-30, dated 2026-10-13
```

## With curl

```bash
curl https://www.tradingagentapp.com/api/mcp \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"get_latest_fundamentals","arguments":{"ticker":"88000014675.AU"}}}'
```

## Fields, and the line of the report each one is

| Field | Line in the report | Woolworths Group |
|---|---|---:|
| `tax_total_income` | Total income | 59,470,797,770 AUD |
| `tax_taxable_income` | Taxable income | 2,133,911,000 AUD |
| `tax_payable` | Tax payable | 622,390,740 AUD |

Period to 2025-06-30, dated 2026-10-13, read on 2026-12-24.

## What to know

- These are income tax figures, not financial statements. `tax_total_income` is not the revenue line of the accounts.
- `filed` is a day by which the ATO's file for that year was public. It is not a filing date.
- By law the ATO does not list a taxable income or tax payable that is zero or negative. Those cells are blank in its file and have no value here.
- One return can cover a whole tax-consolidated group under its head company.

## Questions

**Is there an API for the ATO's corporate tax transparency data?**

Yes. The ATO publishes one workbook for each income year. This API takes an ABN and returns the entity's years.

**Can I use the Python client for Australia?**

Yes, with a key of your own: `pf.fundamentals("88000014675.AU")`. The public demo key has no Australian entity in it, so the example above asks the MCP server, which needs no key.

More on this market: https://www.tradingagentapp.com/use-cases/australia-corporate-tax-data-api. How every market dates a figure: https://www.tradingagentapp.com/fundamentals/methodology. [All 14 markets](../README.md#markets).

## Source notice

It comes with every reply. Keep it with any copy of the figures.

> Source: Australian Taxation Office, Corporate Tax Transparency, Report of Entity Tax Information for each income year — CC BY 3.0 AU (https://creativecommons.org/licenses/by/3.0/au/) — last updated 2026-11-05 / Adapted by WU Capital Limited (Trading Agent Data): income tax figures selected and converted to our schema; each figure keyed to a date by which the ATO's file was public, not a filing date; blank fields left blank; entities listed without an ABN left out. Not endorsed by the Australian Taxation Office. Original data: https://data.gov.au/data/dataset/corporate-transparency
