# Phase 8: Valuation & Thesis

**Goal:** Price target + BUY/HOLD/SELL rating + investment thesis.
**Frequency:** Once per initiation, update when model changes.
**Quality Gate:** Price target present, rating consistent with upside, all methods contribute, sanity checks pass.

## Pre-Phase 8: Checkpoint Verification

BEFORE any other action, verify checkpoint:

1. Read `data-base/companies/{TICKER}/checkpoint.json`
2. Confirm `ready_for_session_2 == true`
3. Confirm all files listed in `files_ready` exist on disk (including `model_output.json`)

If any check fails → STOP. Do not proceed.
Only after all checks pass → proceed with Phase 8.

## Trigger

Auto after Phase 7 checkpoint verification, or: "valuation {TICKER}", "оценка {TICKER}", "phase 8 {TICKER}"

Requires Phase 7 complete (model validated, 0 Critical issues, checkpoint.json exists).

## Prerequisites

- `data-base/companies/{TICKER}/model/model_output.json` (Phase 7 JSON contract — PRIMARY data source)
- `data-base/companies/{TICKER}/model/{TICKER}_model.xlsx` (Phase 7 Excel deliverable — NOT read by Phase 8)
- `data-base/companies/{TICKER}/profile.json`
- `data-base/companies/{TICKER}/analysis/financial_summary.json`
- `data-base/companies/{TICKER}/analysis/business_model.json`
- `data-base/companies/{TICKER}/analysis/risk_assessment.json`
- `data-base/companies/{TICKER}/analysis/industry_context.json`
- `data-base/companies/{TICKER}/assumptions/*.json` (conservative, base, optimistic)

**Company Type:** Check `profile.json → company_type`. Read `data-base/company-types/{company_type}.md` for type-specific valuation notes (primary/secondary methods, key multiples).

## Skills

### Step 1: Valuation Reconciliation

**What it does:**
- Extract implied prices from model: DCF (3 scenarios), Comps (each multiple → implied price)
- Summary table: Method | Low | Base | High | Weight
- Method weighting (analyst judgment, NOT hardcoded by company_type)
- Scenario valuations: Bear (prob 25%) / Base (50%) / Bull (25%)
- Weighted target price
- Rating: >15% upside = BUY, ±15% = HOLD, <-15% = SELL

**Sanity Checks** (from valuation-methodologies.md):
- Historical multiple comparison
- Peer valuation comparison
- Implied growth rate reasonableness
- Market cap reasonableness
- Terminal value < 60-70% of EV (warning if >)
- WACC range 8-14% (warning if outside)
- Implied return vs cost of equity

## Company Type Routing

Read `company_type` from `profile.json`. Apply type-specific valuation methods:

### REIT (company_type = "reit")
Required methods:
- DCF: AFFO-based (from model_output.json `$.dcf`)
- Comps: P/FFO, P/AFFO, EV/EBITDA (from model_output.json `$.comps`)
- Additional: Implied Cap Rate, Dividend Yield analysis
- Reference: `data-base/company-types/reit.md` (valuation section)

### Standard (company_type = "mature_value" | "cyclical" | "financial")
Required methods:
- DCF: UFCF-based
- Comps: EV/EBITDA, P/E, EV/Revenue
- Reference: (future — `data-base/company-types/standard.md`)

### Tech (company_type = "growth" | "pre_revenue")
Required methods:
- DCF: UFCF-based, higher growth assumptions
- Comps: EV/Revenue, EV/GP, Rule of 40
- Reference: (future — `data-base/company-types/tech.md`)

**Data Sources:**

