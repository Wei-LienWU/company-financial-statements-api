// Runs example-workflow.json in a real n8n with the key `demo`:
//   node check-example.mjs <path of the n8n command>
// The package must be installed in ~/.n8n/nodes first (see .github/workflows/n8n-node.yml).
import { execFileSync } from "node:child_process";
import { mkdtempSync, readFileSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import assert from "node:assert/strict";

const n8n = process.argv[2] ?? "n8n";
const dir = mkdtempSync(join(tmpdir(), "n8n-"));
const run = (...args) => {
  try {
    return execFileSync(n8n, args, { encoding: "utf8", maxBuffer: 1 << 26, stdio: ["ignore", "pipe", "inherit"] });
  } catch (error) {
    throw new Error(`n8n ${args[0]} failed:\n${String(error.stdout).slice(-1500)}`);
  }
};

const workflow = JSON.parse(readFileSync(new URL("example-workflow.json", import.meta.url), "utf8"));
writeFileSync(join(dir, "w.json"), JSON.stringify([{ ...workflow, id: "tradingAgentExample", active: false }]));
writeFileSync(join(dir, "c.json"), JSON.stringify([{ id: "tradingAgentDemo", name: "Trading Agent Data API", type: "tradingAgentDataApi", data: { apiKey: "demo" } }]));
run("import:credentials", `--input=${join(dir, "c.json")}`);
run("import:workflow", `--input=${join(dir, "w.json")}`);
const out = run("execute", "--id=tradingAgentExample", "--rawOutput");
const { data } = JSON.parse(out.slice(out.indexOf("{")));
assert.equal(data.resultData.error, undefined);
const items = (name) => data.resultData.runData[name][0].data.main[0].map((i) => i.json);

const found = items("Find the company");
assert.equal(found.length, 1);
assert.equal(found[0].ticker, "0403091220.BE");
const latest = items("Latest accounts")[0];
assert.equal(latest.company.name, "SOLVAY");
assert.ok(latest.data.equity.value > 0);
assert.match(latest.attribution.BE, /National Bank of Belgium/);
const years = items("Several years");
assert.deepEqual([...new Set(years.map((r) => r.line))].sort(), ["equity", "net_income", "revenue"]);
assert.ok(years.length >= 24 && years.every((r) => r.company === "SOLVAY" && r.unit === "EUR" && r.period_end && r.filed && r.source));
const then = items("On file at the end of 2022");
assert.ok(then.length > 0 && then.every((r) => r.line === "equity" && r.filed <= "2022-12-31"));
console.log(`ok: 1 company, ${years.length} figures over ${new Set(years.map((r) => r.year)).size} years, ${then.length} on file at the end of 2022`);
