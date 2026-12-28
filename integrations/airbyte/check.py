"""Run the source with the key demo (pip install airbyte-cdk) and look at what it reads.

    python integrations/airbyte/check.py
"""

import logging
import os

import yaml
from airbyte_cdk.models import Status, SyncMode
from airbyte_cdk.sources.declarative.concurrent_declarative_source import ConcurrentDeclarativeSource
from airbyte_cdk.test.catalog_builder import CatalogBuilder
from airbyte_cdk.test.entrypoint_wrapper import read
from airbyte_cdk.test.state_builder import StateBuilder

HERE = os.path.dirname(os.path.abspath(__file__))
CONFIG = {"api_key": "demo", "company_ids": ["10234957.EE", "35942894.SK", "AAPL"], "lines": "revenue,net_income"}

with open(os.path.join(HERE, "manifest.yaml"), encoding="utf-8") as f:
    manifest = yaml.safe_load(f)
catalog = CatalogBuilder().with_stream("accounts", SyncMode.full_refresh).with_stream("companies", SyncMode.full_refresh).build()
source = ConcurrentDeclarativeSource(catalog=catalog, config=CONFIG, state=StateBuilder().build(), source_config=manifest)
status = source.check(logging.getLogger("airbyte"), CONFIG)
out = read(source, CONFIG, catalog)
rows = [m.record for m in out.records]
accounts = [r.data for r in rows if r.stream == "accounts"]
companies = [r.data for r in rows if r.stream == "companies"]
assert status.status == Status.SUCCEEDED, status.message
assert {r["ticker"] for r in accounts} == set(CONFIG["company_ids"]) and len(companies) == 3
assert all(isinstance(r["value"], (int, float)) and r["filed"] and r["source_attribution"] for r in accounts)
assert not out.errors, out.errors
keys = [tuple(r[k] for k in manifest["streams"][0]["primary_key"]) for r in accounts]
print(f"{len(accounts)} rows ({len(set(keys))} different keys) and {len(companies)} companies: {', '.join(c['name'] for c in companies)}")
