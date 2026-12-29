// Lets n8n's AI Agent use the node as its tool:
//   node check-agent.mjs <path of the n8n command>
// A small server on this machine stands in for the language model, so that no model key is needed.
// It asks for the tool once, with a company ID, and then ends the conversation.
import { execFile } from "node:child_process";
import { mkdtempSync, writeFileSync } from "node:fs";
import { createServer } from "node:http";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { promisify } from "node:util";
import assert from "node:assert/strict";

const n8n = process.argv[2] ?? "n8n";
const dir = mkdtempSync(join(tmpdir(), "n8n-"));
const run = async (...args) => {
  try {
    return (await promisify(execFile)(n8n, args, { maxBuffer: 1 << 26 })).stdout;
  } catch (error) {
    throw new Error(`n8n ${args[0]} failed:\n${String(error.stdout).slice(-1500)}${String(error.stderr).slice(-1500)}`);
  }
};

const asked = [];
const model = createServer(async (request, response) => {
  let text = "";
  for await (const part of request) text += part;
  const body = JSON.parse(text);
  asked.push(body);
  const answered = body.messages.at(-1).role === "tool";
  const message = answered
    ? { role: "assistant", content: "Done." }
    : { role: "assistant", content: null, tool_calls: [{ id: "call_1", type: "function", function: { name: body.tools[0].function.name, arguments: '{"Company_ID":"0403091220.BE"}' } }] };
  const reply = {
    id: "1", object: "chat.completion", created: 0, model: body.model,
    choices: [{ index: 0, message, finish_reason: answered ? "stop" : "tool_calls" }],
    usage: { prompt_tokens: 1, completion_tokens: 1, total_tokens: 2 },
  };
  response.writeHead(200, { "content-type": "application/json" }).end(JSON.stringify(reply));
});
await new Promise((done) => model.listen(0, "127.0.0.1", done));

const node = (name, type, typeVersion, parameters, credentials) => ({ id: name, name, type, typeVersion, parameters, position: [0, 0], ...(credentials && { credentials }) });
const workflow = {
  id: "tradingAgentTool", name: "The node as a tool", active: false, settings: { executionOrder: "v1" },
  nodes: [
    node("Start", "n8n-nodes-base.manualTrigger", 1, {}),
    node("AI Agent", "@n8n/n8n-nodes-langchain.agent", 3, { promptType: "define", text: "What is the equity of Solvay?", options: {} }),
    node("Model", "@n8n/n8n-nodes-langchain.lmChatOpenAi", 1.2, { model: { __rl: true, mode: "id", value: "stand-in" }, options: {} }, { openAiApi: { id: "standInModel", name: "Stand-in model" } }),
    node("Trading Agent Data", "n8n-nodes-trading-agent-data.tradingAgentDataTool", 1, {
      resource: "company", operation: "getLatest", companyId: "={{ $fromAI('Company_ID', ``, 'string') }}", additionalFields: { lines: "equity" },
    }, { tradingAgentDataApi: { id: "tradingAgentDemo", name: "Trading Agent Data API" } }),
  ],
  connections: {
    Start: { main: [[{ node: "AI Agent", type: "main", index: 0 }]] },
    Model: { ai_languageModel: [[{ node: "AI Agent", type: "ai_languageModel", index: 0 }]] },
    "Trading Agent Data": { ai_tool: [[{ node: "AI Agent", type: "ai_tool", index: 0 }]] },
  },
};
const credentials = [
  { id: "tradingAgentDemo", name: "Trading Agent Data API", type: "tradingAgentDataApi", data: { apiKey: "demo" } },
  { id: "standInModel", name: "Stand-in model", type: "openAiApi", data: { apiKey: "none", url: `http://127.0.0.1:${model.address().port}/v1` } },
];
writeFileSync(join(dir, "w.json"), JSON.stringify([workflow]));
writeFileSync(join(dir, "c.json"), JSON.stringify(credentials));

try {
  await run("import:credentials", `--input=${join(dir, "c.json")}`);
  await run("import:workflow", `--input=${join(dir, "w.json")}`);
  const out = await run("execute", "--id=tradingAgentTool", "--rawOutput");
  const { data } = JSON.parse(out.slice(out.indexOf("{")));
  assert.equal(data.resultData.error, undefined);
  assert.equal(data.resultData.runData["AI Agent"][0].data.main[0][0].json.output, "Done.");
} finally {
  model.close();
}
assert.equal(asked.length, 2);
assert.deepEqual(Object.keys(asked[0].tools[0].function.parameters.properties), ["Company_ID"]);
const answer = JSON.stringify(asked[1].messages.at(-1).content);
assert.match(answer, /SOLVAY/);
assert.match(answer, /equity/);
assert.match(answer, /National Bank of Belgium/);
console.log(`ok: the agent called the tool ${asked[0].tools[0].function.name} and got the accounts of SOLVAY with their source`);
