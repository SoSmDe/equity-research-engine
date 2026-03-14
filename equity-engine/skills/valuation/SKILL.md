---
name: valuation
description: Synthesize DCF and Comps outputs into a unified valuation with target price, rating, sensitivity tables, and investment thesis. Reads model_output.json (the SINGLE source for all financial data post-Phase 7), performs EV-to-equity bridge, builds sensitivity matrices, weights valuation methods by company_type, and outputs valuation_summary.json + thesis.json. Use when Phase 8 runs, or when asked to "value this company", "what's the target price", "build a valuation", or "create investment thesis". Does NOT build DCF or Comps — those are separate upstream skills (dcf-model, comps-analysis).
---

# Valuation

Synthesize DCF and Comps into a unified valuation: target price, rating, sensitivity, and investment thesis.

This skill is the bridge between modeling (Phase 7) and reporting (Phase 9). It reads structured outputs from upstream skills and produces the valuation judgment that drives the final report.

## When to Use

- Phase 8 of equity research pipeline
- User says "value {TICKER}", "what's the target price", "build a valuation"
- After model-builder + dcf-model + comps-analysis have run
- Any request for target price, rating, or investment thesis

## What This Skill Does NOT Do

- **DCF calculation** → use `dcf-model` skill (produces Enterprise Value)
- **Comparable company analysis** → use `comps-analysis` skill (produces peer multiples)
- **3-statement model** → use `model-builder` skill (produces model_output.json)
- **Final report** → Phase 9 responsibility
- **Read Excel files** → reads only from model_output.json
- **Read Phase 2 raw data** → reads only from model_output.json

## Input Requirements

### Required File

| File | Path | What It Provides |
|------|------|-----------------|
| `model_output.json` | `data-base/companies/{TICKER}/model/model_output.json` | ALL financial data: historical, projected, DCF EV, comps multiples, assumptions, metadata |

### Required Fields in model_output.json

```
metadata.ticker
metadata.company_type
metadata.price_at_model
metadata.shares_outstanding_mm

dcf.scenarios.bear.enterprise_value
dcf.scenarios.base.enterprise_value
dcf.scenarios.bull.enterprise_value
dcf.wacc
dcf.terminal_growth_rate

projected.balance_sheet.long_term_debt (latest year)
projected.balance_sheet.current_debt (latest year)
projected.balance_sheet.cash (latest year)
```

### Optional Fields (used if present)

```
comps.multiples.{metric}.peer_median
comps.multiples.{metric}.implied_price

dcf.scenarios.{case}.wacc
dcf.scenarios.{case}.terminal_growth

assumptions.scenarios.{case}.revenue_growth
assumptions.scenarios.{case}.ebitda_margin

sector_benchmarks.*
```

### Data Priority (CRITICAL)

`model_output.json` is the **SINGLE SOURCE** for all numbers. Never:
- Read from the Excel workbook
- Read from Phase 2 raw_data/ files
- Use WebSearch for financial data that should be in model_output.json

If a required field is missing from model_output.json, flag it and stop — do not silently substitute web-sourced data.

---

## Valuation Process (4 Steps)

### Step 1: EV-to-Equity Bridge

For each DCF scenario (Bear / Base / Bull), convert Enterprise Value to implied share price:

```
Enterprise Value           (from model_output.json -> dcf.scenarios.{case}.enterprise_value)
(-) Total Debt             (= long_term_debt + current_debt, from projected balance sheet latest year)
(+) Cash                   (from projected balance sheet latest year)
= Net Debt                 (= Total Debt - Cash)
(-) Minority Interest      (from balance sheet, 0 if absent — always show the line item)
(-) Preferred Equity       (from balance sheet, 0 if absent — always show the line item)

Equity Value = Enterprise Value - Net Debt - Minority Interest - Preferred Equity
Implied Price = Equity Value / Shares Outstanding (metadata.shares_outstanding_mm)
```

**Completeness rule:** Always show minority interest and preferred equity in the bridge, even when they are zero. This makes the bridge auditable and prevents assumptions from being silently hidden.

**Net Debt Calculation (CRITICAL — common error source):**
- Total Debt = `long_term_debt` + `current_debt` (BOTH components required, not just LT debt)
- Net Debt = Total Debt - Cash
- If Net Debt > 0: subtract from EV (reduces equity value)
- If Net Debt < 0 (net cash): subtracting a negative adds to EV — common for tech companies
- Always show Total Debt, Cash, and Net Debt separately in output for auditability
- Cross-check: Net Debt / EBITDA ratio should be reasonable (< 5x for most companies)

Produce a table:

