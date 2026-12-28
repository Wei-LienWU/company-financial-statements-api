# Company accounts from JavaScript

Company accounts from official registers and regulators in 14 markets, private companies included, from JavaScript: revenue, profit, equity, assets and more, each figure with its period end, filing date and source. No dependencies: copy [`index.js`](index.js) into your project, and [`ai-sdk.js`](ai-sdk.js) for the AI SDK.

```js
import { client } from "./index.js";

const api = client();                                   // the key demo: sample companies
const [company] = await api.find("solvay", { market: "BE" });
const { data, attribution } = await api.latest(company.ticker);
console.log(company.name, data.equity.value, data.equity.unit, data.equity.end, data.equity.filed);
// SOLVAY 1628871282.96 EUR 2025-12-31 2026-05-26
```

| Call | Returns |
|---|---|
| `find(name, { market })` | IDs for a name, a stock symbol or a registration number. No key needed |
| `latest(id, { lines, asOf })` | the latest filed value of each line |
| `history(id, { lines, asOf, from })` | one row for each figure and year |

`asOf: "2022-01-01"` leaves out everything filed after that day. A refusal throws `TradingAgentDataError` with `status`, `code` and a message that says what to do.

## Tools for the AI SDK

```js
import { generateText, isStepCount } from "ai";
import { companyAccounts } from "./ai-sdk.js";

const { text } = await generateText({
  model: "anthropic/claude-sonnet-5.6",
  tools: companyAccounts(),
  stopWhen: isStepCount(5),
  prompt: "How much revenue did Kia Sales Slovakia file for its latest year?",
});
```

`companyAccounts()` gives the model three tools: `findCompany`, `latestAccounts` and `accountsHistory`. They need `ai` and `zod`.

## Key

`client({ apiKey })` or the environment variable `TRADING_AGENT_API_KEY`. Without one, the key `demo` reads the sample companies. Your own key reads every company: https://www.tradingagentapp.com/account/api-keys

Keep the notice in `attribution` beside the figures you show. [Developer guide](https://www.tradingagentapp.com/developers) · [Licences](https://www.tradingagentapp.com/licences) · MIT for this code. Factual filing data, not investment advice.
