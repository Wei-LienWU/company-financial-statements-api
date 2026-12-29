# company-accounts-mcp

An MCP server that gives Claude, Cursor and other AI assistants the filed accounts of companies: revenue, profit, assets, equity and more, for about 4.3 million companies and other entities in 14 markets, most of them private companies.

mcp-name: io.github.Wei-LienWU/pit-fundamentals

## Set up

Add this to your client's MCP configuration (Claude Desktop: Settings > Developer > Edit Config). It needs [uv](https://docs.astral.sh/uv/).

```json
{
  "mcpServers": {
    "company-accounts": {
      "command": "uvx",
      "args": ["company-accounts-mcp"]
    }
  }
}
```

It works without an account or a key. If your client can connect to a remote server, use the address `https://www.tradingagentapp.com/api/mcp` instead; there is nothing to install.

With a [data licence](https://www.tradingagentapp.com/fundamentals), set your key as `TRADINGAGENT_API_KEY` in the configuration's `env` to read earlier years and what was on file on a past day.

## What to ask

- "Find Solvay in Belgium and show its latest revenue, profit and equity."
- "What did Telia Eesti report for its last financial year?"
- "Compare the equity of these three Danish companies."

## Tools

| Tool | What it does |
|---|---|
| `search_companies` | Find a company by name or registration number |
| `get_latest_fundamentals` | The latest filed accounts of a company |
| `get_fundamentals_history` | One company's figures over the years |
| `compare_companies` | The same lines for several companies |
| `get_company_status` | Whether the register shows the company as active |
| `get_group_structure` | Summary of a company's parents and subsidiaries |
| `get_coverage` | Markets, sources and entity counts |
| `get_data_dictionary` | What each line means |

Markets: Belgium, Denmark, Estonia, France, Latvia, Slovakia, Sweden, Japan, South Korea, Taiwan, the United States, Uzbekistan, New Zealand (registered charities) and Australia (large entities). Every reply names its source; keep that notice with the figures.

## How it works

The package is a small bridge written with the Python standard library. It passes messages between your client and the server at `www.tradingagentapp.com` and stores nothing.

- Guide: https://www.tradingagentapp.com/ai-agents
- REST API and Python client: https://www.tradingagentapp.com/developers
- Questions: contact@tradingagentapp.com

MIT licence for this code. The data has its own [licence terms](https://www.tradingagentapp.com/licences). Information from filings, not investment advice.
