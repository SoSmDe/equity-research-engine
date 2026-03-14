# Phase 2: Data Collection

**Goal:** Collect numerical data: financials, multiples, peers.
**Frequency:** Every update (quarterly earnings, etc.)
**Quality Gate:** financials.json has >= 3 years, peers.json has >= 3 peers with EV/EBITDA

## Trigger

Auto after Phase 1, or: "collect data for {TICKER}", "phase 2 {TICKER}"

## Prerequisites

`data-base/companies/{TICKER}/profile.json` must exist.

**Company Type:** Check `profile.json → company_type`. Read `data-base/company-types/{company_type}.md` for type-specific data to collect in this phase.

## Data Source

**Primary:** FMP MCP Server (`financial-modeling-prep` MCP) — 253 tools covering financials, ratios, peers, quotes, analyst estimates, SEC filings.
**Fallback:** Company IR (investor relations page) → Web search.

FMP MCP must be configured in Claude Code settings before running Phase 2. See setup instructions below.

### FMP MCP Setup

Add to `~/.claude/settings.json` under `mcpServers`:
```json
"financial-modeling-prep": {
  "type": "sse",
  "url": "https://mcp.financialmodelingprep.com/sse?apikey=YOUR_FMP_API_KEY"
}
```

Get API key at: https://site.financialmodelingprep.com/developer/docs

**Key FMP tools used in this phase:**
| Skill | FMP Tool |
|-------|----------|
| 2.1 IS | `get_income_statement` |
| 2.1 BS | `get_balance_sheet_statement` |
| 2.1 CF | `get_cash_flow_statement` |
| 2.2 Ratios | `get_financial_ratios`, `get_key_metrics` |
| 2.3 Peers | `get_stock_peers`, `get_company_profile`, `get_quote` |

---

## Skills

### Skill 2.1: financial-data-extraction

**Action:** Collect IS/BS/CF for 5 years (annual) + last 4 quarters.
**Anthropic skill:** `financial-analysis/3-statements` data extraction logic.
**Source:** FMP MCP → Company IR → Web search
**Output:** `data-base/companies/{TICKER}/raw_data/financials.json`

**Data Ordering Rule:** Annual financial data array MUST be sorted chronologically — oldest year first, newest year last. `data.annual[0].year < data.annual[1].year < ... < data.annual[-1].year`. Same rule applies to quarterly data. This is CRITICAL — downstream phases depend on chronological order.

Key fields per year:
- **IS:** Revenue, COGS, Gross Profit, SGA, EBITDA, D&A, EBIT, Interest, EBT, Tax, Net Income, EPS, Shares
- **BS:** Cash, Receivables, Inventory, Total Current Assets, PP&E, Goodwill, Intangibles, Total Assets, Payables, Short-term Debt, Total Current Liabilities, Long-term Debt, Total Liabilities, Equity
- **CF:** CFO, Capex, Acquisitions, CFI, Debt Issued, Debt Repaid, Dividends, Buybacks, CFF, Net Change in Cash, FCF

**Validation:** Revenue > 0 each year, BS balances (Assets = Liab + Equity ±1%)

**Cash Flow Tie-Out:** CFO + CFI + CFF must equal Net Change in Cash (±$5M tolerance for FX effects). If gap > $10M, add an `fx_effect_on_cash` or `other_cf_adjustments` line to close the gap. Severity: WARNING if gap $5-20M, CRITICAL if gap >$20M.

**Debt Reconciliation:** `total_debt` must equal `short_term_debt + long_term_debt + other_debt`. If total_debt > ST+LT, add `other_debt` field (credit facility, commercial paper, lease liabilities). Gap without explanation → WARNING.

---

### Skill 2.2: ratios-calculator

**Action:** Pull ratios directly from FMP MCP (`get_financial_ratios`, `get_key_metrics`). Supplement with calculations from financials.json for any missing fields.
**Output:** `data-base/companies/{TICKER}/raw_data/ratios.json`

