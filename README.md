# Equity Research Brief Engine (ERB)

> Institutional-quality equity research briefs in minutes, not hours.

## Overview

ERB is an autonomous pipeline that generates institutional-grade equity research — the kind produced by JPMorgan, Goldman Sachs, or Morgan Stanley initiating coverage teams. Give it a ticker, and it produces a complete research package: company profile, business model decomposition, financial model (10-tab Excel), multi-method valuation, investment thesis, and a 30-50 page PDF report with 25-35 charts.

The system runs on Claude AI models via Claude Code. The pipeline specification lives in `equity-engine/` — 9 phases that transform a ticker symbol into a full research package stored in `data-base/companies/{TICKER}/`.

## Architecture

ERB has two layers:

- **Orchestration Layer** — 9 phase `SKILL.md` files that define WHAT to do, where data comes from, where to save results, and company-type-specific overrides
- **Execution Layer** — Anthropic Financial Services Plugin skills that define HOW to build models, generate charts, and assemble reports (copied from `github.com/anthropics/financial-services-plugins`)

```
                          ┌─────────────────────────────────────────────────────┐
                          │              Orchestration Layer                     │
                          │  equity-engine/phases/phase*/SKILL.md (9 files)    │
                          │  Data routing · Company type overrides · QA gates   │
                          └──────────────────────┬──────────────────────────────┘
                                                 │ delegates to
                          ┌──────────────────────▼──────────────────────────────┐
                          │               Execution Layer                       │
                          │       equity-engine/skills/ (7 skills)             │
                          │  3-statements · dcf-model · comps · check-model    │
                          │   deep-research · fred · market-research-reports    │
                          └─────────────────────────────────────────────────────┘

TICKER ──► Phase 1    Phase 2    Phase 3    Phase 4    Phase 5    Phase 6    Phase 7      Phase 8         Phase 9
           Research → Data     → MECE     → Industry → Analysis → Assumptions → Model  → Valuation     → Report
           ─────────  ─────────  ─────────  ─────────  ─────────  ──────────  ─────────  ──────────────  ──────────
           profile    financials business   industry   financial  3 scenario  10-tab     price target    25-35 charts
           research   peers      model      context    summary    assumptions Excel      FEV thesis      30-50p PDF
                      ratios                           risks      WACC                                   one-pager
                                                                                                        summary
```

**Lifecycle flows:**
- **Initial coverage:** `brief {TICKER}` → 1 → 2 → 3 → 4 → 5 → 6 → 7 → 8 → 9
- **Update (earnings/data refresh):** Phase 2 → 5 → 6 → 7 → 8 → 9 (Phase 3-4 outputs reused from prior run)

Phase 3 (MECE) and Phase 4 (Industry) are long-lived — run once, valid 1-3 years. Only re-run on M&A, strategic pivot, or industry disruption.

## Pipeline Phases

### Phase 1: Research

**What it does:** Creates company workspace, performs deep web research (10 required sections, 2000-5000 words), extracts structured profile with `company_type` classification.
**Trigger:** `brief {TICKER}`, `research {TICKER}`
**Inputs:** None (entry point). Uses web search, company IR, SEC filings.
**Outputs:** `profile.json`, `research.md`
**Quality Gate:** profile.json valid, research.md >= 2000 words with all 10 sections, >= 3 peer tickers

### Phase 2: Data Collection

**What it does:** Collects 5-year annual + 4-quarter IS/BS/CF data, calculates valuation/profitability/leverage ratios, gathers peer comparable metrics with percentile statistics.
**Trigger:** Auto after Phase 1, or `phase 2 {TICKER}`
**Inputs:** `profile.json` (for ticker, peer list)
**Outputs:** `raw_data/financials.json`, `raw_data/ratios.json`, `raw_data/peers.json`, `raw_data/metadata.json`
**Quality Gate:** financials >= 3 years, BS balances, >= 3 peers with EV/EBITDA

### Phase 3: Business Analysis (MECE)

