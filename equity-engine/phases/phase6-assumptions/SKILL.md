# Phase 6: Assumptions

**Goal:** 3 scenarios for DCF. Explicit, data-driven, with rationale for every number.
**Frequency:** Every update. May recalculate if data deviates significantly.
**Quality Gate:** Cross-scenario validation passed, WACC 5-15%, terminal < WACC

## Trigger

Auto after Phase 5, or: "assumptions {TICKER}", "сценарии {TICKER}", "phase 6 {TICKER}"

## Prerequisites

- `data-base/companies/{TICKER}/analysis/financial_summary.json`
- `data-base/companies/{TICKER}/raw_data/financials.json`
- `data-base/companies/{TICKER}/raw_data/ratios.json`
- `data-base/companies/{TICKER}/raw_data/peers.json`
- `data-base/companies/{TICKER}/analysis/business_model.json` (optional)
- `data-base/companies/{TICKER}/analysis/industry_context.json` (optional)

**Company Type:** Check `profile.json → company_type`. Read `data-base/company-types/{company_type}.md` for type-specific assumption overrides (e.g. tax rate, capex split, FCF proxy).

## Skills

### Skill 6.1: historical-baseline

**Action:** Extract baseline from financial_summary + peer data.
**Output:** `data-base/companies/{TICKER}/assumptions/baseline.json`

```json
{
  "ticker": "CRGY",
  "calculated_at": "2026-03-03T12:00:00Z",
  "company_baseline": {
    "revenue_cagr_3yr": 0.15,
    "ebitda_margin_avg_3yr": 0.50,
    "capex_pct_revenue_avg": 0.17,
    "da_pct_revenue_avg": 0.12,
    "wc_pct_revenue_avg": 0.03,
    "effective_tax_rate": 0.22,
    "interest_rate_on_debt": 0.065
  },
  "peer_benchmarks": {
    "peer_median_growth": 0.06,
    "peer_median_ebitda_margin": 0.55,
    "peer_median_capex_ratio": 0.15,
    "peer_median_debt_ebitda": 1.2,
    "peer_median_fcf_yield": 0.10
  }
}
```

---

### Skill 6.2: wacc-calculation

**Action:** CAPM-based WACC with specific sources for each input.

```json
{
  "wacc": {
    "risk_free_rate": {"value": 0.042, "source": "10Y US Treasury, current"},
    "equity_risk_premium": {"value": 0.055, "source": "Damodaran Jan 2026"},
    "beta": {"value": 1.35, "source": "2yr weekly regression vs SPX"},
    "size_premium": {"value": 0.015, "source": "Duff & Phelps, micro-cap"},
    "cost_of_equity": 0.131,
    "cost_of_debt_pretax": {"value": 0.065, "source": "Weighted avg coupon on outstanding notes"},
    "tax_rate": 0.22,
    "cost_of_debt_aftertax": 0.051,
    "debt_weight": {"value": 0.45, "source": "Current market cap vs total debt"},
    "equity_weight": 0.55,
    "wacc_calculated": 0.095
  }
}
```

Per scenario: base = calculated, conservative = +1-2%, optimistic = -0.5-1%.

### Macro Assumptions from FRED

When building assumptions, use FRED API to get current macro data.

#### Universal (all company_types)

| Series ID | Metric | Use in Model |
|-----------|--------|--------------|
| `DGS10` | 10Y Treasury yield | Risk-free rate for CAPM → WACC |
| `DGS30` | 30Y Treasury yield | Alternative risk-free for long-duration assets |
| `FEDFUNDS` | Fed Funds Rate | Rate cycle direction → cost of debt trend |
| `GDP` | GDP (nominal) | YoY change → macro growth backdrop |
| `CPIAUCSL` | CPI Index | YoY change → inflation assumption for terminal growth |
| `UNRATE` | Unemployment Rate | Labor market health → consumer spending thesis |
| `BAMLC0A4CBBB` | BBB Corporate Spread (bps) | Pre-tax cost of debt = DGS10 + spread |
| `BAMLH0A0HYM2` | HY OAS Spread (bps) | Credit market stress indicator |
| `SP500` | S&P 500 | Equity market context for ERP |