| Scenario | Enterprise Value ($M) | Net Debt ($M) | Equity Value ($M) | Shares (M) | Implied Price | vs Current |
|----------|----------------------|---------------|-------------------|------------|--------------|------------|
| Bear     | X | X | X | X | $XX.XX | -XX% |
| Base     | X | X | X | X | $XX.XX | +XX% |
| Bull     | X | X | X | X | $XX.XX | +XX% |

**Net Debt Handling:**
- If Net Debt > 0: subtract from EV (reduces equity value)
- If Net Debt < 0 (net cash): add to EV (increases equity value) — common for tech companies
- Always show the sign explicitly in output

### Step 2: Sensitivity Analysis

Build two sensitivity matrices showing **Implied Price** (not Enterprise Value):

**Table 1: WACC vs Terminal Growth Rate**
- 5x5 grid
- WACC range: base WACC ± 2pp (e.g., 9%-13% if base is 11%)
- Terminal growth range: base TG ± 1pp (e.g., 1.5%-3.5% if base is 2.5%)
- Each cell = full EV recalculation for that WACC/TG combo → equity bridge → implied price

**Table 2: Revenue Growth vs EBITDA Margin**
- 5x5 grid
- Revenue growth range: base ± 2pp
- EBITDA margin range: base ± 2pp
- Each cell = implied price based on adjusted projections

Both tables are stored in `valuation_summary.json` as matrices. If adding to Excel, place in a new **Valuation** tab.

**Highlight the base case cell** in each table (bold or colored border).

### Step 3: Method Weighting & Target Price

#### 3a. Gather All Implied Prices

From DCF (Step 1):
- Bear implied price
- Base implied price
- Bull implied price

From Comps (if available in model_output.json):
- Per-multiple implied prices (e.g., EV/EBITDA → $XX, P/E → $XX, EV/Revenue → $XX)

#### 3b. Route by Company Type

Read `metadata.company_type` and apply the appropriate method weights:

| Company Type | DCF Weight | Comps Weight | Other Methods |
|-------------|-----------|-------------|---------------|
| `mature_value` | 40-50% | 30-40% | DDM 10-20% |
| `growth` | 20-30% | 40-50% (EV/Rev, EV/GP) | — |
| `reit` | 30-40% (AFFO-based) | 30-40% (P/FFO, P/AFFO) | NAV 20-30% |
| `cyclical` | 30-40% (normalized) | 40-50% (normalized EV/EBITDA) | — |
| `financial` | 20-30% (DDM) | 40-50% (P/TBV, P/E) | Excess capital 10-20% |
| `pre_revenue` | 20-30% (scenario-weighted) | 40-50% (comparable txns) | Pipeline/rNPV 20-30% |
| `platform` | 25-35% | 40-50% (EV/Rev, EV/GMV) | Unit econ 10-20% |
| `conglomerate` | 20-30% | 20-30% | SOTP 40-60% |
| `distressed` | 10-20% | 10-20% | Recovery 40-50%, Liquidation 10-20% |
| `subscription_media` | 30-40% | 30-40% (EV/Sub) | Content value 10-20% |

**Method Applicability Checks (run BEFORE weighting):**

Not all methods are appropriate for all companies. Check before assigning weight:

| Method | Applicable When | NOT Applicable When | Action if N/A |
|--------|----------------|--------------------|----|
| DDM | Dividend yield > 2% AND stable/growing payout | Dividend yield < 2% OR irregular payouts | Exclude from weighting, note as cross-check only |
| NAV | REITs, asset-heavy companies | Asset-light, services companies | Exclude |
| EV/Revenue | Pre-revenue or high-growth (revenue < breakeven) | Mature profitable companies (use EV/EBITDA instead) | Exclude or reduce weight |
| P/E | Profitable companies | Negative earnings | Exclude |
| SOTP | Conglomerates with distinct segments | Single-segment companies | Exclude |

**Example:** Apple pays a 0.39% dividend yield → DDM is NOT appropriate as a weighted method. Include it as a cross-check only ($16-26/share), but do NOT give it 20% weight. Redistribute to DCF and Comps.

If comps data is not available, DCF gets 100% weight. Document the weighting rationale.

#### 3c. Calculate Weighted Target Price

For each scenario:
```
Scenario Price = (DCF Implied × DCF Weight) + (Comps Implied × Comps Weight) + ...
```

Then scenario-weight to get final target:
```
Target Price = (Bear Price × 25%) + (Base Price × 50%) + (Bull Price × 25%)
```

**Scenario range check:** The spread between Bear and Bull should be meaningful — at least 30-40% of the base price. If Bear and Bull are clustered within ~15% of each other, you're only varying operating assumptions while holding the multiple framework rigid. In the bull case, consider whether a partial multiple re-rating is plausible (e.g., market sustains a premium P/E instead of compressing fully to peer median). In the bear case, consider whether multiples compress beyond peer median (e.g., de-rating to ex-growth hardware levels).

