"""pit-fundamentals: company financial statements by API, each figure dated.

The Python client of Trading Agent Data (https://www.tradingagentapp.com):
financial statements of about 4.3 million companies and other registered
entities in 14 markets, in one schema, most of them private companies.

  securities filers     Japan (EDINET), South Korea (DART), Taiwan (MOPS),
                        United States (SEC 10-K and 10-Q)
  company registers     Belgium, Denmark, Estonia, France, Latvia, Slovakia,
                        Sweden
  others                Uzbekistan (openinfo.uz), New Zealand registered
                        charities, corporate tax figures of large Australian
                        entities (tax figures, not accounts)

Every figure carries `filed`, the date it was on file as its market records
it, and `as_of=T` returns only the figures dated on or before T. A figure is
kept as first reported: a later filing that restates the period does not
replace it. What the date is in each market, and the two cases that differ,
are on https://www.tradingagentapp.com/fundamentals/methodology.

    import pit_fundamentals as pf

    pf.search("Toyota", market="JP")                # name or code -> ticker
    pf.latest("E00414.JP")                          # latest value per metric
    pf.latest("AAPL", as_of="2022-01-01")           # what was on file that day
    rows = pf.fundamentals("2330.TW")               # full history, one row per figure
    df = pf.to_df(rows)                             # with pandas installed

This runs as it stands: the public key `demo` is built in and reads about 60
companies at full history. A key of your own reads the others: an account key
at each company's most recent reported fiscal year, an evaluation or licence
key at full history. Set PIT_FUNDAMENTALS_KEY (or TRADING_AGENT_API_KEY) in
the environment, or pass api_key=...; the code stays the same.

Before comparing markets:
  Taiwan's income figures are single quarters. The reports state year-to-date
  totals and are converted, so do not difference neighbouring quarters again.
  Taiwan's date is the statutory deadline of the report, not the day a company
  filed it. Records from the MOPS archive are not open data.
  Quarterly rows (United States, Taiwan) carry the CALENDAR year and quarter
  that contain the period end, not the company's fiscal quarter: Apple's
  quarter ending 2025-12-27 is fy 2025, fp Q4 (Apple's fiscal Q1 of 2026).
  Belgian, Swedish and French company accounts are the legal entity's own, not
  the group's, and many Belgian, Danish and French companies lawfully publish
  no revenue. A field is absent when the report does not give it; total
  liabilities are in some cases calculated from the same balance sheet.

Every reply carries its source notice, and so do the results of fundamentals()
and latest() (`.attribution`), with the licence (`.licence`) and the company's
register entry (`.company`). The code is MIT licensed. The data is supplied
under the Trading Agent Data licences, https://www.tradingagentapp.com/licences;
data read with the demo key or an account key is supplied under the Free
Licence, https://www.tradingagentapp.com/licences/free, and using it means you
accept that licence.
"""

from __future__ import annotations

import datetime as _dt
import json
import os
import re
import urllib.error
import urllib.parse
import urllib.request
import warnings

__all__ = [
    "search", "latest", "fundamentals", "to_df", "coverage", "dictionary", "attribution",
    "Rows", "Snapshot", "ApiError", "FreeTierDepthWarning",
]
__version__ = "0.4.1"

BASE_URL = os.environ.get("PIT_FUNDAMENTALS_BASE", "https://www.tradingagentapp.com/api/v1")
DEMO_KEY = "demo"

_ISO_DAY = re.compile(r"^\d{4}-\d{2}-\d{2}$")


class ApiError(RuntimeError):
    """Raised when the API returns a non-2xx response."""

    def __init__(self, status: int, body: str):
        super().__init__(f"HTTP {status}: {body[:300]}")
        self.status = status
        self.body = body


class FreeTierDepthWarning(UserWarning):
    """The reply is the free tier's latest fiscal year, not the full record."""


class _Meta:
    """What travels with the data: attribution, licence, company, depth."""

    attribution: dict
    licence: dict | None
    company: dict | None
    as_of: str | None
    point_in_time: str | None
    full_history: bool | None
    history_depth: dict | None
    schema: dict | None
    ticker: str | None

    def _set_meta(self, out: dict) -> None:
        self.attribution = out.get("attribution") or {}
        self.licence = out.get("licence")
        self.company = out.get("company")
        self.as_of = out.get("as_of")
        self.point_in_time = out.get("point_in_time")
        self.full_history = out.get("full_history")
        self.history_depth = out.get("history_depth")
        self.schema = out.get("schema")
        self.ticker = out.get("ticker")


