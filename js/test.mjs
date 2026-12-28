// node test.mjs   (needs ai and zod). Calls the API with the public key demo.
import assert from "node:assert/strict";
import { generateText, isStepCount } from "ai";
import { MockLanguageModelV4 } from "ai/test";
import { client, TradingAgentDataError } from "./index.js";
import { companyAccounts } from "./ai-sdk.js";

const api = client({ apiKey: "demo" });
assert.equal((await api.find("kia sales slovakia", { market: "SK" }))[0].ticker, "35942894.SK");
const latest = await api.latest("0403091220.BE", { lines: ["revenue", "equity"] });
assert.deepEqual(Object.keys(latest.data).sort(), ["equity", "revenue"]);
assert.ok(latest.attribution.BE && latest.data.equity.filed);
const past = await api.history("AAPL", { lines: "revenue", asOf: "2022-01-01" });
assert.ok(past.data.length && past.data.every((row) => row.m === "revenue" && row.filed <= "2022-01-01"));
await assert.rejects(api.latest("0403170701.BE"), (e) => e instanceof TradingAgentDataError && e.status === 403 && e.code === "demo_key_showcase_only");

const tools = companyAccounts({ apiKey: "demo" });
const run = (name, input) => tools[name].execute(input, { toolCallId: "t", messages: [], context: {} });
assert.equal((await run("findCompany", { name: "solvay", market: "BE" }))[0].ticker, "0403091220.BE");
assert.ok((await run("accountsHistory", { id: "10234957.EE", lines: ["revenue"] })).rows.length > 3);
assert.equal((await run("latestAccounts", { id: "0403170701.BE" })).error, "demo_key_showcase_only");

// One tool loop with the AI SDK's own mock model: the reply reaches the model.
const usage = { inputTokens: { total: 1 }, outputTokens: { total: 1 } };
const parts = [
  { finishReason: { unified: "tool-calls" }, content: [{ type: "tool-call", toolCallId: "1", toolName: "latestAccounts", input: '{"id":"35942894.SK"}' }] },
  { finishReason: { unified: "stop" }, content: [{ type: "text", text: "done" }] },
];
const prompts = [];
const model = new MockLanguageModelV4({
  doGenerate: async ({ prompt }) => (prompts.push(prompt), { usage, warnings: [], ...parts[prompts.length - 1] }),
});
await generateText({ model, tools, stopWhen: isStepCount(3), prompt: "x" });
assert.ok(JSON.stringify(prompts[1]).includes("Kia Sales Slovakia"));
console.log("the client and the three tools work");