**What it does:** Decomposes business model using MECE framework — revenue segments (product/geography/business unit), cost structure, competitive advantages (moat analysis). Long-lived output (1-3 years).
**Trigger:** Auto after Phase 2 (first run only), or `mece {TICKER}`
**Inputs:** `profile.json`, `research.md`, `raw_data/financials.json`
**Outputs:** `analysis/business_model.json`
**Quality Gate:** Segment percentages sum to 98-102% (single axis, no overlap), >= 2 segments, >= 1 competitive advantage

### Phase 4: Industry Context

**What it does:** Maps industry landscape — market size, growth rate, key players, barriers to entry, trends (with impact/timeframe), regulatory environment, and company positioning vs peers. Long-lived output (1-2 years).
**Trigger:** Auto after Phase 3 (first run only), or `industry {TICKER}`
**Inputs:** `profile.json`, `research.md`, `raw_data/peers.json`
**Outputs:** `analysis/industry_context.json`
**Quality Gate:** market_position defined, >= 3 industry trends, peer positioning filled

### Phase 5: Analysis

**What it does:** Quantitative analysis of financial trends (growth rates, margins, returns, leverage trajectory), earnings quality assessment, and structured risk framework (5+ categorized risks with severity/probability/mitigation).
**Trigger:** Auto after Phase 2, or `analyze {TICKER}`
**Inputs:** `raw_data/financials.json`, `raw_data/ratios.json`, `raw_data/peers.json`
**Outputs:** `analysis/financial_summary.json`, `analysis/risk_assessment.json`
**Quality Gate:** financial_summary complete, risk_assessment has >= 5 risks

### Phase 6: Assumptions

**What it does:** Builds 3 scenario assumption sets (conservative/base/optimistic) for the DCF model. Each scenario has explicit revenue growth, margins, capex, D&A, working capital, tax rate, WACC breakdown, and terminal growth — all with data-driven rationale.
**Trigger:** Auto after Phase 5, or `assumptions {TICKER}`
**Skills:** 6 skills — baseline extraction, WACC calculation, 3 scenario builders, cross-scenario validation
**Inputs:** `analysis/financial_summary.json`, `raw_data/financials.json`, `raw_data/ratios.json`, `raw_data/peers.json`
**Outputs:** `assumptions/baseline.json`, `assumptions/conservative.json`, `assumptions/base.json`, `assumptions/optimistic.json`
**Quality Gate:** Cross-scenario validation passed, WACC 5-15%, terminal growth < WACC

### Phase 7: Build Model

**What it does:** Builds IB-grade 10-tab Excel model with live formulas (blue inputs, black formulas, green cross-sheet links). Delegates to Anthropic Financial Services plugins for 3-statement build, DCF with sensitivity tables, and comparable company analysis. Company type overrides adapt IS structure, comps multiples, and DCF methodology.
**Trigger:** Auto after Phase 6, or `build model {TICKER}`
**Skills used:** `skills/3-statements/` (Step 1), `skills/dcf-model/` (Step 2), `skills/comps-analysis/` (Step 3), `skills/check-model/` (Step 4), plus ERB-native Cover + Football Field (Step 5) and Assumptions tab (Step 6)
**Inputs:** `raw_data/financials.json`, `raw_data/peers.json`, `profile.json`, `assumptions/*.json`, `analysis/business_model.json`
**Outputs:** `model/{TICKER}_model.xlsx` (10 tabs: Cover, Assumptions, IS, BS, CF, DCF, Comps, Sensitivity, Football Field, Validation)
**Quality Gate:** check-model 0 Critical + validate_dcf.py pass (terminal_growth < WACC, WACC 5-20%, TV 40-80% of EV). **Blocks Phase 8 on failure.**

### Phase 8: Valuation & Thesis

