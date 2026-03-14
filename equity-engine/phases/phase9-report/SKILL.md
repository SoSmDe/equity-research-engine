# Phase 9: Report & Charts — AUTHORITATIVE SPECIFICATION

> **THIS is the definitive spec for ERB pipeline report generation.**
> Do NOT use initiating-coverage plugin or any other task references.
> If instructions conflict, THIS file wins.

**Goal:** Generate charts + assemble final institutional report + summary outputs.
**Frequency:** After every valuation update.
**Quality Gate:** quality-checklist.md (30+ checks) must pass.

## Trigger

Auto after Phase 8, or: "report {TICKER}", "отчёт {TICKER}", "phase 9 {TICKER}"

## Prerequisites

**Company Type:** Check `profile.json → company_type`. Read `data-base/company-types/{company_type}.md` for type-specific report sections and chart requirements.

All prior outputs. Specifically:
- `data-base/companies/{TICKER}/model/model_output.json` (Phase 7 JSON contract — PRIMARY source for all financial numbers)
- `data-base/companies/{TICKER}/profile.json`
- `data-base/companies/{TICKER}/research.md`
- `data-base/companies/{TICKER}/analysis/business_model.json`
- `data-base/companies/{TICKER}/analysis/industry_context.json`
- `data-base/companies/{TICKER}/analysis/financial_summary.json`
- `data-base/companies/{TICKER}/analysis/risk_assessment.json`
- `data-base/companies/{TICKER}/valuation/valuation_summary.json`
- `data-base/companies/{TICKER}/valuation/thesis.json`
- `reports/{TICKER}/{TICKER}_thesis.md`
- `data-base/companies/{TICKER}/model/{TICKER}_model.xlsx` (Excel deliverable — NOT read by Phase 9)

## Skills

### Step 1: Chart Generation

**Engine:** `equity-engine/report/chart_builder.py` (10 data-driven chart types)

**What it does:**
- 25-35 PNG charts (300 DPI)
- matplotlib + seaborn + plotly
- 4 MANDATORY charts: Revenue by Product (stacked area), Revenue by Geography (stacked bar), DCF Sensitivity (heatmap), Valuation Football Field (horizontal bars)
- Chart categories: Investment Summary (1), Financial Performance (6), Company 101 (7), Competitive/Market (2), Scenario (2), Valuation (7)
- `chart_index.txt` manifest

**Chronological Axis Rule:** ALL time-series charts MUST have chronological X-axis (left = oldest, right = newest). Before plotting ANY time series, ALWAYS sort data by year ascending. This applies to both historical and projected data.

**Growth Rate Rule:** If calculating YoY growth from raw data, verify data is sorted chronologically BEFORE computing. Preferred: use pre-calculated growth rates from `financial_summary.json` (Phase 5 output) instead of re-calculating from raw financials.

**Data routing:**

| Input | Source | Path |
|-------|--------|------|
| Financial history | model_output.json | `$.historical` |
| Projections | model_output.json | `$.projections` |
| DCF results | model_output.json | `$.dcf` |
| Comps results | model_output.json | `$.comps` |
| Sensitivity matrix | model_output.json | `$.sensitivity` |
| Revenue splits | business_model.json | `$.revenue_segments` |
| Valuation summary | valuation_summary.json | `$.target_price`, `$.methods`, `$.scenarios` |
| Peers | raw_data/peers.json | `$.peers` |
| Industry | industry_context.json | (context for narrative) |

### Rule: ALL financial numbers come from model_output.json.
### Non-financial context (segments, risks, narrative) comes from analysis JSON files.

**Output:**
- `data-base/companies/{TICKER}/outputs/charts/chart_01_investment_summary.png` ... `chart_32_valuation_football_field.png`
- `data-base/companies/{TICKER}/outputs/charts/chart_index.txt`

---

### Step 2: Report Assembly

**Engine:** `equity-engine/report/report_builder.py` (main orchestrator)
**QA agent:** `.claude/agents/qa-reviewer.md` (30+ quality checks)

