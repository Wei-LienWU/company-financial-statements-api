"""Offline tests for pit_fundamentals: no network, the HTTP call is replaced.

    python -m pytest tests     (or: python tests/test_client.py)
"""

import datetime as dt
import os
import pickle
import sys
import warnings

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

import pit_fundamentals as pf  # noqa: E402

TW = "Source: TWSE OpenAPI (OGDL v1.0) / MOPS (not open data)"
FREE = {"name": "Trading Agent Data Free Licence", "url": "https://www.tradingagentapp.com/licences/free",
        "notice": "This is Free Data. Using it means you accept the Free Licence."}
HISTORY = {
    "ticker": "2303.TW", "as_of": "2026-10-21", "full_history": False,
    "history_depth": {"scope": "latest_fiscal_year_only", "note": "Free tier: only the most recent fiscal year.",
                      "evaluation_key": "https://www.tradingagentapp.com/fundamentals/evaluate"},
    "attribution": {"TW": TW}, "licence": FREE, "company": {"name": "UMC"},
    "data": [{"mkt": "TW", "t": "2303.TW", "m": "revenue", "fy": 2025, "fp": "FY", "end": "2025-12-31",
              "filed": "2026-03-31", "v": 1.0, "u": "TWD"}],
}
LATEST = {"ticker": "AAPL", "full_history": True, "attribution": {"US": "SEC EDGAR"}, "licence": FREE,
          "data": {"revenue": {"value": 1, "fy": 2026, "fp": "Q2", "end": "2026-06-27", "filed": "2026-07-31"}}}

calls = []


def fake(reply):
    def _get(path, params, api_key):
        calls.append(params)
        return reply
    return _get


def test_rows_keep_the_notices():
    pf._get = fake(HISTORY)
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        rows = pf.fundamentals("2303.TW")
    assert isinstance(rows, list) and len(rows) == 1
    assert rows.attribution == {"TW": TW}
    assert rows.licence["notice"].startswith("This is Free Data")
    assert rows.full_history is False
    assert any(issubclass(w.category, pf.FreeTierDepthWarning) for w in caught)
    # still a plain list to everything that expects one
    assert rows[0]["m"] == "revenue"
    assert pickle.loads(pickle.dumps(rows)).attribution == {"TW": TW}


def test_latest_keeps_the_notices_and_period():
    pf._get = fake(LATEST)
    snap = pf.latest("AAPL")
    assert isinstance(snap, dict)
    assert snap["revenue"]["fp"] == "Q2"
    assert snap.attribution == {"US": "SEC EDGAR"}
    assert snap.full_history is True


def test_dates_are_checked_and_dates_accepted():
    pf._get = fake(LATEST)
    calls.clear()
    pf.latest("AAPL", as_of=dt.date(2022, 1, 1))
    pf.latest("AAPL", as_of="2022-01-01")
    assert [c["as_of"] for c in calls] == ["2022-01-01", "2022-01-01"]
    for bad in ("2022/01/01", "2022-1-1", "20220101", "2022-13-45", "not-a-date"):
        try:
            pf.latest("AAPL", as_of=bad)
        except ValueError:
            continue
        raise AssertionError(f"{bad!r} was accepted")
    try:
        pf.fundamentals("AAPL", from_="01/01/2022")
    except ValueError:
        pass
    else:
        raise AssertionError("from_ was not checked")


def test_to_df_keeps_attribution_per_row():
    try:
        import pandas  # noqa: F401
    except ImportError:
        return
    pf._get = fake(HISTORY)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        df = pf.to_df(pf.fundamentals("2303.TW"))
    assert list(df["source_attribution"]) == [TW]
    assert df.attrs["licence"]["url"].endswith("/licences/free")


def test_search_needs_no_key_and_checks_its_input():
    seen = []

    def _open(req):
        import io
        seen.append(req)
        return io.BytesIO(b'{"results":[{"ticker":"E02144.JP","name":"x","market":"JP"}]}')

    real, pf._open = pf._open, _open
    try:
        assert pf.search(" Toyota ", market="jp") == [{"ticker": "E02144.JP", "name": "x", "market": "JP"}]
        assert seen[0].full_url == "https://www.tradingagentapp.com/api/search?q=Toyota&market=JP"
        assert not seen[0].has_header("Authorization")
        assert seen[0].get_header("User-agent") == f"pit-fundamentals/{pf.__version__}"
        for bad in ("", "  ", None):
            try:
                pf.search(bad)
            except ValueError:
                continue
            raise AssertionError(f"{bad!r} was accepted")
        assert len(seen) == 1
    finally:
        pf._open = real


def test_public_names_exist():
    for name in pf.__all__:
        assert hasattr(pf, name), name
    assert "search" in pf.__all__ and "dictionary" in pf.__all__


def test_version_matches_the_package():
    here = os.path.join(os.path.dirname(__file__), "..", "pyproject.toml")
    with open(here, encoding="utf-8") as f:
        assert f'version = "{pf.__version__}"' in f.read()


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok ", name)
