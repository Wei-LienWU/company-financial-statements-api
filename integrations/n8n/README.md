# Company accounts in n8n

[`company-accounts-workflow.json`](company-accounts-workflow.json) reads the latest filed accounts of each company in a list and gives one row per company: name, period end, filing date, revenue, net income, equity, assets, equity ratio and source.

1. In n8n, open a new workflow, choose **Import from File** and pick the file. Or copy its text and paste it on the canvas.
2. Press **Execute workflow**. The key `demo` works for the six companies in the list.
3. Put your own registration numbers in **Company numbers** and your key in **Read the filed accounts**.
4. Add a Google Sheets, Postgres or Slack node after the last one, and a Schedule node in front to run it every month.

What it returns for the sample list, read on 29 December 2026:

| Company | Period end | Filed | Revenue | Equity ratio |
|---|---|---|---:|---:|
| Kia Sales Slovakia s. r. o. | 2025-12-31 | 2026-06-18 | EUR 198,175,633 | 0.518 |
| SOLVAY | 2025-12-31 | 2026-05-26 | EUR 72,242,404 | 0.334 |
| Telia Eesti AS | 2025-12-31 | 2026-06-30 | EUR 363,164,000 | 0.407 |
| NRE Group A/S | 2026-04-30 | 2026-07-09 | DKK 11,001,000 | 0.230 |
| 株式会社伊藤園 (ITO EN) | 2026-04-30 | 2026-07-21 | JPY 497,877,000,000 | 0.519 |
| Apple Inc. | 2026-09-26 | 2026-11-03 | USD 478,834,000,000 | 0.277 |

The sources of these figures are in the `source` column of the reply.

[`node/`](node) is a community node with the same calls: Find, Get Latest Accounts, Get History.