#### 3d. Determine Rating

Calculate upside/downside vs current price:
```
Upside = (Target Price / Current Price) - 1
```

Rating thresholds by company type:

| Company Type | Strong Buy | Buy | Hold | Sell | Strong Sell |
|-------------|-----------|-----|------|------|-------------|
| `mature_value` | >20% | >10% | ±10% | <-10% | <-20% |
| `growth` | >30% | >15% | ±15% | <-15% | <-30% |
| `reit` | >20% | >10% | ±10% | <-10% | <-20% |
| Default | >25% | >15% | ±15% | <-15% | <-25% |

### Step 4: Investment Thesis (FEV Framework)

Build a deep, quantified thesis using the Fundamentals / Expectations / Valuation framework. Each section gets an explicit rating and substantive analysis — not just bullet lists.

**The difference between a good thesis and a weak one:** A weak thesis lists "strong brand" as a strength and "regulatory risk" as a concern. A good thesis says "90%+ iPhone retention rate and $85B Services run rate create switching costs that lock in 2.2B active devices" and "EU DMA enforcement could force 50% commission reduction, reducing Services gross profit by $8-15B annually." Every claim should be grounded in a number from model_output.json or a verifiable fact.

**F — Fundamentals** (rating: STRONG / NEUTRAL / WEAK):
- Business quality with letter grade (A+ through C): moat, competitive position, ecosystem lock-in
- Key strengths — each quantified (retention rates, ROIC, FCF conversion, market share)
- Key concerns — each quantified (revenue concentration %, growth deceleration, regulatory exposure $)
- Financial health with letter grade: revenue CAGR, margin trends vs peers, FCF conversion ratio, leverage trend
- Balance sheet: if discussing deleveraging, ALWAYS specify type (debt repayment vs EBITDA growth) and show absolute debt figures alongside the ratio
- Source: model_output.json historical + projected data

**E — Expectations** (rating: UNDERPRICED / FAIR / OVERPRICED):
- What's priced in: reverse-engineer current price → implied perpetuity growth, implied P/E vs peer median, implied FCF yield vs fair range (4-7%), implied EV/EBITDA premium
- Upside catalysts (minimum 3): each with timing, probability (LOW/MEDIUM/HIGH), and quantified financial impact
- Downside catalysts (minimum 3): same format — every impact must be in dollars or basis points
- Source: assumptions scenarios, current price vs DCF implied, comps peer positioning

**V — Valuation** (rating: UNDERVALUED / FAIR / OVERVALUED):
- DCF range (Bear to Bull) with probability-weighted result
- Comps positioning — per-multiple implied prices, premium/discount context
- Blended target with method contributions shown explicitly
- Margin of safety: target vs current, DCF base vs current, comps vs current
- Valuation gap decomposition: WHY does DCF ≠ market price? List 3-4 possible explanations and assess which is most likely
- Sensitivity insight: what's the most optimistic value the sensitivity matrix produces? Does it reach current price?

**Additional required sections in thesis.json:**
- `why_market_may_be_right` (MANDATORY, minimum 3): concrete bull arguments the market is pricing, each with evidence and your counterargument. A purely one-sided thesis lacks credibility — engaging counterarguments actually strengthens the case. This was the single most impactful improvement identified in external review.
- `key_risks` (minimum 4): each with probability × impact rating and 2-3 sentence quantified description
- `monitoring_items` (minimum 6): each with metric, current_value, bullish_trigger, bearish_trigger, frequency, and data source
- `scenarios_detail`: Bull/Base/Bear with 5 specific key points each, probability, and implied P/E
- `conviction`: HIGH/MEDIUM/LOW — must match the conviction field in valuation_summary.json

**ROIC consistency rule:** If you cite ROIC, define how it was calculated (NOPAT / Invested Capital) and use the same definition in both valuation_summary.json and thesis.json. For companies with negative working capital (like Apple), ROIC is sensitive to how invested capital is defined — document your choice.

---

## Output Files

### 1. valuation_summary.json