class Rows(list, _Meta):
    """The rows of fundamentals(): a plain list of row dicts, plus the reply's
    `.attribution` (market -> notice), `.licence`, `.company`, `.as_of`,
    `.full_history` and `.history_depth`. The attribution is a condition of
    several source licences (Taiwan, Japan, France, New Zealand): keep it with
    every copy of the data; to_df() puts it on every row."""

    def __init__(self, rows=(), out: dict | None = None):
        super().__init__(rows)
        self._set_meta(out or {})


class Snapshot(dict, _Meta):
    """The facts of latest(): a plain dict of metric -> fact, plus the same
    attributes as Rows. Each fact carries fy, fp, end, filed and form: a
    quarterly fp means one quarter's figure, not a full year."""

    def __init__(self, facts=None, out: dict | None = None):
        super().__init__(facts or {})
        self._set_meta(out or {})


def _key(api_key: str | None) -> str:
    return (
        api_key
        or os.environ.get("PIT_FUNDAMENTALS_KEY")
        or os.environ.get("TRADING_AGENT_API_KEY")
        or DEMO_KEY
    )


def _day(value, name: str) -> str | None:
    """A date or a 'YYYY-MM-DD' string, as the API requires; anything else is
    refused here rather than read as a different day."""
    if value is None or value == "":
        return None
    if isinstance(value, _dt.datetime):
        return value.date().isoformat()
    if isinstance(value, _dt.date):
        return value.isoformat()
    if isinstance(value, str) and _ISO_DAY.match(value):
        try:
            _dt.date.fromisoformat(value)
            return value
        except ValueError:
            pass
    raise ValueError(f"{name} must be a date or a 'YYYY-MM-DD' string, e.g. '2022-01-01'; got {value!r}")


def _url(path: str, params: dict) -> str:
    qs = urllib.parse.urlencode({k: v for k, v in params.items() if v is not None})
    return f"{BASE_URL}{path}" + (f"?{qs}" if qs else "")


def _request(path: str, params: dict, api_key: str | None):
    req = urllib.request.Request(
        _url(path, params),
        headers={
            "Authorization": f"Bearer {_key(api_key)}",
            "User-Agent": f"pit-fundamentals/{__version__}",
        },
    )
    return _open(req)


def _open(req: urllib.request.Request):
    try:
        return urllib.request.urlopen(req, timeout=60)
    except urllib.error.HTTPError as e:  # pragma: no cover - passthrough
        raise ApiError(e.code, e.read().decode("utf-8", "replace")) from None


def _get(path: str, params: dict, api_key: str | None):
    with _request(path, params, api_key) as r:
        return json.loads(r.read().decode("utf-8"))


def _warn_depth(out: dict, ticker: str) -> None:
    depth = out.get("history_depth")
    if out.get("full_history") is False and depth:
        evaluation = depth.get("evaluation_key")
        warnings.warn(
            f"{ticker}: {depth.get('note', 'latest fiscal year only')}"
            + (f" Evaluation key: {evaluation}" if evaluation else ""),
            FreeTierDepthWarning,
            stacklevel=3,
        )


def _search(params: dict) -> dict:
    """The name search sits beside /v1 and takes no key."""
    base = BASE_URL[: -len("/v1")] if BASE_URL.endswith("/v1") else BASE_URL
    qs = urllib.parse.urlencode({k: v for k, v in params.items() if v is not None})
    req = urllib.request.Request(f"{base}/search?{qs}", headers={"User-Agent": f"pit-fundamentals/{__version__}"})
    with _open(req) as r:
        return json.loads(r.read().decode("utf-8"))