Ratios:
- **Valuation:** EV/EBITDA, P/E, P/CF, EV/Revenue, EV/FCF
- **Profitability:** Gross Margin, EBITDA Margin, Net Margin, ROIC, ROE, ROA
- **Leverage:** Debt/EBITDA, Net Debt/EBITDA, Interest Coverage, Debt/Equity
- **Efficiency:** FCF Yield, FCF Conversion (FCF/EBITDA), Asset Turnover
- **Per share:** EPS, CFPS, FCFPS, BVPS, DPS

**Validation:** No negative EV/EBITDA for profitable company.

---

### Skill 2.3: peer-data-collection

**Action:** For each peer from `profile.peer_tickers` collect comparable metrics via FMP MCP (`get_stock_peers`, `get_company_profile`, `get_quote`, `get_key_metrics`).
**Anthropic skill:** `financial-analysis/comps` data gathering.
**Output:** `data-base/companies/{TICKER}/raw_data/peers.json`

Per peer:
```json
{
  "ticker": "FANG",
  "name": "Diamondback Energy",
  "market_cap_mm": 35000,
  "ev_mm": 42000,
  "ev_ebitda": 5.2,
  "p_e": 8.5,
  "p_cf": 3.8,
  "ev_revenue": 3.1,
  "revenue_growth_yoy": 0.12,
  "ebitda_margin": 0.68,
  "debt_ebitda": 0.8,
  "fcf_yield": 0.12,
  "roic": 0.18
}
```

Calculate: peer median, peer mean, peer 25th/75th percentile.
**Validation:** >= 3 peers with complete data.

---

### Skill 2.4: collection-metadata

**Action:** Record what was collected, from where, what's missing.
**Output:** `data-base/companies/{TICKER}/raw_data/metadata.json`

Tracks: sources used, completeness per dataset, quality_score, missing_fields, collection timestamp.

## profile.json — Sub-Sector Classification

During data collection, update `profile.json` with `sector`, `sub_sector` and `sector_data_path` if not already set:

```json
{
  "company_type": "reit",
  "sector": "real_estate",
  "sub_sector": "net_lease",
  "sector_data_path": "data-base/sectors/real_estate/net_lease/summary.json"
}
```

`sub_sector` is determined from company filings and industry classification:
- **REIT:** `net_lease`, `residential`, `office`, `industrial`, `healthcare`, `data_center`, `retail`, `diversified`, `self_storage`, `hotel`
- **Tech:** `saas`, `semiconductor`, `social_media`, `e_commerce`, `cloud_infrastructure`, `cybersecurity`, `fintech`
- **Finance:** `bank`, `insurance`, `asset_management`, `brokerage`, `specialty_finance`
- **Mature Value:** `consumer_staples`, `utilities`, `telecom`, `industrials`
- **Cyclical:** `energy`, `materials`, `autos`, `homebuilders`
- **Growth:** `biotech`, `medtech`, `clean_energy`

`sector_data_path` points to the shared sector analysis file. Set to `null` if no sector data exists yet — Phase 4 will create it.

---

## Validation

| Check | Rule | Severity |
|-------|------|----------|
| `financials.json` exists | File present | ERROR |
| Revenue > 0 | Every year has positive revenue | ERROR |
| Min 3 years data | `annual` array length >= 3 | ERROR |
| BS balances | Assets = Liab + Equity ±1% | WARNING |
| CF tie-out | CFO + CFI + CFF = Net Change in Cash ±$5M | WARNING/$20M CRITICAL |
| Debt reconciliation | total_debt = ST + LT + other_debt | WARNING |
| `peers.json` exists | File present | ERROR |
| Min 3 peers | >= 3 peers with EV/EBITDA populated | ERROR |
| `ratios.json` exists | File present | ERROR |
| `metadata.json` exists | File present | WARNING |

## Output

| File | Description |
|------|-------------|
| `data-base/companies/{TICKER}/raw_data/financials.json` | 5yr annual + 4Q IS/BS/CF |
| `data-base/companies/{TICKER}/raw_data/ratios.json` | Current + historical ratios |
| `data-base/companies/{TICKER}/raw_data/peers.json` | Peer comparison data + percentiles |
| `data-base/companies/{TICKER}/raw_data/metadata.json` | Collection metadata |

## Next Phase

Phase 3 (Business Analysis MECE). Requires `financials.json` + `profile.json`.