| Data | Source | Path |
|------|--------|------|
| DCF implied prices (3 scenarios) | model_output.json | `$.dcf.scenarios` |
| Comps implied prices (per multiple) | model_output.json | `$.comps.multiples` |
| Sensitivity matrix | model_output.json | `$.sensitivity` |
| WACC, terminal growth | model_output.json | `$.dcf.wacc`, `$.dcf.terminal_growth_rate` |
| Current price | profile.json | `$.share_price` |
| Company type | profile.json | `$.company_type` |
| Scenarios (bear/base/bull) | assumptions/*.json | (growth rates, margins) |
| Risk factors | risk_assessment.json | `$.risks` |

### Rule: DO NOT read from Excel model.
### Read from model_output.json — this is the contract from Phase 7.

**Output:** `data-base/companies/{TICKER}/valuation/valuation_summary.json`

```json
{
  "target_price": 62.50,
  "current_price": 55.73,
  "upside_pct": 12.1,
  "rating": "BUY",
  "rating_rationale": "...",

  "methods": {
    "dcf_affo": {
      "implied_price": 57.78,
      "weight": 0.40,
      "methodology": "AFFO-based, 3-scenario weighted"
    },
    "comps_p_ffo": {
      "implied_price": 61.30,
      "weight": 0.25,
      "peer_median_multiple": 16.2
    },
    "comps_p_affo": {
      "implied_price": 59.80,
      "weight": 0.20,
      "peer_median_multiple": 18.1
    },
    "comps_ev_ebitda": {
      "implied_price": 55.20,
      "weight": 0.15,
      "peer_median_multiple": 18.5
    }
  },

  "scenarios": {
    "bear": {"price": 42.50, "probability": 0.25, "key_driver": "..."},
    "base": {"price": 58.67, "probability": 0.50, "key_driver": "..."},
    "bull": {"price": 72.30, "probability": 0.25, "key_driver": "..."}
  },

  "company_type_specific": {
    "implied_cap_rate": 0.055,
    "dividend_yield_at_target": 0.052,
    "ffo_payout_ratio": 0.73,
    "nav_per_share": null
  },

  "sector_context": {
    "implied_cap_rate_vs_sector": "+/-X bps vs sector avg",
    "implied_yield_vs_sector": "+/-X bps vs sector avg",
    "valuation_premium_discount": "X% premium/discount to peer median P/FFO"
  }
}
```

NOTE: `methods` keys are dynamic based on company_type.
- REIT: `dcf_affo`, `comps_p_ffo`, `comps_p_affo`, `comps_ev_ebitda`
- Standard: `dcf_ufcf`, `comps_ev_ebitda`, `comps_pe`, `comps_ev_revenue`
- Tech: `dcf_ufcf`, `comps_ev_revenue`, `comps_ev_gp`, `rule_of_40`

NOTE: `sector_context` is populated from `model_output.json → sector_benchmarks`.
If sector_benchmarks is null/absent, omit sector_context from output.

### Sector Context for Valuation

Read sector benchmarks from `model_output.json → sector_benchmarks`.

Use for:
- **Comps sanity check:** implied multiples should be in reasonable range vs peer medians from sector data
- **Terminal value:** terminal cap rate vs sector average (premium/discount must be justified)
- **Rating context:** upside/downside vs sector average yield and growth
- **Thesis:** industry trends from sector summary support bull/bear case?

---

### Step 2: Investment Thesis (FEV Framework)

**ERB-native — not a plugin.**

FEV = Fundamentals / Expectations / Valuation

**What it does:**

1. **Fundamentals:** Is the business strong/weak? What are the trends?
   - Source: `financial_summary.json` + `business_model.json`

2. **Expectations:** What is already priced in? Implied growth? Implied multiple?
   - Source: `valuation_summary.json` — compare target vs current

3. **Valuation:** Our estimate vs market, margin of safety
   - Source: `valuation_summary.json`

4. **Key Phrase:** One sentence — WHY the stock is mispriced

5. **Bull Case:** 3-5 points + price target + probability
6. **Base Case:** 3-5 points + price target + probability
7. **Bear Case:** 3-5 points + price target + probability

8. **Catalysts (5):** Specific events that close the gap between price and fair value
9. **Key Risks (5):** What can go wrong
10. **Monitoring Items (5-8):** What to track for thesis validation

**Data routing:**

| Input | Source |
|-------|--------|
| Valuation | `data-base/companies/{TICKER}/valuation/valuation_summary.json` (Step 1) |
| Business model | `data-base/companies/{TICKER}/analysis/business_model.json` |
| Financials | `data-base/companies/{TICKER}/analysis/financial_summary.json` |
| Risks | `data-base/companies/{TICKER}/analysis/risk_assessment.json` |
| Industry | `data-base/companies/{TICKER}/analysis/industry_context.json` |

**Output:**
- `data-base/companies/{TICKER}/valuation/thesis.json`
- `reports/{TICKER}/{TICKER}_thesis.md`

## Output

| File | Description |
|------|-------------|
| `data-base/companies/{TICKER}/valuation/valuation_summary.json` | All methods, weights, target price, rating, scenarios |
| `data-base/companies/{TICKER}/valuation/thesis.json` | FEV thesis structured data |
| `reports/{TICKER}/{TICKER}_thesis.md` | Human-readable thesis document |

## Next Phase

Phase 9 (Report & Charts). Requires `valuation_summary.json` + `thesis.json`.