```json
{
  "metadata": {
    "ticker": "{TICKER}",
    "company_name": "...",
    "company_type": "...",
    "valuation_date": "YYYY-MM-DD",
    "current_price": 0.00,
    "shares_outstanding_mm": 0.0
  },
  "target_price": 0.00,
  "current_price": 0.00,
  "upside_pct": 0.0,
  "rating": "BUY|HOLD|SELL",
  "rating_rationale": "2-3 sentence explanation: why this rating at this price, what would change it. Reference the key numbers (premium to target, DCF vs market, comps positioning).",

  "ev_to_equity_bridge": {
    "net_debt_components": {
      "cash_and_equivalents": 0,
      "current_debt": 0,
      "long_term_debt": 0,
      "total_debt": 0,
      "net_debt": 0,
      "minority_interest": 0,
      "preferred_equity": 0
    },
    "scenarios": {
      "bear": {
        "enterprise_value": 0,
        "less_net_debt": 0,
        "equity_value": 0,
        "shares_outstanding_mm": 0.0,
        "implied_price_per_share": 0.00
      },
      "base": { "...": "same structure" },
      "bull": { "...": "same structure" }
    }
  },

  "methods": {
    "dcf_ufcf": {
      "implied_price": 0.00,
      "weight": 0.0,
      "methodology": "Brief description of DCF approach and key parameters",
      "wacc_base": 0.0,
      "terminal_growth_base": 0.0,
      "terminal_value_pct_ev": 0.0,
      "scenario_detail": {
        "bear": { "implied_price": 0.00, "wacc": 0.0, "terminal_growth": 0.0, "probability": 0.25, "key_assumptions": "..." },
        "base": { "implied_price": 0.00, "wacc": 0.0, "terminal_growth": 0.0, "probability": 0.50, "key_assumptions": "..." },
        "bull": { "implied_price": 0.00, "wacc": 0.0, "terminal_growth": 0.0, "probability": 0.25, "key_assumptions": "..." }
      }
    },
    "comps_ev_ebitda": {
      "implied_price": 0.00,
      "weight": 0.0,
      "peer_median_multiple": 0.0,
      "company_current_multiple": 0.0,
      "premium_to_peers_pct": 0.0,
      "methodology": "Brief description"
    },
    "comps_pe": { "...": "same structure as comps_ev_ebitda" },
    "comps_ev_revenue": { "...": "same structure, lower weight for mature companies" }
  },
  "method_weighting_rationale": "Explain why each method got its weight. If a method was excluded (e.g., DDM for low-yield stocks), explain why and what it shows as a cross-check.",

  "blended_valuation": {
    "dcf_contribution": { "price": 0.00, "weight": 0.0, "weighted_value": 0.00 },
    "comps_ev_ebitda_contribution": { "price": 0.00, "weight": 0.0, "weighted_value": 0.00 },
    "comps_pe_contribution": { "price": 0.00, "weight": 0.0, "weighted_value": 0.00 },
    "total_blended_price": 0.00,
    "sum_of_weighted_values": 0.00
  },

  "scenarios": {
    "bear": {
      "price": 0.00,
      "probability": 0.25,
      "upside_from_current": 0.0,
      "key_driver": "2-3 sentences: what scenario assumes for revenue, margins, multiples",
      "ev_implied": 0,
      "pe_implied": "XXx on forward EPS"
    },
    "base": { "...": "same structure" },
    "bull": { "...": "same structure" }
  },

  "sensitivity": {
    "wacc_vs_terminal_growth": {
      "description": "Implied share price ($) at various WACC / terminal growth combos",
      "wacc_range": [0.09, 0.10, 0.11, 0.12, 0.13],
      "tg_range": [0.015, 0.02, 0.025, 0.03, 0.035],
      "matrix": [["5x5 grid of implied prices"]],
      "current_price_reference": 0.00,
      "note": "Key insight — e.g., 'no combination produces a value above current price' or 'base case is well-supported across the range'"
    },
    "rev_growth_vs_ebitda_margin": {
      "description": "Implied share price ($) at various revenue growth / EBITDA margin combos",
      "rev_range": [0.03, 0.04, 0.05, 0.06, 0.07],
      "margin_range": [0.30, 0.32, 0.34, 0.36, 0.38],
      "matrix": [["5x5 grid of implied prices"]],
      "current_price_reference": 0.00,
      "note": "Key insight from the matrix"
    }
  },

  "sanity_checks": {
    "implied_perpetuity_growth": {
      "value": "X%",
      "threshold": "Should be < nominal GDP (4-4.5%)",
      "assessment": "PASS|FAIL — explanation"
    },
    "fcf_yield_at_current_price": {
      "value": "X%",
      "fair_range": "4-7% for quality mature companies",
      "assessment": "PASS|FAIL — explanation"
    },
    "terminal_value_pct_ev": {
      "value": "X%",
      "threshold": "50-70% for standard DCF",
      "assessment": "PASS|FAIL"
    },
    "wacc_range_check": {
      "value": "X%",
      "acceptable_range": "8-14%",
      "assessment": "PASS|FAIL"
    },
    "interest_coverage": {
      "ratio": 0.0,
      "assessment": "PASS|FAIL — context"
    },
    "net_debt_to_ebitda": {
      "ratio": 0.0,
      "assessment": "PASS|FAIL — context"
    },
    "max_sensitivity_vs_current": {
      "max_value_in_wacc_tg_matrix": 0.00,
      "current_price": 0.00,
      "assessment": "Does even the most optimistic sensitivity cell justify the current price?"
    }
  },

  "wacc_decomposition": {
    "risk_free_rate": 0.0,
    "equity_risk_premium": 0.0,
    "beta": 0.0,
    "cost_of_equity": 0.0,
    "pre_tax_cost_of_debt": 0.0,
    "tax_rate": 0.0,
    "after_tax_cost_of_debt": 0.0,
    "debt_weight": 0.0,
    "equity_weight": 0.0,
    "wacc": 0.0,
    "note": "Justify if WACC seems high/low for the company's credit quality and leverage"
  },

  "ddm_cross_check": {
    "included_in_weighting": false,
    "implied_price": 0.00,
    "assessment": "Why DDM is/isn't appropriate and what it tells us"
  },

  "current_trading_multiples": {
    "ev_ebitda_ttm": 0.0,
    "pe_ttm": 0.0,
    "pe_fwd": 0.0,
    "ev_revenue": 0.0,
    "fcf_yield_pct": 0.0,
    "dividend_yield_pct": 0.0
  },

  "conviction": "HIGH|MEDIUM|LOW",

  "company_type_specific": {},
  "sector_context": {}
}
```