**What it does:** Valuation reconciliation — extracts implied prices from DCF and Comps tabs, applies analyst-judgment method weighting, calculates probability-weighted target price, assigns BUY/HOLD/SELL rating. Then formulates investment thesis using FEV framework (Fundamentals / Expectations / Valuation) with bull/base/bear cases, catalysts, risks, and monitoring items.
**Trigger:** Auto after Phase 7, or `valuation {TICKER}`
**Skills used:** `skills/initiating-coverage/references/task3-valuation.md` (Step 1), `skills/initiating-coverage/references/valuation-methodologies.md` (sanity checks). Step 2 (FEV thesis) is ERB-native.
**Inputs:** `model/{TICKER}_model.xlsx`, `profile.json`, `analysis/*.json`, `assumptions/*.json`
**Outputs:** `valuation/valuation_summary.json`, `valuation/thesis.json`, `outputs/{TICKER}_thesis.md`
**Quality Gate:** Price target present, rating consistent with upside (>15% = BUY, ±15% = HOLD, <-15% = SELL), sanity checks pass

### Phase 9: Report & Charts

**What it does:** Generates 25-35 publication-ready charts (300 DPI), assembles 30-50 page institutional report with inline charts, and produces summary outputs (5-line machine-readable summary + 1-page executive PDF).
**Trigger:** Auto after Phase 8, or `report {TICKER}`
**Skills used:** `skills/initiating-coverage/references/task4-chart-generation.md` (Step 1), `skills/initiating-coverage/references/task5-report-assembly.md` + `assets/report-template.md` + `assets/quality-checklist.md` (Step 2). Step 3 (summaries) is ERB-native.
**Inputs:** All prior outputs — `profile.json`, `analysis/*.json`, `model/{TICKER}_model.xlsx`, `valuation/*.json`, `outputs/{TICKER}_thesis.md`
**Outputs:** `outputs/charts/*.png`, `outputs/charts/chart_index.txt`, `outputs/{TICKER}_report.pdf`, `outputs/{TICKER}_summary.md`, `outputs/{TICKER}_one_pager.pdf`
**Quality Gate:** quality-checklist.md (30+ checks) — price target present, rating consistent, 4 mandatory charts render, >= 25 total charts, 300 DPI, >= 20 pages, all 10 sections present, disclaimer on last page

## Skills Reference

Skills in `equity-engine/skills/`:

| Skill | Source | Used In | What It Does |
|-------|--------|---------|-------------|
| `3-statements/` | Anthropic FSP | Phase 7 Step 1 | Builds IS/BS/CF tabs with 5yr historical + 5yr projected, linked formulas, IB formatting, balance checks, debt/PP&E/WC schedules |
| `dcf-model/` | Anthropic FSP | Phase 7 Step 2 | Builds DCF tab + Sensitivity tab — UFCF, mid-year convention, Gordon Growth + Exit Multiple terminal value, 3 scenario sections, 75-cell sensitivity tables |
| `comps-analysis/` | Anthropic FSP | Phase 7 Step 3 | Builds Comps tab — peer comparison with quartile stats, multiple implied valuations, Times New Roman 11pt, dark blue headers |
| `check-model/` | Anthropic FSP | Phase 7 Step 4 | Model audit — BS balance, cash tie-out, RE roll-forward, formula error scan, reasonableness checks, Issue Log with severity |
| `deep-research/` | K-Dense adapted | Phase 1, Phase 4 | 8-phase research pipeline (Scope→Plan→Retrieve→Triangulate→Synthesize→Critique→Refine→Package), 4 modes (quick/standard/deep/ultradeep), multi-source synthesis with citation tracking |
| `fred/` | K-Dense adapted | Phase 6 | FRED API access — macro indicators, WACC inputs (DGS10, BAMLC0A4CBBB), sector-specific series (REIT: MORTGAGE30US, COMREPUSQ159N) |
| `market-research-reports/` | K-Dense adapted | Phase 4 | Sector intelligence (TAM/SAM/SOM, Porter Five Forces, competitive landscape) → `data-base/sectors/{sector}/{sub_sector}/` with summary.json + industry.md + matplotlib charts |

These are execution-layer skills. Phase SKILL.md files provide orchestration (data routing, company type overrides, quality gates).

## Company Type System

The `company_type` field in `profile.json` drives model structure across Phase 7 (IS rows, comps multiples, DCF methodology) and Phase 8 (summary multiples).

