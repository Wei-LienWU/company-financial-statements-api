// Starts n8n, installs the node from npm as the page "Community nodes" does, and tests the credential:
//   node check-install.mjs <path of the n8n command>
import { spawn } from "node:child_process";
import { randomBytes } from "node:crypto";
import assert from "node:assert/strict";

const name = "n8n-nodes-trading-agent-data";
const server = spawn(process.argv[2] ?? "n8n", [], { stdio: ["ignore", "inherit", "inherit"] });
const closed = new Promise((done) => server.once("exit", done));
let cookie = "";
const call = async (method, path, body, seconds = 180) => {
  const response = await fetch(`http://127.0.0.1:5678${path}`, {
    method,
    headers: { "content-type": "application/json", cookie },
    body: body && JSON.stringify(body),
    signal: AbortSignal.timeout(seconds * 1000),
  });
  const set = response.headers.getSetCookie();
  if (set.length) cookie = set.map((c) => c.split(";")[0]).join("; ");
  const text = await response.text();
  assert.ok(response.ok, `${method} ${path}: ${response.status} ${text.slice(0, 500)}`);
  return JSON.parse(text);
};
const ready = async () => {
  for (let i = 0; i < 120; i++) {
    const settings = await call("GET", "/rest/settings", undefined, 5).catch(() => null);
    if (settings?.data) return;
    await new Promise((done) => setTimeout(done, 1000));
  }
  throw new Error("n8n did not start");
};

try {
  await ready();
  console.log("n8n is up");
  // A throwaway owner for this one run.
  await call("POST", "/rest/owner/setup", { email: "owner@example.com", firstName: "Test", lastName: "Owner", password: `A1${randomBytes(12).toString("hex")}` });
  const { data: installed } = await call("POST", "/rest/community-packages", { name });
  assert.equal(installed.packageName, name);
  console.log(`installed: ${name} ${installed.installedVersion}`);
  const types = (await call("GET", "/types/nodes.json")).map((node) => node.name).filter((node) => node.startsWith(name));
  assert.deepEqual([...new Set(types)].sort(), [`${name}.tradingAgentData`, `${name}.tradingAgentDataTool`]);
  const { data: test } = await call("POST", "/rest/credentials/test", {
    credentials: { id: "", name: "Trading Agent Data API", type: "tradingAgentDataApi", data: { apiKey: "demo" } },
  });
  assert.equal(test.status, "OK", test.message);
  console.log(`ok: ${name} ${installed.installedVersion} installed from npm, as a node and as a tool; credential test: ${test.message}`);
} finally {
  server.kill("SIGTERM");
  const killed = setTimeout(() => server.kill("SIGKILL"), 60_000);
  await closed;
  clearTimeout(killed);
}