**Why this structure matters**: The baseline (no skill) naturally produced `rating_rationale`, `sanity_checks`, `blended_valuation` breakdowns, and `ddm_cross_check` because these are what a thoughtful analyst includes. The schema above ensures these are always present, not optional.

**Dynamic `methods` keys by company_type:**
- `mature_value`: `dcf_ufcf`, `comps_ev_ebitda`, `comps_pe`, `comps_ev_revenue` (DDM as cross-check only if yield < 2%)
- `growth`: `dcf_ufcf`, `comps_ev_revenue`, `comps_ev_gp` (EV/Revenue focus)
- `reit`: `dcf_affo`, `comps_p_ffo`, `comps_p_affo`, `nav`
- `financial`: `ddm`, `comps_p_tbv`, `comps_pe`, `excess_capital`
- `conglomerate`: `sotp`, `dcf_ufcf`, `comps`
- Others: adapt based on company-types/{type}.md

**Key rule for `methods`**: Each comps multiple gets its own key and weight (not a single "comps" bucket). This makes the blended valuation transparent and auditable — the reader can see exactly what each multiple contributes to the target price.

### 2. thesis.json

The thesis is the analytical document that explains the "why" behind the numbers. It must be deep enough to stand on its own as an investment case — not just a summary card with bullet points. Each FEV section gets an explicit rating and substantive analysis with quantified claims.

