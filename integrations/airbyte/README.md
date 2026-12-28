# Company accounts as an Airbyte source

[`manifest.yaml`](manifest.yaml) loads the filed accounts of a list of companies into any Airbyte destination: BigQuery, Snowflake, Postgres and others.

1. In Airbyte, open **Builder**, choose **Import a YAML** and pick the file.
2. Give an API key (`demo` for the sample companies) and the company IDs, for example `0403091220.BE`, `35942894.SK`, `10234957.EE`.
3. Test the streams and publish the source to your workspace.

| Stream | One row for |
|---|---|
| `accounts` | each figure of each period: `ticker`, `metric`, `value`, `unit`, `period_end`, `filed`, `form`, `basis`, `source_attribution` |
| `companies` | each company: name, register, address, activity code |

`filed` is the day the figure was on file. Filter on it to rebuild what was known on a past day. Keep `source_attribution` with the figures.

`python check.py` runs the source with the key `demo` (needs `pip install airbyte-cdk`). For bulk files of a whole market, see [data delivery](https://www.tradingagentapp.com/fundamentals).
