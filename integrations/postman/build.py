"""Write the Postman collection and, with --run, send every request in it.

    python integrations/postman/build.py          write the collection
    python integrations/postman/build.py --run    send each request with the key demo
"""

import json
import os
import sys
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
FILE = os.path.join(HERE, "trading-agent-data.postman_collection.json")
SITE = "https://www.tradingagentapp.com"
API = "/api/v1/fundamentals"

DESCRIPTION = """Company accounts as filed with official registers and regulators: revenue, profit, assets, equity and more for about 4.3 million companies and other entities in 14 markets, most of them private companies. Every figure carries the date it was on file and its source.

The requests run as they stand. The collection variable `api_key` is set to `demo`, the public key for the sample companies used here. For any other company, put your own key in that variable: https://www.tradingagentapp.com/account/api-keys

The ID is the company's registration number with the country's ending, for example `0403091220.BE`. The first request finds it from a name.

Guide: https://www.tradingagentapp.com/developers
OpenAPI: https://www.tradingagentapp.com/openapi.json
Licences: https://www.tradingagentapp.com/licences

Keep the source notice in `attribution` beside the figures you show. Factual filing data, not investment advice."""

# name, path, query, needs a key, test lines, what it is for
REQUESTS = [
    ("Find a company's ID from its name", "/api/search",
     [("q", "solvay", "a name, a symbol or a registration number"), ("market", "BE", "optional: keep one market")], False,
     ["pm.expect(pm.response.json().results[0].ticker).to.eql('0403091220.BE');"],
     "Returns the IDs that the other requests take. No key is needed."),
    ("Latest accounts of a private company", API,
     [("ticker", "35942894.SK", "the company's ID"), ("view", "latest", "one value for each line of the accounts")], True,
     ["const f = pm.response.json().data;", "pm.expect(f.revenue.value).to.be.a('number');", "pm.expect(f.equity.filed).to.match(/^\\d{4}-\\d{2}-\\d{2}$/);"],
     "The latest value of every line that the filing states, each with its year, currency, period end and filing date. The company is Kia Sales Slovakia, from the Slovak Register of Financial Statements."),
    ("Several years of revenue, profit and equity", API,
     [("ticker", "10234957.EE", "the company's ID"), ("view", "history", "every filed value"), ("metric", "revenue,operating_income,net_income,equity", "the lines to return")], True,
     ["const rows = pm.response.json().data;", "pm.expect(rows.length).to.be.above(8);", "pm.expect(rows[0]).to.have.property('filed');"],
     "One row for each figure and year: `m` the line, `v` the value, `u` the unit, `fy` the year, `end` the period end, `filed` the filing date. The company is Telia Eesti, from the Estonian e-Business Register."),
    ("What was on file on a past day", API,
     [("ticker", "AAPL", "the company's ID"), ("metric", "revenue", "the lines to return"), ("as_of", "2022-01-01", "only filings dated on or before this day")], True,
     ["pm.response.json().data.forEach(r => pm.expect(r.filed <= '2022-01-01').to.be.true);"],
     "`as_of` leaves out everything filed later, so a backtest or a review of an old decision sees what could be known on that day."),
    ("The same rows as CSV", API,
     [("ticker", "E00414.JP", "the company's ID"), ("metric", "revenue,net_income,assets", "the lines to return"), ("format", "csv", "json or csv")], True,
     ["pm.expect(pm.response.headers.get('Content-Type')).to.include('text/csv');", "pm.expect(pm.response.text().split('\\n')[0]).to.include('source_attribution');"],
     "For a spreadsheet or a loader. Every row carries the source notice. The company is ITO EN, from EDINET in Japan."),
    ("Check a list of companies", API + "/coverage", None, False,
     ["pm.expect(pm.response.json()).to.be.an('object');"],
     "Send up to 1,000 registration numbers or \"name, country\" lines and see which ones are covered. No key is needed."),
    ("Data dictionary", API + "/dictionary", [], True,
     ["pm.expect(pm.response.text().length).to.be.above(1000);"],
     "What each line means, market by market."),
]
LINES = ["AAPL", "0403091220.BE", "Telia Eesti, Estonia"]


def item(name, path, query, key, tests, about):
    request = {
        "method": "GET",
        "header": [],
        "description": about,
        "url": {"raw": "{{base_url}}" + path, "host": ["{{base_url}}"], "path": path.strip("/").split("/")},
    }
    if query:
        request["url"]["raw"] += "?" + "&".join(f"{k}={v}" for k, v, _ in query)
        request["url"]["query"] = [{"key": k, "value": v, "description": d} for k, v, d in query]
    if not key:
        request["auth"] = {"type": "noauth"}
    if query is None:
        request["method"] = "POST"
        request["header"] = [{"key": "Content-Type", "value": "application/json"}]
        request["body"] = {"mode": "raw", "raw": json.dumps({"lines": LINES}, indent=2), "options": {"raw": {"language": "json"}}}
    script = ["pm.test('answers 200', () => pm.response.to.have.status(200));", "pm.test('has the figures the description names', () => {"]
    script += ["  " + line for line in tests] + ["});"]
    return {"name": name, "request": request, "response": [], "event": [{"listen": "test", "script": {"type": "text/javascript", "exec": script}}]}


def collection():
    return {
        "info": {
            "name": "Trading Agent Data: company accounts API, 14 markets",
            "description": DESCRIPTION,
            "schema": "https://schema.getpostman.com/json/collection/v2.1.0/collection.json",
        },
        "auth": {"type": "bearer", "bearer": [{"key": "token", "value": "{{api_key}}", "type": "string"}]},
        "variable": [{"key": "base_url", "value": SITE}, {"key": "api_key", "value": "demo"}],
        "item": [item(*r) for r in REQUESTS],
    }


def send(name, path, query, key, _tests, _about):
    url = SITE + path + ("?" + urllib.parse.urlencode([(k, v) for k, v, _ in query]) if query else "")
    headers = {"User-Agent": "company-financial-statements-api tests"}
    body = None
    if key:
        headers["Authorization"] = "Bearer demo"
    if query is None:
        headers["Content-Type"] = "application/json"
        body = json.dumps({"lines": LINES}).encode()
    with urllib.request.urlopen(urllib.request.Request(url, body, headers), timeout=60) as reply:
        text = reply.read()
        print(f"{reply.status} {len(text):>8,} bytes  {name}")


if __name__ == "__main__":
    with open(FILE, "w", encoding="utf-8", newline="\n") as f:
        json.dump(collection(), f, ensure_ascii=False, indent=2)
        f.write("\n")
    if "--run" in sys.argv:
        for r in REQUESTS:
            send(*r)
