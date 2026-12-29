# n8n-nodes-trading-agent-data

An n8n node for company accounts from official registers and regulators in 14 markets, private companies included: revenue, profit, equity, assets and more, each figure with its period end, date and source.

[Installation](#installation) · [Credentials](#credentials) · [Operations](#operations) · [Example](#example-the-accounts-of-solvay) · [Use with the AI Agent node](#use-with-the-ai-agent-node) · [Company IDs](#company-ids) · [Compatibility](#compatibility) · [Resources](#resources) · [Version history](#version-history)

## Installation

On a self-hosted n8n, signed in as an owner or admin:

1. Open **Settings** (in newer versions **Instance settings**) and choose **Community nodes**.
2. Select **Install**.
3. In **Enter npm package name**, enter `n8n-nodes-trading-agent-data`.
4. Tick **I understand the risks of installing unverified code from a public source**, then select **Install**.
5. Open a workflow, choose **+** and search for **Trading Agent Data**.

If n8n 3 refuses a package from npm, set the environment variable `N8N_UNVERIFIED_PACKAGES_ENABLED=true` on the server and restart it. n8n's own guide: [install community nodes](https://docs.n8n.io/integrations/community-nodes/installation/gui-install/).

## Credentials

**Get a key.** To try the node, use the key `demo`: it reads the sample companies, such as `0403091220.BE` (Solvay), `35942894.SK` (Kia Sales Slovakia) and `AAPL` (Apple). For every company, sign in at https://www.tradingagentapp.com/account/api-keys, create a key and copy it. It starts with `ta_live_`. An account key reads the latest financial year of every company; earlier years and *On File By* for every company come with a [data licence](https://www.tradingagentapp.com/fundamentals).

**Paste it in n8n.**

1. In the Trading Agent Data node, open **Credential to connect with** and choose **Create new credential**. The credential type is **Trading Agent Data API**.
2. Paste the key in the field **API Key**. The field starts with `demo`.
3. Choose **Save**. n8n tests the key and shows **Connection tested successfully**.

## Operations

| Operation | What it returns |
|---|---|
| **Find** | company IDs for a name, a stock symbol or a registration number |
| **Get Latest Accounts** | the latest filed value of every line, or of the lines you name |
| **Get History** | one item for each figure and year; with *On File By*, only what had been filed by that day |

Under **Additional Fields**:

- **Country Code** (Find) keeps one country, such as `BE`, `DK`, `JP` or `US`.
- **Lines** (Get Latest Accounts, Get History) keeps the lines you name, separated by commas, such as `revenue,net_income,equity`.
- **On File By** (Get Latest Accounts, Get History) keeps figures filed on or before a day, such as `2022-12-31`.

## Example: the accounts of Solvay

This runs with the key `demo`.

**1. Find the company.** Add a Trading Agent Data node.

| Field | Value |
|---|---|
| Operation | Find |
| Name or Number | `Solvay` |
| Additional Fields → Country Code | `BE` |

Each match is one item. The first three:

```json
[
  { "ticker": "0403091220.BE", "name": "SOLVAY", "market": "BE" },
  { "ticker": "0408249541.BE", "name": "SOLVAY CHIMIE", "market": "BE" },
  { "ticker": "0409448777.BE", "name": "SOLVAY SCHOOLS ALUMNI", "market": "BE" }
]
```

`ticker` is the company ID that the other operations take.

**2. Get the latest accounts.** Add a second Trading Agent Data node.

| Field | Value |
|---|---|
| Operation | Get Latest Accounts |
| Company ID | `0403091220.BE` |
| Additional Fields → Lines | `revenue,net_income,equity` |

It returns one item. Its main parts:

```json
{
  "ticker": "0403091220.BE",
  "company": { "name": "SOLVAY", "market": "BE", "basis": "solo" },
  "data": {
    "revenue": { "value": 72242404.23, "unit": "EUR", "fy": 2025, "end": "2025-12-31", "filed": "2026-05-26", "basis": "solo" },
    "net_income": { "value": 59125942.21, "unit": "EUR", "fy": 2025, "end": "2025-12-31", "filed": "2026-05-26", "basis": "solo" },
    "equity": { "value": 1628871282.96, "unit": "EUR", "fy": 2025, "end": "2025-12-31", "filed": "2026-05-26", "basis": "solo" }
  },
  "attribution": {
    "BE": "Source: National Bank of Belgium, Central Balance Sheet Office (Balanscentrale) …"
  }
}
```

In the next node, `{{ $json.data.equity.value }}` gives the equity. `solo` means the accounts of the company itself, without its subsidiaries.

**3. Get several years.** Change the operation to **Get History**. It returns one item for each figure and year:

```json
{
  "company": "SOLVAY",
  "id": "0403091220.BE",
  "line": "net_income",
  "value": 227027188.5,
  "unit": "EUR",
  "year": 2024,
  "period": "FY",
  "period_end": "2024-12-31",
  "filed": "2025-05-16",
  "form": "m02-f",
  "basis": "solo",
  "source": "Source: National Bank of Belgium, Central Balance Sheet Office (Balanscentrale) …"
}
```

**The whole workflow, ready to paste:** open [example-workflow.json](https://github.com/Wei-LienWU/company-financial-statements-api/blob/main/integrations/n8n/node/example-workflow.json), copy the file, paste it on the n8n canvas and choose your credential. It finds the company, reads the latest accounts, reads several years, and reads what was on file at the end of 2022.

To run it for a list, put a node with one item for each company in front, such as Google Sheets, and set **Company ID** to `{{ $json.id }}`, or the name of your column.

## Use with the AI Agent node

Connect the node to the **Tool** input of the AI Agent node. Choose the operation, then select the star button (**Let the model define this parameter**) at the end of the field **Company ID** or **Name or Number**.

## Company IDs

The registration number with the country's ending (`0403091220.BE`), or a US stock symbol (`AAPL`). **Find** gives the ID for a name. The full list by country is in the [developer guide](https://www.tradingagentapp.com/developers).

## Compatibility

Tested with n8n 2.50 and n8n 3.7 ([test](https://github.com/Wei-LienWU/company-financial-statements-api/blob/main/.github/workflows/n8n-node.yml)).

## Resources

- [Developer guide](https://www.tradingagentapp.com/developers): every line, market and error
- [n8n community nodes](https://docs.n8n.io/integrations/community-nodes/installation/gui-install/)
- [The same without this node](https://github.com/Wei-LienWU/company-financial-statements-api/tree/main/integrations/n8n), with n8n's own HTTP Request node
- Questions: contact@tradingagentapp.com

## Version history

- **0.1.2** README: installation, credential set-up and a worked example. The code is unchanged.
- **0.1.1** First version published from GitHub Actions with provenance.

## Licence

The code is MIT. The data comes under the [Trading Agent Data licences](https://www.tradingagentapp.com/licences): keep the source notice beside the figures you show. Filing data, not investment advice. Operated by WU Capital Limited, New Zealand.
