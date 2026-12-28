// Company accounts from official filings. Guide: https://www.tradingagentapp.com/developers
const SITE = "https://www.tradingagentapp.com";

export class TradingAgentDataError extends Error {
  constructor(status, body) {
    super(body?.message ?? `HTTP ${status}`);
    this.name = "TradingAgentDataError";
    this.status = status;
    this.code = body?.error;
  }
}

async function get(path, params, apiKey) {
  const url = new URL(path, SITE);
  for (const [name, value] of Object.entries(params)) if (value) url.searchParams.set(name, value);
  const reply = await fetch(url, { headers: apiKey ? { Authorization: `Bearer ${apiKey}` } : {} });
  const body = await reply.json().catch(() => null);
  if (!reply.ok) throw new TradingAgentDataError(reply.status, body);
  return body;
}

const lineList = (lines) => (Array.isArray(lines) ? lines.join(",") : lines);

/** The key `demo` reads the sample companies; your own key reads every company. */
export function client({ apiKey = globalThis.process?.env?.TRADING_AGENT_API_KEY || "demo" } = {}) {
  return {
    /** Companies whose name, symbol or registration number matches. */
    find: async (name, { market } = {}) => (await get("/api/search", { q: name, market })).results,
    /** The latest filed value of each line of one company. */
    latest: (id, { lines, asOf } = {}) => get("/api/v1/fundamentals", { ticker: id, view: "latest", metric: lineList(lines), as_of: asOf }, apiKey),
    /** One row for each figure and year; with asOf, only what was on file that day. */
    history: (id, { lines, asOf, from } = {}) => get("/api/v1/fundamentals", { ticker: id, view: "history", metric: lineList(lines), as_of: asOf, from }, apiKey),
  };
}