| Type | Description | IS Overrides | Primary Multiples | Details |
|------|-------------|-------------|-------------------|---------|
| `mature_value` | Profitable, FCF-generating companies (KO, JNJ, PG) | Standard (Revenue → EBITDA → EBIT → NI) | EV/EBITDA, P/E, FCF Yield, Dividend Yield | See `company-types/mature_value.md` |
| `growth` | Fast-growing, may be unprofitable (SaaS, e-commerce) | Standard | EV/Revenue, EV/Gross Profit, Rule of 40 | See `company-types/growth.md` |
| `cyclical` | Commodity-driven, cyclical earnings (E&P, mining, chemicals) | Add Normalized EBITDA row (mid-cycle margin) | EV/EBITDA (norm), P/E (norm), Dividend Yield | See `company-types/cyclical.md` |
| `financial` | Banks, insurance, financial services | NII structure (Interest Income - Interest Expense), Provision for Credit Losses | P/B, P/TBV, ROE, NIM | See `company-types/financial.md` |
| `reit` | Real estate investment trusts | Add FFO/AFFO reconciliation | P/FFO, P/AFFO, Implied Cap Rate, FFO Yield | See `company-types/reit.md` |
| `pre_revenue` | Pre-revenue startups | Burn Rate, Cash Runway | EV/Revenue (forward), Per-User metrics | See `company-types/pre_revenue.md` |

## Company Types Architecture

Each company type has a dedicated profile in `data-base/company-types/{type}.md` — single source of truth for type-specific requirements across ALL phases.

When processing a company, every phase reads `profile.json → company_type` and loads the corresponding file for phase-specific overrides.

**Example: DLR (`company_type: reit`)**
- Phase 2 reads `reit.md` → collects FFO, AFFO, NOI, occupancy
- Phase 5 reads `reit.md` → calculates FFO payout, implied cap rate
- Phase 7 reads `reit.md` → adds FFO reconciliation to IS, uses P/FFO in comps, AFFO-based DCF

```
data-base/company-types/
├── mature_value.md  (KO, JNJ, MSFT)
├── growth.md        (SNOW, CRWD, SHOP)
├── cyclical.md      (FCX, CAT, NUE)
├── financial.md     (JPM, GS, V)
├── reit.md          (DLR, PLD, AMT)  ← detailed
└── pre_revenue.md   (early-stage)
```

To add a new type: create `{type}.md` following `README.md` template in `data-base/company-types/`.

## Data Structure

Complete file tree for one company after full pipeline execution:

```
companies/{TICKER}/
├── profile.json                         ← Company profile: ticker, name, sector, company_type, peers, market cap
├── research.md                          ← Deep research document (2000-5000 words, 10 sections)
│
├── raw_data/                            ← Phase 2: numerical data
│   ├── financials.json                  ← 5yr annual + 4Q IS/BS/CF
│   ├── ratios.json                      ← Valuation, profitability, leverage ratios (current + historical)
│   ├── peers.json                       ← Peer comparison data with percentile stats
│   └── metadata.json                    ← Collection sources, completeness, quality score
│
├── analysis/                            ← Phase 3-5: analytical outputs
│   ├── business_model.json              ← MECE decomposition: revenue segments, costs, moat (long-lived)
│   ├── industry_context.json            ← Industry landscape, trends, positioning (long-lived)
│   ├── financial_summary.json           ← Growth, profitability, leverage, earnings quality trends
│   └── risk_assessment.json             ← 5+ categorized risks with severity/probability/mitigation
│
├── assumptions/                         ← Phase 6: scenario assumptions
│   ├── baseline.json                    ← Historical baseline extracted from financial data
│   ├── conservative.json                ← Conservative scenario (bear case inputs)
│   ├── base.json                        ← Base scenario
│   └── optimistic.json                  ← Optimistic scenario (bull case inputs)
│
├── model/                               ← Phase 7: Excel model
│   └── {TICKER}_model.xlsx              ← 10-tab IB-grade model:
│                                           Tab 1: Cover (ticker, target, rating, key metrics)
│                                           Tab 2: Assumptions (3 columns, CHOOSE() selector)
│                                           Tab 3: Income Statement (5yr hist + 5yr proj)
│                                           Tab 4: Balance Sheet
│                                           Tab 5: Cash Flow Statement
│                                           Tab 6: DCF (3 scenarios, probability-weighted)
│                                           Tab 7: Comps (peer table + implied valuations)
│                                           Tab 8: Sensitivity (WACC×TG + Revenue×Margin grids)
│                                           Tab 9: Football Field (all methods, data table)
│                                           Tab 10: Validation (check results, issue log)
│
├── valuation/                           ← Phase 8: valuation outputs
│   ├── valuation_summary.json           ← All methods, weights, target price, rating, scenarios
│   └── thesis.json                      ← FEV thesis: fundamentals, expectations, valuation, cases
│
└── outputs/                             ← Phase 9: deliverables
    ├── charts/                          ← 25-35 publication-ready PNGs (300 DPI)
    │   ├── chart_01_investment_summary.png
    │   ├── ...
    │   ├── chart_32_valuation_football_field.png
    │   └── chart_index.txt              ← Chart manifest
    ├── {TICKER}_thesis.md               ← Human-readable investment thesis
    ├── {TICKER}_report.pdf              ← 30-50 page institutional report
    ├── {TICKER}_summary.md              ← 5-line machine-readable summary
    └── {TICKER}_one_pager.pdf           ← 1-page executive summary
```

