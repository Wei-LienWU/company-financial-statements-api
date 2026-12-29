# n8n-nodes-trading-agent-data

An n8n node for company accounts from official registers and regulators in 14 markets, private companies included: revenue, profit, equity, assets and more, each figure with its period end, date and source.

| Operation | What it returns |
|---|---|
| **Find** | company IDs for a name, a stock symbol or a registration number |
| **Get Latest Accounts** | the latest filed value of every line, or of the lines you name |
| **Get History** | one item for each figure and year; with *On File By*, only what had been filed by that day |

The node also works as a tool for the AI Agent node.

## Installation

On a self-hosted n8n: **Settings → Community nodes → Install**, enter `n8n-nodes-trading-agent-data` and confirm. n8n's own guide: [install community nodes](https://docs.n8n.io/integrations/community-nodes/installation/).

On n8n 3, first set the environment variable `N8N_UNVERIFIED_PACKAGES_ENABLED=true` on the server. n8n 3 needs it for packages installed from npm.

## Credentials

1. In n8n, create a credential of the type **Trading Agent Data API**.
2. Enter an API key. The key `demo` reads the sample companies, such as `0403091220.BE` (Solvay), `35942894.SK` (Kia Sales Slovakia) and `AAPL`.
3. Your own key reads every company: https://www.tradingagentapp.com/account/api-keys

## Use

1. Add the **Trading Agent Data** node and choose the credential.
2. **Find** a company by name, stock symbol or registration number. It returns the company ID.
3. Pass the ID to **Get Latest Accounts** or **Get History**. Under *Additional Fields*, *Lines* keeps the lines you name, such as `revenue,net_income,total_equity`.

[example-workflow.json](https://github.com/Wei-LienWU/company-financial-statements-api/blob/main/integrations/n8n/node/example-workflow.json) does these steps for a Belgian company: find it, read the latest accounts, read several years, and read what was on file at the end of 2022. Copy the file, paste it on the n8n canvas and choose your credential.

## IDs

The registration number with the country's ending (`0403091220.BE`), or a US stock symbol. The full list by country is in the [developer guide](https://www.tradingagentapp.com/developers).

## Without this node

[A workflow](https://github.com/Wei-LienWU/company-financial-statements-api/tree/main/integrations/n8n) that does the same with n8n's own HTTP Request node.

Keep the source notice beside the figures you show. The code is MIT; the data comes under the [Trading Agent Data licences](https://www.tradingagentapp.com/licences). Filing data, not investment advice. Operated by WU Capital Limited, New Zealand.
