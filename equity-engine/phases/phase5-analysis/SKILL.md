# Phase 5: Analysis

**Goal:** Quantitative analysis: trends, earnings quality, risks.
**Frequency:** Every update (after Phase 2 data refresh).
**Quality Gate:** financial_summary complete, risk_assessment has >= 5 risks

## Trigger

Auto after Phase 2, or: "analyze {TICKER}", "phase 5 {TICKER}"

## Prerequisites

- `data-base/companies/{TICKER}/raw_data/financials.json`
- `data-base/companies/{TICKER}/raw_data/ratios.json`
- `data-base/companies/{TICKER}/raw_data/peers.json`
- `data-base/companies/{TICKER}/analysis/business_model.json` (optional, enriches)
- `data-base/companies/{TICKER}/analysis/industry_context.json` (optional, enriches)

**Company Type:** Check `profile.json → company_type`. Read `data-base/company-types/{company_type}.md` for type-specific KPIs and analysis requirements.

## Skills

### Skill 5.1: financial-summary

**Action:** From financials.json calculate trends and KPIs.
**Output:** `data-base/companies/{TICKER}/analysis/financial_summary.json`

```json
{
  "ticker": "CRGY",
  "calculated_at": "2026-03-03T12:00:00Z",
  "growth": {
    "revenue_cagr_3yr": 0.15,
    "revenue_cagr_5yr": 0.22,
    "ebitda_cagr_3yr": 0.18,
    "latest_yoy_revenue_growth": 0.08,
    "organic_vs_acquisition": "primarily acquisition-driven"
  },
  "profitability": {
    "gross_margin_current": 0.58,
    "gross_margin_trend": "expanding (+2pp over 3yr)",
    "ebitda_margin_current": 0.52,
    "ebitda_margin_trend": "expanding",
    "net_margin_current": 0.15,
    "roic": 0.09,
    "roic_vs_wacc": "ROIC slightly below WACC — concerning"
  },
  "cash_flow": {
    "fcf_mm": 1800,
    "fcf_yield": 0.31,
    "fcf_conversion": 0.65,
    "capex_pct_revenue": 0.18,
    "capex_trend": "declining as % of revenue"
  },
  "leverage": {
    "net_debt_ebitda": 2.1,
    "interest_coverage": 4.5,
    "debt_maturity_profile": "well-laddered, no near-term maturities",
    "deleveraging_pace": "0.5x/year"
  },
  "working_capital": {
    "nwc_pct_revenue": 0.03,
    "trend": "stable",
    "days_receivable": 45,
    "days_payable": 60
  },
  "earnings_quality": {
    "accruals_ratio": 0.02,
    "cffo_vs_net_income": 3.5,
    "one_time_items": "Acquisition costs in 2024",
    "assessment": "High quality — CFO consistently > Net Income"
  },
  "confidence": 0.85
}
```

**Calculations:**
- CAGR: `(latest/earliest)^(1/n) - 1`
- FCF conversion: `FCF / EBITDA`
- Capex intensity: `|Capex| / Revenue`
- Trends: compare latest year vs 3-year average

---

### Skill 5.2: risk-assessment

**Action:** Structured risk framework — each risk scored.
**Output:** `data-base/companies/{TICKER}/analysis/risk_assessment.json`

```json
{
  "ticker": "CRGY",
  "assessed_at": "2026-03-03T12:00:00Z",
  "risks": [
    {
      "category": "commodity",
      "risk": "WTI price collapse below $50",
      "probability": "medium",
      "impact": "high",
      "mitigation": "50% hedged, low breakeven at $45",
      "monitoring": "WTI spot price, futures curve",
      "threshold": "WTI < $55 sustained → downgrade to bear case"
    },
    {
      "category": "financial",
      "risk": "Leverage too high after acquisition",
      "probability": "medium",
      "impact": "medium",
      "mitigation": "FCF-funded deleveraging, no dividend until 1.5x",
      "monitoring": "Quarterly Net Debt/EBITDA",
      "threshold": "Net Debt/EBITDA > 2.5x → credit concern"
    },
    {
      "category": "operational",
      "risk": "Integration execution",
      "probability": "medium",
      "impact": "medium",
      "mitigation": "Experienced serial acquirer, proven playbook",
      "monitoring": "LOE per boe trend, production volumes",
      "threshold": "LOE > $10/boe or production decline > 5% → red flag"
    },
    {
      "category": "strategic",
      "risk": "Overvalued M&A — paying too much for next deal",
      "probability": "low",
      "impact": "high",
      "mitigation": "Board oversight, track record of discipline",
      "monitoring": "Announced deal metrics (EV/EBITDA paid)",
      "threshold": "Acquisition at > 5x EV/EBITDA → overpriced"
    },
    {
      "category": "regulatory",
      "risk": "New methane regulations increase compliance costs",
      "probability": "medium",
      "impact": "low",
      "mitigation": "Already investing in emissions reduction",
      "monitoring": "EPA rulemaking calendar",
      "threshold": "Compliance cost > 3% of revenue → material"
    }
  ],
  "risk_matrix_summary": {
    "high_impact_high_prob": [],
    "high_impact_low_prob": ["overvalued M&A"],
    "medium_medium": ["commodity risk", "leverage", "integration"],
    "low_impact": ["regulatory"]
  },
  "overall_risk_level": "moderate",
  "confidence": 0.75
}
```

**Risk categories:** commodity, financial, operational, strategic, regulatory, management, ESG.
**Validation:** >= 5 risks, at least 3 different categories.

## Validation

| Check | Rule | Severity |
|-------|------|----------|
| `financial_summary.json` exists | File present | ERROR |
| Revenue CAGR calculated | cagr_3yr or cagr_5yr present | ERROR |
| EBITDA margin present | ebitda_margin_current > 0 | WARNING |
| Earnings quality assessed | assessment field present | WARNING |
| `risk_assessment.json` exists | File present | ERROR |
| >= 5 risks | risks array length >= 5 | ERROR |
| >= 3 risk categories | distinct categories >= 3 | ERROR |
| Each risk has monitoring | monitoring field non-empty | WARNING |

## Output

| File | Description |
|------|-------------|
| `data-base/companies/{TICKER}/analysis/financial_summary.json` | Calculated financial metrics |
| `data-base/companies/{TICKER}/analysis/risk_assessment.json` | Structured risk framework |

## Next Phase

Phase 6 (Assumptions). Requires `financial_summary.json` + `peers.json`.