```json
{
  "metadata": {
    "ticker": "{TICKER}",
    "company_name": "...",
    "company_type": "...",
    "thesis_date": "YYYY-MM-DD",
    "current_price": 0.00,
    "target_price": 0.00,
    "rating": "BUY|HOLD|SELL"
  },

  "key_phrase": "Single sentence capturing the core thesis — the one line an analyst would remember. Example: 'World-class business at a price that requires perpetual premium growth the mature cycle cannot deliver.'",

  "fev_framework": {
    "fundamentals": {
      "assessment": "STRONG|NEUTRAL|WEAK",
      "business_quality": {
        "score": "A+|A|B+|B|C+|C",
        "summary": "2-3 sentences on moat, competitive position, ecosystem",
        "key_strengths": [
          "Each strength is specific and quantified where possible (e.g., '90%+ retention rate', '$85B Services run rate', '95% ROIC')"
        ],
        "key_concerns": [
          "Each concern is specific (e.g., 'replacement cycles lengthening to 4+ years', 'China ~18% of revenue faces regulatory headwinds')"
        ]
      },
      "financial_health": {
        "score": "A+|A|B+|B|C+|C",
        "revenue_trend": "Revenue trajectory with CAGR, growth drivers/drags",
        "profitability": "Margin levels and trends (gross, EBITDA, net) with peer context",
        "cash_flow": "FCF level, conversion ratio, projection trajectory",
        "balance_sheet": "Net debt, leverage trend, EXPLAIN deleveraging type (debt repayment vs EBITDA growth)",
        "capital_return": "Buyback pace, dividend yield, payout ratio, primary return mechanism"
      }
    },

    "expectations": {
      "assessment": "UNDERPRICED|FAIR|OVERPRICED",
      "what_is_priced_in": {
        "implied_perpetuity_growth": "What growth rate does the current EV require in perpetuity? Compare to nominal GDP ceiling (4-4.5%)",
        "implied_ev_ebitda": "Current multiple vs peer median — what premium is the market assigning?",
        "implied_pe": "Same analysis for P/E",
        "implied_fcf_yield": "Current FCF yield vs fair range (4-7% for quality mature). What does this imply about duration?"
      },
      "catalysts_upside": [
        {
          "catalyst": "Name",
          "description": "What and why it matters",
          "timing": "2026-2027",
          "probability": "LOW|MEDIUM|HIGH",
          "impact": "Quantified: '$30-50B revenue impact' or '200-300bps margin expansion' — NOT vague 'could be positive'"
        }
      ],
      "catalysts_downside": [
        {
          "catalyst": "Name",
          "description": "What and why it matters",
          "timing": "2026-2028",
          "probability": "LOW|MEDIUM|HIGH",
          "impact": "Quantified: 'could reduce Services gross profit by $8-15B annually' — NOT vague 'regulatory pressure'"
        }
      ]
    },

    "valuation": {
      "assessment": "UNDERVALUED|FAIR|OVERVALUED",
      "dcf_range": { "bear": 0.00, "base": 0.00, "bull": 0.00, "probability_weighted": 0.00 },
      "comps_range": {
        "ev_ebitda_implied": 0.00,
        "pe_implied": 0.00,
        "ev_revenue_implied": 0.00,
        "weighted_average": 0.00
      },
      "blended_target": 0.00,
      "margin_of_safety": {
        "target_vs_current": -0.0,
        "dcf_base_vs_current": -0.0,
        "comps_weighted_vs_current": -0.0,
        "assessment": "Positive/negative margin of safety with context"
      },
      "valuation_gap_decomposition": {
        "total_gap": "Current price ($X) vs target ($Y) — quantify the gap in $ and %",
        "dcf_gap": "What DCF base implies about the market's premium over fundamental value",
        "comps_gap": "What comps imply — is the company expensive even vs peers?",
        "interpretation": "Which of these explanations is most likely: (a) WACC too high, (b) growth too conservative, (c) market assigns a premium not captured in DCF, (d) stock is genuinely over/undervalued"
      }
    }
  },

  "scenarios_detail": {
    "bull_case": {
      "price_target": 0.00,
      "probability": 0.25,
      "pe_implied": "XXx on forward EPS",
      "key_points": ["5 specific bullet points describing what must happen for this scenario"]
    },
    "base_case": {
      "price_target": 0.00,
      "probability": 0.50,
      "pe_implied": "XXx on forward EPS",
      "key_points": ["5 specific bullet points"]
    },
    "bear_case": {
      "price_target": 0.00,
      "probability": 0.25,
      "pe_implied": "XXx on forward EPS",
      "key_points": ["5 specific bullet points"]
    }
  },

  "key_risks": [
    {
      "risk": "Name",
      "probability": "LOW|MEDIUM|HIGH",
      "impact": "LOW|MEDIUM|HIGH",
      "description": "2-3 sentences with quantified impact (e.g., '50% commission reduction could reduce annual Services gross profit by $8-15B')"
    }
  ],

  "why_market_may_be_right": [
    "3-5 concrete bull arguments the market is pricing. For each: the argument, the evidence supporting it, and your counterargument for why it doesn't fully justify the premium. This section is MANDATORY — a purely one-sided thesis lacks credibility."
  ],

  "monitoring_items": [
    {
      "metric": "What to track",
      "current_value": "Latest actual value",
      "bullish_trigger": "Threshold that would weaken the thesis",
      "bearish_trigger": "Threshold that would strengthen the thesis",
      "frequency": "Quarterly|Monthly|Event-driven",
      "data_source": "Where to find the data (e.g., 'Apple earnings, IDC shipment estimates')"
    }
  ],

  "conviction": "HIGH|MEDIUM|LOW — must match conviction in valuation_summary.json"
}
```

**Thesis depth requirements:**
- `key_phrase`: 1 sentence. If you can't summarize the thesis in one sentence, you don't understand the thesis yet.
- `catalysts_upside` and `catalysts_downside`: Minimum 3 each. Every catalyst MUST have a quantified `impact` (dollars, basis points, or percentage). Vague impacts like "could be positive" or "regulatory pressure" are not acceptable.
- `monitoring_items`: Minimum 6 items. Each must have a concrete `threshold` that tells the reader when to act, not just what to watch.
- `valuation_gap_decomposition`: Always explain WHY DCF ≠ market price. The decomposition forces you to articulate whether the gap is a modeling choice, a market inefficiency, or a legitimate premium.
- `key_risks`: Minimum 4. Each risk gets a probability × impact assessment and a quantified description.

