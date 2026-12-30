# Trading Agent Data: private company annual accounts and financial statements, 14 markets

[![Ask DeepWiki](https://deepwiki.com/badge.svg)](https://deepwiki.com/Wei-LienWU/company-financial-statements-api)

Company financial statements API: the Python client, with a worked example for each market. Balance sheets, income statements and cash flows of about 4.3 million companies and other registered entities in 14 markets, through one API and in one schema. Most are private companies. The figures come from official filings: EDINET in Japan, DART in South Korea, MOPS in Taiwan, SEC 10-K and 10-Q filings in the United States, and the company registers of Belgium, Denmark, Estonia, France, Latvia, Slovakia and Sweden. Every figure carries the date it was on file.

`pit-fundamentals` is the Python client. It has no dependencies, and the public key built into it runs every Python example here.

```bash
pip install pit-fundamentals
```

```python
import pit_fundamentals as pf

for ticker in ("AAPL", "E00414.JP", "005930.KS", "0403091220.BE", "10234957.EE"):
    f = pf.latest(ticker, as_of="2026-12-24")["revenue"]
    print(f"{ticker:14} {f['value']:>23,.0f} {f['unit']}  year to {f['end']}, filed {f['filed']}")
```

```text
AAPL                   478,834,000,000 USD  year to 2026-09-26, filed 2026-11-03
E00414.JP              497,877,000,000 JPY  year to 2026-04-30, filed 2026-07-21
005930.KS          333,605,938,000,000 KRW  year to 2025-12-31, filed 2026-03-10
0403091220.BE               72,242,404 EUR  year to 2025-12-31, filed 2026-05-26
10234957.EE                363,164,000 EUR  year to 2025-12-31, filed 2026-06-30
```

These are Apple, ITO EN, Samsung Electronics, Solvay's Belgian parent company and Telia Eesti. [Thirty figures with links to their official filings](https://www.tradingagentapp.com/fundamentals/check-our-figures) are there to check.

## Markets

Each page has a request you can run, the reply it gets, and a table that matches our field names to the lines of the local report.

| Market | Filings | Entities | From | Ticker | Page |
|---|---|---:|---|---|---|
| Japan | Annual securities reports, EDINET | 4,900 | 2016 | `E00414.JP` | [EDINET](https://github.com/Wei-LienWU/company-financial-statements-api/blob/main/examples/japan-edinet.md) |
| South Korea | Annual reports, DART | 2,500 | 2016 | `005930.KS` | [DART](https://github.com/Wei-LienWU/company-financial-statements-api/blob/main/examples/south-korea-dart.md) |
| Taiwan | Quarterly and annual reports, MOPS | 3,100 | 2013 | `2330.TW` | [MOPS](https://github.com/Wei-LienWU/company-financial-statements-api/blob/main/examples/taiwan-mops.md) |
| United States | 10-K and 10-Q filings, SEC EDGAR | 14,400 | 2014 | `AAPL` | [SEC](https://github.com/Wei-LienWU/company-financial-statements-api/blob/main/examples/united-states-sec.md) |
| Belgium | Annual accounts, National Bank of Belgium | 724,000 | 2019 | `0403091220.BE` | [NBB](https://github.com/Wei-LienWU/company-financial-statements-api/blob/main/examples/belgium-nbb.md) |
| Denmark | Annual reports by CVR number, Danish Business Authority | 553,000 | 2012 | `29800758.DK` | [CVR](https://github.com/Wei-LienWU/company-financial-statements-api/blob/main/examples/denmark-cvr.md) |
| Sweden | Digital annual reports, Bolagsverket | 590,000 | 2020 | `5568502453.SE` | [Bolagsverket](https://github.com/Wei-LienWU/company-financial-statements-api/blob/main/examples/sweden-bolagsverket.md) |
| Estonia | Annual reports, e-Business Register (RIK) | 330,000 | 2019 | `10234957.EE` | [RIK](https://github.com/Wei-LienWU/company-financial-statements-api/blob/main/examples/estonia-rik.md) |
| Slovakia | Financial statements, Register účtovných závierok (RÚZ) | 372,000 | 2019 | `35942894.SK` | [RÚZ](https://github.com/Wei-LienWU/company-financial-statements-api/blob/main/examples/slovakia-ruz.md) |
| Latvia | Annual reports, Register of Enterprises | 148,000 | 2020 | `50003050931.LV` | [Register of Enterprises](https://github.com/Wei-LienWU/company-financial-statements-api/blob/main/examples/latvia-ur.md) |
| France | Annual accounts, INPI Registre national des entreprises | 1,520,000 | 2017 | SIREN + `.FR` | [methodology](https://www.tradingagentapp.com/fundamentals/methodology) |
| Uzbekistan | Annual reports, openinfo.uz | 600 | 2015 | `203366731.UZ` | [openinfo.uz](https://github.com/Wei-LienWU/company-financial-statements-api/blob/main/examples/uzbekistan-openinfo.md) |
| Australia | Corporate tax transparency figures, ATO (tax figures, not accounts) | 6,500 | 2013 | `88000014675.AU` | [ATO](https://github.com/Wei-LienWU/company-financial-statements-api/blob/main/examples/australia-ato.md) |
| New Zealand | Annual returns of registered charities, Charities Register | 27,500 | 2008 | `CC21860.NZC` | [methodology](https://www.tradingagentapp.com/fundamentals/methodology) |

Counts are rounded down, as of December 2026. `pf.coverage()` returns the current ones.

Two markets have a repository of their own, with a command-line lookup by company number or name: [Danish annual reports](https://github.com/Wei-LienWU/danish-annual-reports-api) and [Slovak financial statements](https://github.com/Wei-LienWU/slovak-financial-statements-api).

## The date on every figure

`filed` is the day a figure was on file, as its market records it: the filing, deposit or publication date where the register gives one, the statutory deadline in Taiwan, and a register's own record date in a few others. The [methodology](https://www.tradingagentapp.com/fundamentals/methodology) has the definition for each market.

`as_of` asks for the figures dated on or before a day. A figure is kept as first reported: a later filing that restates the period does not replace it. A backtest that asks for a past day therefore gets the figures that were on file by then, and none from later.

[`examples/as_of_panel.py`](https://github.com/Wei-LienWU/company-financial-statements-api/blob/main/examples/as_of_panel.py) builds the table a backtest needs with pandas: for each company and month end, the latest annual report on file.

## Functions

| Call | Returns |
|---|---|
| `pf.search("Toyota", market="JP")` | up to 8 companies by name, securities code or registration number, each with its ticker; no key needed |
| `pf.latest(ticker, as_of=None)` | the latest value of each metric on that day |
| `pf.fundamentals(ticker, metric=None, as_of=None, from_=None)` | the history, one row per figure |
| `pf.to_df(rows)` | those rows as a pandas DataFrame, with the source notice on every row |
| `pf.coverage()` | the markets with their counts and dates, and the metrics |
| `pf.dictionary()` | the definition of each detailed line (receivables, inventories, capex and others), market by market |
| `pf.attribution(["JP", "TW"])` | the source notices as text, to keep beside a file of the data |

Dates are a `datetime.date` or a `"YYYY-MM-DD"` string.

## Keys

- **No account:** the key `demo` is built in. It reads about 60 companies in twelve markets at full history.
- **An account key** reads every company at its most recent reported fiscal year: [developers page](https://www.tradingagentapp.com/developers).
- **An evaluation key** reads up to 1,000 companies at full history for 30 days, for a work email: [evaluation](https://www.tradingagentapp.com/fundamentals/evaluate).
- **A licence key** reads full history. Plans and prices: [pricing.md](https://www.tradingagentapp.com/pricing.md).

```bash
export PIT_FUNDAMENTALS_KEY=ta_live_xxxxxxxx
```

The code stays the same with any key.

## For AI assistants

An MCP server at `https://www.tradingagentapp.com/api/mcp` gives AI assistants the same data through eight read-only tools. Each company's most recent year needs no key. Set-up for Claude, ChatGPT, Cursor, VS Code and others: [pit-fundamentals-mcp](https://github.com/Wei-LienWU/pit-fundamentals-mcp). [`examples/mcp_request.py`](https://github.com/Wei-LienWU/company-financial-statements-api/blob/main/examples/mcp_request.py) calls it from a script.

For a client that starts local programs instead of connecting to an address: `uvx company-accounts-mcp` ([PyPI](https://pypi.org/project/company-accounts-mcp/), [source](https://github.com/Wei-LienWU/company-financial-statements-api/tree/main/integrations/mcp-python)). Same tools, Python standard library only.

## In other tools

Each runs as it stands with the key `demo`: [n8n](https://github.com/Wei-LienWU/company-financial-statements-api/tree/main/integrations/n8n), [Airbyte](https://github.com/Wei-LienWU/company-financial-statements-api/tree/main/integrations/airbyte), [Postman](https://github.com/Wei-LienWU/company-financial-statements-api/tree/main/integrations/postman), [JavaScript and the Vercel AI SDK](https://github.com/Wei-LienWU/company-financial-statements-api/tree/main/js) (`npm install trading-agent-data`), [LangChain](https://github.com/Wei-LienWU/langchain-company-financials) and [OpenBB](https://pypi.org/project/openbb-tradingagent/). A [notebook](https://github.com/Wei-LienWU/company-financial-statements-api/blob/main/notebooks/belgium-annual-accounts.ipynb) reads Belgian company accounts step by step. All of them on one page: [integrations](https://www.tradingagentapp.com/developers/integrations).

## Questions

**Does it cover private companies?**

Yes. In Belgium, Denmark, Estonia, France, Latvia, Slovakia and Sweden, unlisted companies file accounts too, and they are most of the data.

**Can I compare a Japanese company with a Belgian one?**

The fields and their names are the same. The accounting rules are not, and neither is the reporting entity: `basis` says whether a figure is the group's or the company's own. `pf.dictionary()` gives each line's definition by market.

**Is a missing value a zero?**

No. A field is absent when the report does not give it. Total liabilities are in some cases calculated from the balance sheet of the same report; the [methodology](https://www.tradingagentapp.com/fundamentals/methodology) says where.

**Does it have share prices or forecasts?**

No. It has figures that companies filed.

## Licence

The code in this repository is under the MIT licence. The data is not: it is supplied under the [Trading Agent Data licences](https://www.tradingagentapp.com/licences), and data read with the demo key or an account key under the [Free Licence](https://www.tradingagentapp.com/licences/free). Using the data means you accept them. Each reply names its source and carries that source's notice; keep the notice with any copy of the figures.

## Tests

`python tests/test_client.py` runs offline. `python tests/check_examples.py` runs every Python example in this README and in `examples/` against the API and compares the output with what is printed.

Trading Agent Data is a product of WU Capital Limited, Auckland, New Zealand (NZBN 9429053731630).