def search(query: str, *, market: str | None = None) -> list:
    """Find a ticker from a company's name, securities code or registration
    number: up to 8 hits, best first, each {"ticker", "name", "market"}. Pass
    the ticker to latest() or fundamentals() as it is. No key needed.

    Names are the register's own (Japanese, Korean and Taiwanese companies in
    their own script); the larger ones also answer to their English name.
    `market` keeps one market: BE, DK, EE, FR, JP, KR, LV, NZC, SE, SK, TW,
    US, UZ or AU.
    """
    if not isinstance(query, str) or not query.strip():
        raise ValueError("query must be a name, a securities code or a registration number")
    out = _search({"q": query.strip(), "market": market.strip().upper() if market else None})
    return out.get("results", [])


def fundamentals(
    ticker: str,
    *,
    as_of=None,
    metric: str | None = None,
    from_=None,
    market: str | None = None,
    api_key: str | None = None,
) -> Rows:
    """Filing-dated history for one ticker: a list of row dicts (Rows) that
    also carries the reply's attribution and licence notices.

    Row fields: m (metric), fy/fp (year label and period: FY for an annual
    row; for a quarterly row the CALENDAR year and quarter containing the
    period end), end (period end), filed (filing date — what as_of filters
    on), form, basis, v (value), u (unit).
    `as_of` and `from_` take a date or 'YYYY-MM-DD'. `as_of` returns only rows
    with filed <= as_of (filings dated on or before that day; how each market
    dates a filing: the methodology page). On a free or demo key, a company
    outside the full-history sample answers with its most recent reported
    fiscal year only: `.full_history` is False and a FreeTierDepthWarning says
    so.
    """
    out = _get(
        "/fundamentals",
        {
            "ticker": ticker,
            "as_of": _day(as_of, "as_of"),
            "metric": metric,
            "from": _day(from_, "from_"),
            "market": market,
        },
        api_key,
    )
    _warn_depth(out, ticker)
    return Rows(out.get("data", []), out)


def latest(ticker: str, *, as_of=None, api_key: str | None = None) -> Snapshot:
    """The as-of snapshot: latest value per metric with filed <= as_of, as a
    dict (Snapshot) that also carries the reply's attribution and licence.
    Each metric is its own latest value, so compare fy, fp and end before
    combining two of them."""
    out = _get("/fundamentals", {"ticker": ticker, "as_of": _day(as_of, "as_of"), "view": "latest"}, api_key)
    _warn_depth(out, ticker)
    return Snapshot(out.get("data", {}), out)


def coverage(api_key: str | None = None) -> dict:
    """The markets with their current counts and dates, the metrics, and the
    companies the demo key reads (`free_tier`)."""
    return _get("/fundamentals", {}, api_key)


def attribution(markets=None, *, date=None) -> str:
    """ATTRIBUTION.txt: every market's source notice (or only `markets`, e.g.
    ["TW", "FR"]), dated with each market's data date. Save it beside any file
    of the data you keep."""
    params = {}
    if markets:
        params["markets"] = ",".join(m.upper() for m in ([markets] if isinstance(markets, str) else markets))
    if date is not None:
        params["date"] = _day(date, "date")
    with _request("/fundamentals/attribution", params, None) as r:
        return r.read().decode("utf-8")


def dictionary(api_key: str | None = None) -> dict:
    """The detailed line items' data dictionary (trade_receivables, inventories,
    trade_payables, ppe, current_assets, current_liabilities, retained_earnings,
    capex, ...): each metric's definition, per market whether it is read and
    what the local line includes, the markets whose data carries it, and the figures
    calculated from them. Definitions follow each market's accounting rules;
    read them before comparing markets.
    """
    return _get("/fundamentals/dictionary", {}, api_key)


def to_df(rows):
    """Convert rows to a pandas DataFrame (pandas required only here).

    Rows from fundamentals() keep their source notice: a source_attribution
    column per row (keyed by the row's market, as the API's CSV does), and the
    reply's attribution, licence and company in df.attrs."""
    import pandas as pd  # local import: the package itself stays zero-dep

    df = pd.DataFrame(list(rows))
    notices = getattr(rows, "attribution", None) or {}
    if notices and len(df) and "mkt" in df.columns:
        df["source_attribution"] = df["mkt"].map(lambda m: notices.get(m, ""))
    for k in ("attribution", "licence", "company", "as_of", "full_history", "history_depth"):
        v = getattr(rows, k, None)
        if v is not None:
            df.attrs[k] = v
    return df