### 3. {TICKER}_thesis.md (human-readable)

This is the document a portfolio manager reads. It must be self-contained, substantive (2000+ words), and mirror the depth of thesis.json in narrative form.

```markdown
# {COMPANY} ({TICKER}) — Investment Thesis

**Rating: {RATING} | Target: ${XX.XX} | Current: ${XX.XX} | Upside: {XX%}**

> {key_phrase from thesis.json}

## At a Glance
| Metric | Value |
|--------|-------|
| Rating | {RATING} (scale: Strong Buy > +20%, Buy > +10%, Hold ±10%, Sell < -10%, Strong Sell < -20%) |
| Target Price | $XX.XX |
| Current Price | $XX.XX |
| Upside/Downside | XX% |
| DCF Range | Bear $XX – Base $XX – Bull $XX |
| Key Multiple | EV/EBITDA XXx current vs XXx fair |
| Top Bull Argument | {strongest counterargument — the one that could prove you wrong} |
| Top Bear Argument | {strongest thesis argument — lead with "killer stat" if applicable, e.g., "even our bull case is 48% below current price"} |

## Executive Summary
2-3 paragraph overview: what the company does, why the current valuation is wrong,
and what our target implies. **Lead with the most powerful stat** — if even the
bull case is well below (or above) current price, say that in the first sentence.

## Fundamentals Assessment: {STRONG|NEUTRAL|WEAK}

### Business Quality
Moat analysis, competitive position, ecosystem dynamics. Quantify strengths
(retention rates, ROIC, market share). Name specific risks.

### Financial Health
Revenue trend with CAGR, margin profile vs peers, FCF generation and conversion,
balance sheet strength. If discussing deleveraging, specify whether it's
debt-repayment-driven or EBITDA-growth-driven (show absolute debt figures).

## Expectations Assessment: {UNDERPRICED|FAIR|OVERPRICED}

### What's Priced In
Reverse-engineer what the current price implies: perpetuity growth rate,
implied FCF yield, premium to peers on EV/EBITDA and P/E.

### Upside Catalysts
Table or numbered list. Each catalyst gets timing, probability, and
QUANTIFIED financial impact (dollars or basis points, not "could be positive").

### Downside Catalysts
Same format. Quantify the damage.

## Valuation Assessment: {UNDERVALUED|FAIR|OVERVALUED}

### DCF Analysis
Bear/Base/Bull range with key assumptions for each.

### Comparable Company Analysis
Per-multiple implied prices, premium/discount to peers.

### Blended Target Price
Method weights with rationale. Show the math: each method's contribution.

### Valuation Gap
Why does DCF ≠ market price? Decompose the gap and assess which explanation
is most likely: modeling conservatism, market premium, or genuine mispricing.

## Why the Market May Be Right
3-5 concrete bull arguments the market is pricing. For EACH argument:
present it fairly, cite the supporting evidence, then explain your
counterargument for why it doesn't fully justify the current price.
This section is MANDATORY and significantly improves credibility.

## Scenarios
Bull/Base/Bear with 5 key points each, probability, and implied P/E.

## Key Risks
Top 5 risks with probability × impact assessment and quantified descriptions.

## What to Monitor
Table of 6-8 metrics with columns: Metric | Current Value | Bullish Trigger |
Bearish Trigger | Frequency | Data Source.

## Rating Scale
| Rating | Upside Threshold |
|--------|-----------------|
| Strong Buy | > +20% |
| Buy | > +10% |
| Hold | ±10% |
| Sell | < -10% |
| Strong Sell | < -20% |
```

---

## Excel Integration (Optional)

If the Excel workbook exists, add a **Valuation** tab with:

1. **EV-to-Equity Bridge** — 3-scenario table (Bear/Base/Bull)
2. **Method Summary** — DCF vs Comps implied prices with weights
3. **Target Price** — Weighted result with rating
4. **Sensitivity Tables** — Two 5x5 matrices

### Formatting (matches model-builder style)

