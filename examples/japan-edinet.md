# EDINET API in Python: Japanese financial statements with English field names

Figures from the annual securities reports (有価証券報告書) that companies file on EDINET, the disclosure system of the Financial Services Agency of Japan, by EDINET code or securities code. About 4,900 companies, listed and unlisted, from 2016: the group's accounts and the parent's own, from the same report.

```bash
pip install pit-fundamentals
```

## Find the company, by securities code, EDINET code or name

The search needs no key.

```python
import pit_fundamentals as pf

for c in pf.search("7203", market="JP")[:3]:
    print(c["ticker"], c["name"])
```

```text
E02144.JP トヨタ自動車株式会社
```

## Latest figures

The public key `demo` is built into the client, so this runs without an account.

```python
import pit_fundamentals as pf

snap = pf.latest("E00414.JP", as_of="2026-12-24")   # ITO EN
for field in ("revenue", "operating_income", "ordinary_income", "net_income", "assets"):
    f = snap[field]
    print(f"{field:16} {f['value']:>15,} {f['unit']}  period to {f['end']}, filed {f['filed']}")
```

```text
revenue          497,877,000,000 JPY  period to 2026-04-30, filed 2026-07-21
operating_income  21,684,000,000 JPY  period to 2026-04-30, filed 2026-07-21
ordinary_income   23,267,000,000 JPY  period to 2026-04-30, filed 2026-07-21
net_income         3,466,000,000 JPY  period to 2026-04-30, filed 2026-07-21
assets           342,667,000,000 JPY  period to 2026-04-30, filed 2026-07-21
```

## The group and the parent, year by year

```python
import pit_fundamentals as pf

rows = pf.fundamentals("E00414.JP", metric="revenue", as_of="2026-12-24")
for r in rows[:6]:
    print(r["fy"], f"{r['basis']:12}", f"{r['v']:>15,}", r["u"], "filed", r["filed"], "document", r["src"])
```

```text
2026 consolidated 497,877,000,000 JPY filed 2026-07-21 document S100YRK7
2026 solo         341,310,000,000 JPY filed 2026-07-21 document S100YRK7
2025 consolidated 472,716,000,000 JPY filed 2025-07-23 document S100WEAV
2025 solo         334,800,000,000 JPY filed 2025-07-23 document S100WEAV
2024 consolidated 453,899,000,000 JPY filed 2024-07-29 document S100U4C2
2024 solo         329,069,000,000 JPY filed 2024-07-29 document S100U4C2
```

## With curl

```bash
curl -H "Authorization: Bearer demo" \
  "https://www.tradingagentapp.com/api/v1/fundamentals?ticker=E00414.JP&view=latest&as_of=2026-12-24"
```

## Fields, and the line of the report each one is

| Field | Line in the report | ITO EN |
|---|---|---:|
| `revenue` | 売上高 (net sales) | 497,877,000,000 JPY |
| `operating_income` | 営業利益 (operating profit) | 21,684,000,000 JPY |
| `ordinary_income` | 経常利益 (ordinary profit, before extraordinary items) | 23,267,000,000 JPY |
| `net_income` | 親会社株主に帰属する当期純利益 (profit attributable to owners of the parent) | 3,466,000,000 JPY |
| `eps` | 1株当たり当期純利益 (earnings per share) | 26.87 JPY/shares |
| `assets` | 総資産 (total assets) | 342,667,000,000 JPY |
| `liabilities` | 負債合計 (total liabilities) | 164,715,000,000 JPY |
| `equity` | 純資産 (net assets) | 177,951,000,000 JPY |
| `cash` | 現金及び現金同等物 (cash and cash equivalents) | 71,080,000,000 JPY |
| `trade_receivables` | 受取手形及び売掛金 (notes and accounts receivable) | 70,020,000,000 JPY |
| `retained_earnings` | 利益剰余金 (retained earnings) | 151,162,000,000 JPY |
| `cash_flow_operating` | 営業活動によるキャッシュ・フロー (cash flow from operating activities) | 11,301,000,000 JPY |

Period to 2026-04-30, dated 2026-07-21, read on 2026-12-24.

## What to know

- `basis` is `consolidated` (連結) or `solo` (単体, the parent company alone). Both come from the same report.
- `filed` is the date of the EDINET filing time, and `src` is the document ID (書類管理番号) of the report the figure is in.
- `form` names the accounting standard: `annual` is Japanese GAAP, then `annual/ifrs` and `annual/usgaap`, with `/solo` added for the parent.
- `ordinary_income` is 経常利益: profit after financial items and before extraordinary items. It is not pretax income, so it has its own field.
- `operating_income` is there when the report states one. Banks, insurers and some IFRS groups present none.
- Investment funds, and foreign issuers that file on another form, are not included. Updated weekly.

## Questions

**How is this different from the EDINET API?**

The EDINET API lists the documents filed on a given day and returns a document by its ID, as XBRL, PDF or CSV. This package answers by company: one request returns the figures of its annual reports since 2016, under the same English field names as thirteen other markets.

**Can I look a company up by its securities code?**

Yes. `pf.search("7203", market="JP")` finds Toyota Motor and returns its ticker here, `E02144.JP`.

More on this market: https://www.tradingagentapp.com/use-cases/japan-financial-statements-api. How every market dates a figure: https://www.tradingagentapp.com/fundamentals/methodology. [All 14 markets](../README.md#markets).

## Source notice

It comes with every reply. Keep it with any copy of the figures.

> 出典：EDINET閲覧（提出）サイト（https://disclosure2.edinet-fsa.go.jp/）、PDL1.0（https://www.digital.go.jp/resources/open_data/public_data_license_v1.0） — Source: Financial Services Agency (Japan), EDINET, under Public Data License 1.0 (EDINET terms of use: https://disclosure2dl.edinet-fsa.go.jp/guide/static/disclosure/WZEK0030.html) — last updated 2026-12-21 / EDINET閲覧（提出）サイト（https://disclosure2.edinet-fsa.go.jp/）のデータをもとにWU Capital Limitedが加工して作成 — Processed by WU Capital Limited (Trading Agent Data); not the Financial Services Agency's own publication and not endorsed by it.
