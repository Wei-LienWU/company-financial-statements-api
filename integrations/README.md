# Company accounts in the tools you already use

Company accounts from official registers and regulators in 14 markets, private companies included, without writing the client yourself. Each one runs as it stands with the key `demo`, which reads the sample companies. For any other company, use [your own key](https://www.tradingagentapp.com/account/api-keys).

| Tool | What is here | Start |
|---|---|---|
| **n8n** | a workflow: a list of registration numbers in, one row of accounts per company out; and a node | [n8n](n8n) |
| **Airbyte** | a source: the accounts of a list of companies into your warehouse, one row for each figure | [airbyte](airbyte) |
| **Postman** | a collection of seven requests with tests | [postman](postman) |
| **Vercel AI SDK** | three tools for a model: find a company, latest accounts, history | [js](../js) |
| **JavaScript** | a client without dependencies | [js](../js) |
| **Python** | `pip install pit-fundamentals` | [README](../README.md) |
| **LangChain** | `pip install langchain-company-financials` | [langchain-company-financials](https://github.com/Wei-LienWU/langchain-company-financials) |
| **OpenBB** | `pip install openbb-tradingagent` | [PyPI](https://pypi.org/project/openbb-tradingagent/) |
| **Claude, ChatGPT, Cursor, VS Code** | an MCP server, no key needed for the latest year: `https://www.tradingagentapp.com/api/mcp` | [setup](https://www.tradingagentapp.com/developers#mcp) |
| **MCP clients that start local programs** | the same server as a Python package: `uvx company-accounts-mcp` | [mcp-python](mcp-python) |
| **Colab** | Belgian company accounts in Python, step by step | [notebook](../notebooks/belgium-annual-accounts.ipynb) |

Keep the source notice that comes with each reply beside the figures you show. The code is MIT; the data comes under the [Trading Agent Data licences](https://www.tradingagentapp.com/licences). Filing data, not investment advice.