| Element | Format |
|---------|--------|
| Tab color | Purple (#7030A0) |
| Header row | Dark blue fill (#1F3864), white font, Calibri 11pt bold |
| Title | "COMPANY (TICKER) — VALUATION SUMMARY", dark blue font, Calibri 14pt |
| Data cells | Calibri 10pt, right-aligned |
| Target price row | Bold, green fill (#C6EFCE) if BUY, red (#FFC7CE) if SELL |
| Sensitivity base case cell | Bold border, yellow highlight |
| Per-share values | `$#,##0.00` format |
| Percentages | `0.0%` format |
| Amounts in millions | `#,##0` format |

---

## Build Order

```
1. Read model_output.json — extract all required fields
2. Validate: company_type, DCF enterprise values, current price, shares
3. Step 1: EV-to-equity bridge (3 scenarios)
4. Step 2: Sensitivity matrices (WACC×TG, RevGrowth×Margin)
5. Step 3: Method weighting by company_type → target price → rating
6. Step 4: FEV thesis
7. Write valuation_summary.json
8. Write thesis.json + {TICKER}_thesis.md
9. (Optional) Add Valuation tab to Excel workbook
```

---

## Quality Gate

Valuation is complete when ALL of these pass:

**Structural checks:**
1. `valuation_summary.json` passes schema validation (all required fields non-null)
2. `thesis.json` has all three FEV sections with explicit ratings (STRONG/WEAK, UNDERPRICED/OVERPRICED, UNDERVALUED/OVERVALUED)
3. `{TICKER}_thesis.md` is 2000+ words with all sections populated
4. Sensitivity matrices are fully populated (25+ cells each)
5. Rating matches upside calculation direction (no BUY when target < current, no SELL when target > current)

**Analytical checks:**
6. `rating_rationale` is present and references specific numbers
7. `net_debt_components` shows all 5 fields (cash, current_debt, lt_debt, total_debt, net_debt)
8. `blended_valuation` shows each method's weighted contribution summing to target
9. `sanity_checks` section has 6+ checks with PASS/FAIL assessments
10. `method_weighting_rationale` explains why each method got its weight (and why excluded methods were excluded)

**Thesis depth checks:**
11. `catalysts_upside` and `catalysts_downside`: minimum 3 each, every impact is quantified ($, bps, or %)
12. `monitoring_items`: minimum 6 items with concrete thresholds, current values, and data sources
13. `key_risks`: minimum 4 with probability × impact
14. `valuation_gap_decomposition` explains why DCF ≠ market price
15. `why_market_may_be_right`: minimum 3 counterarguments with evidence and rebuttals
16. `wacc_decomposition` shows CAPM components (risk-free, ERP, beta, cost of debt, weights)
17. `conviction` matches between valuation_summary.json and thesis.json
18. Scenario spread: Bull - Bear ≥ 30% of base price (not too narrow)
19. Rating scale defined explicitly in thesis.md
20. All numbers trace back to model_output.json (no web-sourced overrides)

**BLOCKS Phase 9 (Report) on failure.**

---

## Error Handling

- Missing `dcf.scenarios` → STOP, cannot value without DCF output
- Missing `comps` → Proceed with DCF-only (100% weight), flag in thesis
- Missing `company_type` → Default to `mature_value`, flag in output
- Net debt calculation error → Total Debt MUST = long_term_debt + current_debt. Both are required. If current_debt field is missing, check for `short_term_debt`, `current_portion_of_debt`, or `notes_payable`. Never use only long_term_debt — this systematically understates debt.
- Implied price unreasonable (>5x or <0.1x current) → Flag, check inputs, do not suppress

---

## Sanity Checks

Run these before finalizing. Record results in `sanity_checks` section of valuation_summary.json with PASS/FAIL:

| # | Check | Condition | Action if Fail |
|---|-------|-----------|---------------|
| 1 | Target vs Current | 0.1x < target/current < 5x | Flag, review assumptions |
| 2 | Implied perpetuity growth | < nominal GDP (4-4.5%) | FAIL — model likely too optimistic. Report the implied rate and explain |
| 3 | FCF yield at current price | 4-7% for quality mature, 2-4% for growth | Report actual yield and compare to fair range |
| 4 | Terminal value / EV | 50-70% for standard DCF | Flag if outside range |
| 5 | WACC reasonableness | 8-14% for most companies | Flag if outside |
| 6 | Interest coverage | > 2x for investment grade | Flag debt service risk |
| 7 | Net Debt / EBITDA | < 5x for most companies | Flag leverage risk |
| 8 | DCF vs Comps gap | DCF implied within 50% of comps implied | Investigate divergence, explain in `valuation_gap_decomposition` |
| 9 | Max sensitivity vs current | Does the most optimistic sensitivity cell reach current price? | If no: "no combination of WACC/TG justifies current price" — powerful SELL signal. Report it. |
| 10 | Upside vs Rating | Rating matches upside thresholds | Fix rating or explain override |
| 11 | Method weights | Sum to 100% | Fix weights |
| 12 | Net debt components | Total Debt = LT Debt + Current Debt, Net Debt = Total Debt - Cash | If mismatch: fix the arithmetic |

**The most powerful sanity check is #9**: if even the most generous WACC + terminal growth combination in your sensitivity matrix can't reach the current stock price, that is a strong quantitative argument for overvaluation. Always compute this and report it explicitly in the sensitivity `note` field.