**What it does:**
- Institutional-grade initiation report (30-50 pages)
- Sections: Investment Thesis, Company Overview, Business Model, Industry Analysis, Financial Analysis, Valuation, Risk Assessment
- Charts embedded inline
- Disclaimer page

**Data routing:**

| Input | Source | Path |
|-------|--------|------|
| Financial numbers | model_output.json | `$.historical`, `$.projections`, `$.dcf`, `$.comps` |
| Thesis | thesis.json + `{TICKER}_thesis.md` | FEV framework content |
| Company context | business_model.json | Segments, strategy, narrative |
| Industry context | industry_context.json | TAM/SAM/SOM, Porter Five Forces, competitors, trends |
| Sector data | `data-base/sectors/{sector}/{sub_sector}/summary.json` | Sector-level metrics, competitive landscape |
| Sector charts | `data-base/sectors/{sector}/{sub_sector}/charts/*.png` | Porter radar, cap rates, yield vs growth |
| Sector benchmarks | model_output.json | `$.sector_benchmarks` — company vs sector averages |
| Computed metrics | financial_summary.json | REIT metrics, leverage ratios |
| Risks | risk_assessment.json | Risk factors, mitigants |
| Valuation | valuation_summary.json | Target price, rating, scenarios |
| Charts | `outputs/charts/*.png` | Embedded inline |

## Data Source: model_output.json

ALL financial data for the report comes from ONE file:
`data-base/companies/{TICKER}/model/model_output.json`

This includes:
- Historical financials (revenue, FFO, AFFO, etc.)
- Projections (2026E-2030E)
- DCF results (implied prices, WACC, terminal value)
- Comps results (peer medians, implied prices)
- Sensitivity matrix

Additional context (non-financial) comes from:
- `valuation/valuation_summary.json` — target price, rating, thesis
- `valuation/thesis.json` — bull/bear arguments
- `analysis/business_model.json` — segments, tenants, strategy
- `analysis/risk_assessment.json` — risk factors
- `profile.json` — company name, sector, description

### Rule: ONE source for numbers
Never mix financial data from multiple sources.
model_output.json is the ONLY source for any number that appears in the report.

### Data Flow Architecture
```
Phase 7 → model_output.json (JSON contract)
              ↓
Phase 8 → reads model_output.json → writes valuation_summary.json
              ↓
Phase 9 → reads model_output.json + valuation_summary.json → writes report
```

