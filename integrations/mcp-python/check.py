"""Start the package as a client would and look at what it answers (standard library only).

    python integrations/mcp-python/check.py
"""

import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "src"))
from company_accounts_mcp import Bridge  # noqa: E402


def talk(lines, **env):
    env = {**os.environ, "PYTHONPATH": os.path.join(HERE, "src"), "TRADINGAGENT_API_KEY": "", **env}
    run = subprocess.run([sys.executable, "-m", "company_accounts_mcp"], input=b"".join(lines), stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env, timeout=120)
    assert run.returncode == 0 and not run.stderr, run.stderr.decode("utf-8", "replace")
    return {r["id"]: r for r in map(json.loads, run.stdout.decode("utf-8").splitlines())}


def call(number, method, **params):
    return json.dumps({"jsonrpc": "2.0", "id": number, "method": method, "params": params}).encode() + b"\n"


hello = [
    call(1, "initialize", protocolVersion="2025-11-25", capabilities={}, clientInfo={"name": "check", "version": "0"}),
    b'{"jsonrpc":"2.0","method":"notifications/initialized"}\n',
]
out = talk(hello + [
    b"not json\n\n",
    call(2, "tools/list"),
    call(3, "tools/call", name="get_latest_fundamentals", arguments={"ticker": "0403091220.BE"}),
    call(4, "tools/call", name="search_companies", arguments={"query": "Česká", "market": "SK"}),
    call(5, "no/such/method"),
])
assert set(out) == {1, 2, 3, 4, 5}, sorted(out)
names = {t["name"] for t in out[2]["result"]["tools"]}
assert {"search_companies", "get_latest_fundamentals", "compare_companies"} <= names, names
text = out[3]["result"]["content"][0]["text"]
assert "SOLVAY" in text and "National Bank of Belgium" in text, text[:300]
assert "error" in out[5]

refused = talk(hello + [call(2, "tools/call", name="get_latest_fundamentals", arguments={"ticker": "AAPL"})], TRADINGAGENT_API_KEY="ta_live_wrong")[2]
assert "error" in refused or refused["result"].get("isError"), json.dumps(refused)[:300]
assert "key" in json.dumps(refused).lower(), json.dumps(refused)[:300]

offline = list(Bridge(url="http://127.0.0.1:9/").send({"jsonrpc": "2.0", "id": 7, "method": "ping"}))
assert offline[0]["id"] == 7 and "could not be reached" in offline[0]["error"]["message"], offline
print("ok: %d tools; Solvay's accounts with their source; a wrong key and no connection give a clear error" % len(names))
