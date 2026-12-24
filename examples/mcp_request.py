"""One request to the MCP server over plain HTTP, with the standard library.

The server is https://www.tradingagentapp.com/api/mcp. AI assistants call it
for you; this shows that a script can too. No key: it answers for every
company in the 14 markets with the most recent fiscal year the company
reported.

    python examples/mcp_request.py 203366731.UZ
"""

import json
import sys
import urllib.request

URL = "https://www.tradingagentapp.com/api/mcp"


def call_tool(name, **arguments):
    """Call one tool and return its reply as a dict."""
    message = {"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": name, "arguments": arguments}}
    request = urllib.request.Request(
        URL,
        data=json.dumps(message).encode("utf-8"),
        headers={"Content-Type": "application/json", "Accept": "application/json, text/event-stream"},
    )
    with urllib.request.urlopen(request, timeout=60) as response:
        body = response.read().decode("utf-8")
    line = next(part for part in body.splitlines() if part.startswith("data: "))
    message = json.loads(line[len("data: "):])
    if "error" in message:
        raise RuntimeError(message["error"])
    return json.loads(message["result"]["content"][0]["text"])


if __name__ == "__main__":
    ticker = sys.argv[1] if len(sys.argv) > 1 else "203366731.UZ"
    reply = call_tool("get_latest_fundamentals", ticker=ticker)
    print(reply["company"]["name"])
    for field, f in reply["data"].items():
        print(f"{field:28} {f['value']:>24,} {f['unit'] or ''}  period to {f['end']}, dated {f['filed']}")
    for notice in reply["attribution"].values():
        print(notice)
