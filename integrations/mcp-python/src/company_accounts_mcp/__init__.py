"""Company accounts MCP server for local (stdio) clients.

Connects an MCP client that starts local programs, such as Claude Desktop or
Cursor, to the Trading Agent Data server at https://www.tradingagentapp.com/api/mcp.
Messages pass through unchanged; nothing is stored. Standard library only.
"""

import json
import os
import sys
import threading
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

__version__ = "0.1.0"
URL = "https://www.tradingagentapp.com/api/mcp"
TIMEOUT = 120


def events(stream):
    """The data of each server-sent event."""
    data = []
    for raw in stream:
        line = raw.decode("utf-8").rstrip("\r\n")
        if line.startswith("data:"):
            data.append(line[5:].lstrip(" "))
        elif not line and data:
            yield "\n".join(data)
            data = []
    if data:
        yield "\n".join(data)


class Bridge:
    def __init__(self, key="", url=URL):
        self.url = url
        self.key = key
        self.session = ""
        self.version = ""

    def headers(self, message):
        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            "User-Agent": "company-accounts-mcp/" + __version__,
        }
        if self.key:
            headers["Authorization"] = "Bearer " + self.key
        if self.session:
            headers["Mcp-Session-Id"] = self.session
        params = message.get("params") or {}
        version = (params.get("_meta") or {}).get("io.modelcontextprotocol/protocolVersion")
        if version:  # clients of the 2026 protocol name it in every request
            headers["Mcp-Method"] = message["method"]
            name = params.get("name") or params.get("uri")
            if name and name.isascii():
                headers["Mcp-Name"] = name
        if version or self.version:
            headers["MCP-Protocol-Version"] = version or self.version
        return headers

    def send(self, message):
        """The server's replies to one message."""
        body = json.dumps(message, ensure_ascii=False).encode("utf-8")
        request = urllib.request.Request(self.url, data=body, headers=self.headers(message), method="POST")
        asked = message.get("id") is not None and "method" in message
        try:
            with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
                self.session = response.headers.get("Mcp-Session-Id") or self.session
                kind = response.headers.get("Content-Type", "")
                if kind.startswith("text/event-stream"):
                    replies = (json.loads(data) for data in events(response))
                else:
                    text = response.read()
                    replies = [json.loads(text)] if text.strip() else []
                for reply in replies:
                    if message.get("method") == "initialize" and "result" in reply:
                        self.version = reply["result"].get("protocolVersion", "")
                    yield reply
        except urllib.error.HTTPError as error:
            text = error.read().decode("utf-8", "replace")
            try:
                reply = json.loads(text)
            except ValueError:
                reply = None
            if not asked:
                return
            if isinstance(reply, dict) and reply.get("jsonrpc") and "error" in reply:
                yield {**reply, "id": message["id"]}
            else:
                yield failure(message, "HTTP %d: %s" % (error.code, text[:300]))
        except (OSError, ValueError) as error:
            if asked:
                yield failure(message, "The server could not be reached: %s" % error)


def failure(message, text):
    return {"jsonrpc": "2.0", "id": message["id"], "error": {"code": -32000, "message": text}}


def serve(stdin, stdout, bridge):
    lock = threading.Lock()

    def answer(message):
        for reply in bridge.send(message):
            line = json.dumps(reply, ensure_ascii=False).encode("utf-8") + b"\n"
            with lock:
                stdout.write(line)
                stdout.flush()

    with ThreadPoolExecutor(8) as pool:
        for raw in stdin:
            if not raw.strip():
                continue
            try:
                message = json.loads(raw.decode("utf-8"))
            except ValueError:
                continue
            if message.get("method") == "initialize" or message.get("id") is None:
                answer(message)  # in order: the session starts here
            else:
                pool.submit(answer, message)


def main():
    if "--version" in sys.argv[1:]:
        print(__version__)
        return
    serve(sys.stdin.buffer, sys.stdout.buffer, Bridge(os.environ.get("TRADINGAGENT_API_KEY", "").strip()))