Phase 9 does NOT read from:
- Excel model (that's a deliverable for analysts, not a data source)
- Phase 2 raw JSON (raw_data/financials.json) — use model_output.json instead
- Web/API — no live data fetching during report generation

### NEVER:
- Pull numbers directly from web/API during report generation
- Re-calculate metrics that already exist in model_output.json — read them
- Use "approximately" or round numbers that are exact in JSON
- Use a different share count, price, or date than what's in profile.json
- Hardcode financial numbers as string literals in report code

### Price Date Rule:
Report must state the price date. Use the date from Phase 2 data collection.
Do NOT fetch a new price during Phase 9 — this causes drift between model and report.

**Output:** `reports/{TICKER}/{TICKER}_report.pdf`

---

### Step 3: Summary Outputs (ERB-native)

#### 3a. Five-Line Summary

`{TICKER}_summary.md` (5 lines, machine-readable):

```
Line 1: TICKER | Company Name | Current Price
Line 2: Target: $X (±Y%) | RATING
Line 3: Key multiples (3-4 per company_type)
Line 4: Top risks (3-4)
Line 5: Updated: date | Confidence: X | Range: $bear - $bull
```

**Multiples on Line 3** by `company_type` (from `profile.json`):
- **mature_value:** EV/EBITDA, P/E, FCF Yield
- **growth:** EV/Revenue, Rule of 40, Revenue Growth
- **reit:** P/FFO, FFO Yield, NAV premium/discount
- **financial:** P/B, ROE, NIM
- **cyclical:** EV/EBITDA (norm), P/E (norm), Dividend Yield
- **pre_revenue:** EV/Revenue, Burn Rate, Cash Runway

**Data:** `profile.json` + `valuation_summary.json` + `risk_assessment.json`

#### 3b. One-Pager PDF

`{TICKER}_one_pager.pdf` (1 page):

**Layout:**
- **Header bar:** Ticker | Name | Rating | Target | Current | Upside | Date
- **Left column (50%):** Company snapshot (2-3 sentences), business model table (segments), 5 competitive advantages (short)
- **Right column (50%):** Key financials table (Revenue, EBITDA, FCF, Debt — 3yr hist + 2yr proj), Valuation matrix (method | implied price), Scenario table (bear/base/bull + prob)
- **Bottom bar:** Thesis key phrase + top 3 catalysts + top 3 risks

**Data:** `profile.json` + `business_model.json` + `financial_summary.json` + `valuation_summary.json` + `thesis.json`

**Output:**
- `reports/{TICKER}/{TICKER}_summary.md`
- `reports/{TICKER}/{TICKER}_one_pager.pdf`

## Output

| File | Description |
|------|-------------|
| `data-base/companies/{TICKER}/outputs/charts/*.png` | 25-35 publication-ready charts |
| `data-base/companies/{TICKER}/outputs/charts/chart_index.txt` | Chart manifest |
| `reports/{TICKER}/{TICKER}_report.pdf` | 30-50 page institutional report |
| `reports/{TICKER}/{TICKER}_summary.md` | 5-line machine-readable summary |
| `reports/{TICKER}/{TICKER}_one_pager.pdf` | 1-page executive summary |

## Industry Overview Section

The report MUST contain an "Industry Overview" section (1-2 pages).

Data sources:
- `data-base/sectors/{sector}/{sub_sector}/industry.md` -> narrative text
- `data-base/sectors/{sector}/{sub_sector}/summary.json` -> structured data
- `data-base/sectors/{sector}/{sub_sector}/charts/` -> sector charts (Porter, cap rates, competitive landscape)
- `data-base/companies/{TICKER}/analysis/industry_context.json` → company-specific industry position

Include:
1. **Market size** (TAM/SAM/SOM) — 1 paragraph + table
2. **Competitive positioning** — peers table + yield vs growth bubble chart from sector charts
3. **Key trends** — 3-5 bullet points with impact assessment
4. **Sector risks** — 2-3 key risks from sector summary

Sector charts to embed in report:
- Porter Five Forces radar → Industry Overview section
- Yield vs Growth positioning → Competitive Landscape section
- Cap rates trend → Valuation section (for context)

DO NOT rewrite sector analysis from scratch — reference existing sector data and charts.
If sector data does not exist, generate industry content from `industry_context.json` alone (fallback).

---

## Quality Gate

Run `quality-checklist.md` (30+ checks). Must pass ALL:
- Price target present in report
- Rating (BUY/HOLD/SELL) consistent with upside percentage
- All 4 mandatory charts exist and render (chart_03, 04, 28, 32)
- Total charts ≥ 25
- No truncated text anywhere in report
- Financial data in report matches model
- Disclaimer present on last page
- Charts ≥ 300 DPI
- Report ≥ 20 pages (warning if < 30)
- All sections present (10 sections)
- **Cross-Output Consistency:** Revenue, FFO, AFFO, DPS, EPS, Target Price are IDENTICAL across report, one-pager, and summary. Tolerance: $0. If mismatch → do not publish, fix the source.

## Data-Driven Report Engine

Phase 9 can be executed via the modular report engine at `equity-engine/report/`.

### Engine Location

```
equity-engine/report/
├── __init__.py              # Package entry: exports build_report()
├── data_loader.py           # ReportData — loads all JSON, computes projections
├── formatters.py            # fmt_dollar(), fmt_pct(), fmt_multiple(), fmt_int()
├── chart_builder.py         # Charts 16-25, all data from ReportData
├── docx_helpers.py          # add_heading/para/bullet/chart/table primitives
├── narrative.py             # NarrativeBuilder — template-based paragraphs
├── report_builder.py        # Main orchestrator: build_report(ticker) → DOCX + PDF
├── one_pager.py             # One-pager generator
└── sections/
    ├── investment_summary.py   # Page 1: rating box, highlights, financial summary
    ├── thesis_risks.py         # Pages 2-5: thesis pillars + risk assessment
    ├── company_101.py          # Pages 6-17: overview, model, segments, mgmt, industry
    ├── financial_analysis.py   # Pages 18-25: IS/BS/CF tables, REIT metrics, leverage
    ├── projections.py          # Projection assumptions table (base/cons/opt)
    ├── scenario_analysis.py    # Scenario comparison, catalysts
    ├── valuation.py            # DCF, comps, football field, summary table
    └── appendices.py           # WACC, sanity checks, disclaimer
```

### Usage

```python
# Thin wrapper at data-base/companies/{TICKER}/outputs/build_report_v2.py
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "equity-engine"))
from report.report_builder import build_report
build_report(ticker="O")
```

Or directly:
```bash
python data-base/companies/O/outputs/build_report_v2.py [--skip-charts]
```

### Key Design

- **Zero hardcoded values**: All data reads from JSON via `ReportData` class
- **Ticker-agnostic**: Works for any ticker with the standard company directory structure
- **Company-type aware**: Adapts sections based on `profile.json → company_type`
- **Produces all 3 required outputs**: `{TICKER}_report.pdf`, `{TICKER}_one_pager.pdf`, `{TICKER}_summary.md`

---

## Agent Team Workflow (Phase 9)

Phase 9 can also be executed via a 3-agent team for parallel execution.

### Agent Definitions

| Agent | File | Role |
|-------|------|------|
| `chart-gen` | `.claude/agents/chart-gen.md` | Generates 25-35 PNG charts from JSON data |
| `report-writer` | `.claude/agents/report-writer.md` | Runs report engine, validates DOCX/PDF output |
| `qa-reviewer` | `.claude/agents/qa-reviewer.md` | 30+ quality checks, cross-output consistency |

### Coordination Flow

```
Team Lead
├── [PARALLEL] → chart-gen (generates charts 01-35)
├── [PARALLEL] → report-writer (runs report engine)
├── [AFTER BOTH] → qa-reviewer (validates all outputs)
└── If PASS → shutdown team. If FAIL → dispatch fixes → re-run QA.
```

### Quality Gate (qa-reviewer)

The qa-reviewer agent runs 30+ checks including:
- Cross-output consistency: target price, rating, key metrics identical across report, one-pager, summary ($0 tolerance)
- All mandatory charts present (chart_03, chart_04, chart_28, chart_32)
- Financial data matches JSON sources
- Disclaimer present
- Charts ≥ 300 DPI
- Report ≥ 20 pages

**FAIL on any consistency error or missing mandatory chart. PASS triggers delivery.**

---

## Pipeline Complete

After Phase 9, company coverage is complete:

```
data-base/companies/{TICKER}/
├── profile.json                    ← Phase 1
├── research.md                     ← Phase 1
├── raw_data/                       ← Phase 2
├── analysis/                       ← Phase 3-5
├── assumptions/                    ← Phase 6
├── model/                          ← Phase 7
│   ├── {TICKER}_model.xlsx         (Excel deliverable)
│   └── model_output.json           (JSON contract for Phase 8-9)
├── valuation/                      ← Phase 8
│   ├── valuation_summary.json
│   └── thesis.json
├── checkpoint.json                 ← Phase 7 (session boundary)
└── outputs/                        ← Phase 9
    └── charts/*.png

reports/{TICKER}/                   ← Phase 8-9 deliverables
├── {TICKER}_thesis.md              ← Phase 8
├── {TICKER}_report.pdf             ← Phase 9
├── {TICKER}_one_pager.pdf          ← Phase 9
└── {TICKER}_summary.md             ← Phase 9
```

**Update flow:** Phase 2 → 5 → 6 → 7 → 8 → 9 (skip Phase 3 MECE + Phase 4 Industry — long-lived).