#### REIT-specific (company_type = "reit")

| Series ID | Metric | Use in Model |
|-----------|--------|--------------|
| `MORTGAGE30US` | 30Y Mortgage Rate | Demand driver for residential/mixed REITs |
| `HOUST` | Housing Starts (thousands) | Construction pipeline → supply indicator |
| `COMREPUSQ159N` | CRE Price Index (YoY %) | Commercial property valuation trend → NAV direction |
| `BOGZ1FL075035503Q` | CRE Price Index (Fed Z.1, level) | Absolute CRE valuation level |
| `RRVRUSQ156N` | Rental Vacancy Rate US (%) | Occupancy pressure → same-store NOI risk |
| `ERENTUSQ176N` | Vacant Units for Rent (thousands) | Rental supply overhang |
| `DRSFRMACBS` | Mortgage Delinquency Rate (%) | Systemic real estate credit risk |

#### How to use

1. **WACC inputs**: `risk_free_rate` = latest `DGS10`. `cost_of_debt_pretax` = `DGS10` + company-specific spread (use `BAMLC0A4CBBB` as BBB floor, adjust for rating).
2. **Terminal growth**: Should not exceed long-run GDP growth + inflation. Use `GDP` YoY and `CPIAUCSL` YoY as ceiling.
3. **Scenario drivers**: Rising `RRVRUSQ156N` (vacancy) or falling `COMREPUSQ159N` (CRE prices) → bear case. Declining `FEDFUNDS` + `MORTGAGE30US` → bull case for REITs.
4. **Thesis context**: Credit spreads (`BAMLC0A4CBBB`, `BAMLH0A0HYM2`) inform refinancing risk. Mortgage delinquency (`DRSFRMACBS`) signals systemic stress.

---

### Sector-Informed Assumptions

When sector data exists at `data-base/sectors/{company_type}s/{sub_sector}_summary.json`, use it to ground assumptions:

#### From sector summary:
- `key_metrics.sector_avg_cap_rate_pct` → terminal cap rate assumption
- `key_metrics.sector_avg_occupancy_pct` → occupancy assumption
- `key_metrics.treasury_10y_pct` → risk-free rate (or FRED if fresher data needed)
- `key_metrics.interest_rate_beta` → sensitivity analysis calibration
- `industry_trends` → revenue growth assumption rationale
- `key_risks` → bear case assumption drivers

#### Assumption-to-sector linking:

Every assumption SHOULD include a `rationale` field. Where sector data informs the assumption, reference it:

```json
{
  "terminal_cap_rate": {
    "value": 0.055,
    "rationale": "Below sector avg (6.79%) due to O's IG rating and scale premium",
    "sector_reference": "data-base/sectors/real_estate/net_lease/summary.json"
  },
  "occupancy_assumption": {
    "value": 0.987,
    "rationale": "In line with O's historical 98.7%, sector avg 99.1%",
    "sector_reference": "data-base/sectors/real_estate/net_lease/summary.json"
  }
}
```

If no sector data exists, derive assumptions from `industry_context.json` and peer data as fallback.

---

### Per-Segment Revenue Assumptions

**If `business_model.json` contains segments with revenue data**, build per-segment growth assumptions for each scenario:

```json
{
  "revenue_growth_by_segment": [
    {
      "segment": "Colocation",
      "pct_of_base_revenue": 0.63,
      "growth": [0.04, 0.04, 0.03, 0.03, 0.03],
      "rationale": "Mature portfolio, lease escalators only"
    },
    {
      "segment": "Interconnection",
      "pct_of_base_revenue": 0.10,
      "growth": [0.10, 0.09, 0.08, 0.08, 0.07],
      "rationale": "Cross-connect density increasing"
    }
  ]
}
```

`revenue_growth` (total) remains as the weighted average — backward compatible.
Phase 7 uses `revenue_growth_by_segment` if available, otherwise falls back to `revenue_growth`.