## Quick Start

ERB runs entirely through Claude Code. No separate installation needed.

| Command | What it does |
|---------|-------------|
| `brief {TICKER}` | Full pipeline: Phase 1 → 9 |
| `phase 7 {TICKER}` | Single phase (requires prior phases complete) |
| `update {TICKER}` | Refresh: Phase 2 → 5 → 6 → 7 → 8 → 9 (reuses Phase 3-4) |

Claude Code installs Python packages (openpyxl, matplotlib, pandas, etc.) automatically as needed during execution.

### Data Sources

| Source | Used For | Setup |
|--------|----------|-------|
| **FMP MCP** (Financial Modeling Prep) | Phase 2: IS/BS/CF, ratios, peers — 253 tools via MCP | Add API key to `~/.claude/settings.json` under `mcpServers` |
| **FRED** (Federal Reserve) | Phase 6: WACC inputs, macro backdrop, sector indicators | Set `FRED_API_KEY` env var |
| **Company IR / Web search** | Phase 1 research, Phase 2 fallback | No setup required |

FMP MCP is the primary data source for Phase 2. Add to `~/.claude/settings.json`:
```json
"mcpServers": {
  "financial-modeling-prep": {
    "type": "sse",
    "url": "https://mcp.financialmodelingprep.com/sse?apikey=YOUR_FMP_API_KEY"
  }
}
```

## Project Structure

