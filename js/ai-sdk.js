// The same calls as tools for the AI SDK (npm install ai zod).
import { tool } from "ai";
import { z } from "zod";
import { client } from "./index.js";

const MARKETS = ["US", "JP", "KR", "TW", "BE", "DK", "SE", "EE", "SK", "LV", "FR", "UZ", "NZC", "AU"];

// A refusal goes back to the model as text: its message says what to do next.
const answer = async (work) => {
  try {
    return await work();
  } catch (error) {
    return { error: error.code ?? "failed", message: error.message };
  }
};

/** Three tools: findCompany, latestAccounts, accountsHistory. */
export function companyAccounts(options = {}) {
  const api = client(options);
  return {
    findCompany: tool({
      description: "Find a company's ID from its name, stock symbol or registration number. Call this first unless the ID is known.",
      inputSchema: z.object({
        name: z.string().describe("company name, stock symbol or registration number"),
        market: z.enum(MARKETS).optional().describe("country code, if known"),
      }),
      execute: ({ name, market }) => answer(() => api.find(name, { market })),
    }),
    latestAccounts: tool({
      description:
        "Latest filed accounts of one company, private companies included: revenue, profit, assets, equity and more, each with currency, period end and date. State the period and the source with every figure.",
      inputSchema: z.object({ id: z.string().describe("the ID from findCompany, for example 0403091220.BE") }),
      execute: ({ id }) =>
        answer(async () => {
          const r = await api.latest(id);
          return { company: r.company?.name, figures: r.data, source: r.attribution };
        }),
    }),
    accountsHistory: tool({
      description:
        "Several years of chosen lines from a company's filed accounts. With asOf, only what had been filed by that day. In each row m is the line, v the value, u the unit, fy the year, end the period end, filed the date it counts as on file.",
      inputSchema: z.object({
        id: z.string().describe("the ID from findCompany"),
        lines: z.array(z.string()).describe("for example revenue, operating_income, net_income, assets, equity"),
        asOf: z.string().regex(/^\d{4}-\d{2}-\d{2}$/).optional().describe("YYYY-MM-DD"),
      }),
      execute: ({ id, lines, asOf }) =>
        answer(async () => {
          const r = await api.history(id, { lines, asOf });
          return { company: r.company?.name, rows: r.data, source: r.attribution };
        }),
    }),
  };
}
