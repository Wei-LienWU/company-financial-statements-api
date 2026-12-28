# n8n-nodes-trading-agent-data

An n8n node for company accounts from official registers and regulators in 14 markets, private companies included: revenue, profit, equity, assets and more, each figure with its period end, filing date and source.

| Operation | What it returns |
|---|---|
| **Find** | company IDs for a name, a stock symbol or a registration number |
| **Get Latest Accounts** | the latest filed value of every line, or of the lines you name |
| **Get History** | one item for each figure and year; with *On File By*, only what had been filed by that day |

The node also works as a tool for the AI Agent node.

## Credentials

The API key `demo` reads the sample companies, such as `0403091220.BE` (Solvay), `35942894.SK` (Kia Sales Slovakia) and `AAPL`. Your own key reads every company: https://www.tradingagentapp.com/account/api-keys

## IDs

The registration number with the country's ending (`0403091220.BE`), or a US stock symbol. The full list by country is in the [developer guide](https://www.tradingagentapp.com/developers).

## Without this node

[A workflow](https://github.com/Wei-LienWU/company-financial-statements-api/tree/main/integrations/n8n) that does the same with n8n's own HTTP Request node.

Keep the source notice beside the figures you show. The code is MIT; the data comes under the [Trading Agent Data licences](https://www.tradingagentapp.com/licences). Filing data, not investment advice. Operated by WU Capital Limited, New Zealand.