```
equity-research-engine/
├── equity-engine/                          # Pipeline specification
│   ├── phases/                             # 9 orchestration phases
│   │   ├── phase1-research/SKILL.md        # 3 skills: workspace, deep-dive, profile
│   │   ├── phase2-data/SKILL.md            # 4 skills: financials, ratios, peers, metadata
│   │   ├── phase3-mece/SKILL.md            # 4 skills: revenue, costs, moat, assembly
│   │   ├── phase4-industry/SKILL.md        # 5 skills: landscape, positioning, regulatory, M&A, assembly
│   │   ├── phase5-analysis/SKILL.md        # 2 skills: financial summary, risk assessment
│   │   ├── phase6-assumptions/SKILL.md     # 6 skills: baseline, WACC, 3 scenarios, validation
│   │   ├── phase7-model/SKILL.md           # 6 steps: 3-stmt, DCF, comps, check, cover, assumptions
│   │   ├── phase8-valuation/SKILL.md       # 2 steps: valuation reconciliation, FEV thesis
│   │   └── phase9-report/SKILL.md          # 3 steps: charts, report assembly, summary outputs
│   │
│   └── skills/                             # Execution layer
│       ├── 3-statements/                   # IS/BS/CF model builder (Anthropic FSP)
│       │   ├── SKILL.md
│       │   └── references/
│       │       ├── formatting.md
│       │       ├── formulas.md
│       │       └── sec-filings.md
│       ├── dcf-model/                      # DCF + Sensitivity builder (Anthropic FSP)
│       │   ├── SKILL.md
│       │   └── scripts/validate_dcf.py
│       ├── comps-analysis/SKILL.md         # Comparable company analysis (Anthropic FSP)
│       ├── check-model/SKILL.md            # Model audit and validation (Anthropic FSP)
│       ├── deep-research/SKILL.md          # Multi-source research pipeline
│       ├── fred/SKILL.md                   # FRED macroeconomic data
│       └── market-research-reports/        # Sector market intelligence
│           ├── SKILL.md
│           └── scripts/
│               └── generate_sector_charts.py  # matplotlib chart generator
│
├── data-base/                              # All data (per-company + sector)
│   ├── companies/{TICKER}/                 # Per-company data (gitignored)
│   │   └── ...                             # See Data Structure section above
│   │
│   ├── company-types/                      # Type-specific overrides per phase
│   │   ├── mature_value.md
│   │   ├── growth.md
│   │   ├── cyclical.md
│   │   ├── financial.md
│   │   ├── reit.md
│   │   └── pre_revenue.md
│   │
│   ├── company-registry/                   # Auto-populated company index
│   │   ├── README.md                       # Schema + auto-populate rules
│   │   └── registry.json                   # {TICKER: {name, type, sector, ...}}
│   │
│   └── sectors/                            # Shared sector intelligence
│       ├── {sector}/
│       │   ├── overview.md                 # Evergreen: KPIs, drivers, valuation norms
│       │   └── {sub_sector}/               # Point-in-time sector data (1yr validity)
│       │       ├── summary.json            # TAM/SAM/SOM, Porter, competitors, trends
│       │       ├── industry.md             # 5-section narrative (~250 lines)
│       │       └── charts/                 # 4-6 matplotlib PNGs (300 DPI)
│       └── ...                             # 28 sector folders pre-created
│
├── equity-pipeline/schemas/                # JSON schema contracts
│   ├── profile.schema.json
│   ├── financials.schema.json
│   ├── peers.schema.json
│   ├── risk_assessment.schema.json
│   ├── scenario.schema.json
│   ├── method_weights.schema.json
│   ├── valuation_summary.schema.json
│   ├── business_model.keys.md
│   ├── financial_summary.keys.md
│   └── valuation_summary.keys.md
│
├── reports/{TICKER}/                       # Final deliverables
│   ├── {TICKER}_report.pdf
│   ├── {TICKER}_one_pager.pdf
│   └── {TICKER}_summary.md
│
├── CLAUDE.md
├── README.md
├── BACKLOG.md
└── .gitignore
```

## Pipeline Runs

### Realty Income Corporation (O) — March 4, 2026

First full 9-phase pipeline run. Company type: `reit`.

| Output | Result |
|--------|--------|
| Rating | HOLD |
| Target Price | $64.17 |
| Current Price | $67.56 |
| Upside | -5.0% |
| DCF Base (AFFO) | $75.45 |
| P/FFO Comps | $55.38 |
| Bear / Base / Bull | $49.47 / $64.17 / $92.61 |
| Charts | 31 |
| Report Pages | 31 |
| Total Files | 55 |

Key thesis: quality premium (15.9x P/FFO vs 13.0x peer median) is justified by scale and A3/A- rating, but already priced in. Needs rate cuts to re-rate higher.

**Post-run fixes:** Root cause analysis identified 9 errors across 4 systemic patterns. 5 fixes applied to pipeline SKILL.md files — required rows checklist (Phase 7), data ordering contract (Phase 2/9), single source of truth (Phase 7/9), REIT guardrails (Phase 3/reit.md), schema key references (Phase 9). See BACKLOG.md for details.

## Credits

- **Execution skills:** [Anthropic Financial Services Plugins](https://github.com/anthropics/financial-services-plugins) (Apache 2.0)
- **Execution engine:** Claude Code
- **Pipeline design:** Warp Capital

## License

Internal Use Only — Warp Capital