---

### Skill 6.3: scenario-conservative

**Logic:** Below-trend growth, flat/declining margins, higher capex, higher WACC, TG 1.5-2.0%
**Output:** `data-base/companies/{TICKER}/assumptions/conservative.json`

---

### Skill 6.4: scenario-base

**Logic:** Median historical + peer context, gradual margin improvement, CAPM WACC, TG 2.0-2.5%
**Output:** `data-base/companies/{TICKER}/assumptions/base.json`

---

### Skill 6.5: scenario-optimistic

**Logic:** Above-trend with identified catalysts, margin expansion, lower WACC, TG 2.5-3.0%
**REQUIRED:** `catalysts[]` must be non-empty
**Output:** `data-base/companies/{TICKER}/assumptions/optimistic.json`

---

### Skill 6.6: cross-scenario-validation

**Action:** Verify consistency across 3 scenarios.

| Rule | Check |
|------|-------|
| Growth ordering | `conservative[y] < base[y] < optimistic[y]` per year |
| Margin ordering | `conservative[y] <= base[y] <= optimistic[y]` |
| WACC ordering | `conservative.wacc >= base.wacc >= optimistic.wacc` |
| WACC bounds | All between 5% and 15% |
| Terminal bounds | All between 1% and 4% |
| Terminal < WACC | `terminal_growth < wacc` per scenario |
| WACC spread | `optimistic.wacc - conservative.wacc <= 4%` |
| Growth spread | Max spread in any year <= 15pp |

On fail: retry specific scenario with constraint injection.
Max retries: 3.

### Scenario File Schema

```json
{
  "scenario": "base",
  "ticker": "CRGY",
  "generated_at": "ISO8601",
  "projection_years": 5,
  "revenue_growth": [0.08, 0.07, 0.06, 0.05, 0.04],
  "ebitda_margin": [0.52, 0.53, 0.54, 0.54, 0.55],
  "capex_pct_revenue": [0.18, 0.17, 0.16, 0.15, 0.15],
  "da_pct_revenue": [0.12, 0.12, 0.11, 0.11, 0.11],
  "working_capital_pct_revenue": [0.03, 0.03, 0.03, 0.03, 0.03],
  "tax_rate": [0.22, 0.22, 0.22, 0.22, 0.22],
  "interest_rate_on_debt": 0.065,
  "wacc": { "...WACC object with sources..." },
  "terminal_growth": 0.02,
  "catalysts": [],
  "rationale": {
    "revenue_growth": "...",
    "ebitda_margin": "...",
    "wacc": "...",
    "terminal_growth": "..."
  },
  "confidence": 0.75
}
```

**Schema:** See `equity-engine/schemas/scenario.schema.json`

## Validation

| Check | Rule | Severity |
|-------|------|----------|
| `baseline.json` exists | File present | ERROR |
| `conservative.json` exists | File present | ERROR |
| `base.json` exists | File present | ERROR |
| `optimistic.json` exists | File present | ERROR |
| All arrays length 5 | revenue_growth, ebitda_margin, etc. = 5 items | ERROR |
| Growth ordering | conservative < base < optimistic per year | ERROR |
| WACC bounds | 5% <= WACC <= 15% for all scenarios | ERROR |
| Terminal < WACC | terminal_growth < wacc for all scenarios | ERROR |
| Optimistic has catalysts | catalysts length >= 1 | ERROR |
| Rationale present | All rationale fields non-empty | WARNING |

## Output

| File | Description |
|------|-------------|
| `data-base/companies/{TICKER}/assumptions/baseline.json` | Historical baseline metrics |
| `data-base/companies/{TICKER}/assumptions/conservative.json` | Conservative scenario |
| `data-base/companies/{TICKER}/assumptions/base.json` | Base scenario |
| `data-base/companies/{TICKER}/assumptions/optimistic.json` | Optimistic scenario |

## Next Phase

Phase 7 (Model). Requires all `assumptions/*.json`.
