# CLAUDE.md — Equity Research Engine

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Equity Research Brief Engine (ERB) — autonomous system that generates institutional-quality equity research briefs using Claude AI models. Python 3.9+. Skills-centric architecture: SKILL.md files define WHAT to do, Claude Code generates scripts at runtime.

## Project Structure

```
equity-engine/                    # Pipeline definition (SKILL.md files only)
├── phases/
│   ├── phase1-research/SKILL.md
│   ├── phase2-data/SKILL.md
│   ├── phase3-mece/SKILL.md
│   ├── phase4-industry/SKILL.md
│   ├── phase5-analysis/SKILL.md
│   ├── phase6-assumptions/SKILL.md
│   ├── phase7-model/SKILL.md
│   ├── phase8-valuation/SKILL.md
│   └── phase9-report/SKILL.md
├── skills/                       # Reusable execution skills
│   ├── 3-statements/SKILL.md
│   ├── dcf-model/SKILL.md
│   ├── comps-analysis/SKILL.md
│   └── check-model/SKILL.md
data-base/                        # All data (per-company, per-sector)
├── company-types/                # How to model each company_type
│   ├── reit.md                   # FFO/AFFO, NAV, distribution rules
│   ├── cyclical.md               # Peak/trough, normalized earnings
│   ├── growth.md                 # EV/Revenue, TAM, Rule of 40
│   └── ...
├── company-registry/              # Auto-populated company index
├── sectors/                       # Each sector = folder
│   ├── {sector}/
│   │   ├── overview.md            # Evergreen: KPIs, drivers, valuation norms
│   │   └── {sub_sector}/  # Point-in-time data
│   │       ├── summary.json
│   │       ├── industry.md
│   │       └── charts/
│   └── ...
└── companies/{TICKER}/
    ├── profile.json
    ├── research.md
    ├── raw_data/                  # Phase 2 output
    ├── analysis/                  # Phase 3-5 output
    ├── assumptions/               # Phase 6 output
    ├── model/                     # Phase 7 output
    │   ├── {TICKER}_model.xlsx    # Excel deliverable (for analysts)
    │   └── model_output.json      # JSON contract (for pipeline)
    ├── valuation/                 # Phase 8 output
    │   ├── valuation_summary.json
    │   └── thesis.json
    ├── checkpoint.json            # Session boundary marker
    └── outputs/                   # Phase 9 charts
        └── charts/*.png

reports/{TICKER}/                  # Final deliverables
├── {TICKER}_report.pdf
├── {TICKER}_one_pager.pdf
├── {TICKER}_thesis.md
└── {TICKER}_summary.md
```

## Pipeline Phases

| Phase | Name | Input | Output |
|-------|------|-------|--------|
| 1 | Research | ticker | `data-base/companies/{T}/profile.json`, `research.md` |
| 2 | Data | ticker | `data-base/companies/{T}/raw_data/*.json` |
| 3 | MECE | Phase 2 JSON | `data-base/companies/{T}/analysis/business_model.json` (long-lived) |
| 4 | Industry | Phase 2-3 | `data-base/companies/{T}/analysis/industry_context.json` (long-lived) |
| 5 | Analysis | Phase 2-4 | `data-base/companies/{T}/analysis/financial_summary.json`, `risk_assessment.json` |
| 6 | Assumptions | Phase 2-5 | `data-base/companies/{T}/assumptions/*.json` |
| 7 | Model | Phase 2-6 | `data-base/companies/{T}/model/{T}_model.xlsx` + `model_output.json` |
| 8 | Valuation | model_output.json | `data-base/companies/{T}/valuation/valuation_summary.json`, `thesis.json` |
| 9 | Report | model_output.json + valuation + analysis | `reports/{T}/*.pdf`, `*.md` |

**Lifecycle flows:**
- Initial: `brief {TICKER}` → 1→2→3→4→5→6→7→8→9
- Update: `brief {TICKER}` → 2→5→6→7→8→9 (skip Phase 3+4, long-lived)

## Data Flow (CRITICAL)

```
Phase 2 JSON (raw data)
    ↓
Phase 7 → Excel (for analyst) + model_output.json (for pipeline)
    ↓
Phase 8 → reads model_output.json → writes valuation_summary.json
    ↓
Phase 9 → reads model_output.json + valuation_summary.json → writes report
```

### Rules:
- Phase 8 and 9 NEVER read from Phase 2 JSON directly (raw_data/)
- Phase 8 and 9 NEVER read from Excel
- `model_output.json` is the SINGLE SOURCE for all financial numbers after Phase 7
- Excel is a DELIVERABLE for analysts, not an intermediate data store


## Skills-Centric Architecture

SKILL.md files define WHAT to do. Claude Code writes scripts at runtime.
DO NOT create permanent .py files in `equity-engine/`.
Scripts generated during a run live in `data-base/companies/{TICKER}/` temporarily.

## Skill Priority Rules

### CRITICAL: Pipeline skills are the ONLY authority
When executing ANY phase of the ERB pipeline:

1. READ `equity-engine/phases/phase{N}-*/SKILL.md` for phase N instructions — this is the PRIMARY authority
2. Skills referenced by Phase SKILL.md (e.g., `equity-engine/skills/3-statements/SKILL.md`) are execution helpers — follow them for HOW to build, but the Phase SKILL.md controls WHAT to build
3. `data-base/company-types/{company_type}.md` provides type-specific overrides for model structure and valuation methods

### If you find conflicting instructions:
Pipeline SKILL.md ALWAYS wins. Report the conflict but follow pipeline spec.

### Phase 9 Output Requirement (HARD GATE)
Phase 9 MUST produce EXACTLY 3 files in `reports/{TICKER}/`:
1. `{TICKER}_report.pdf` — Full research report with embedded charts
2. `{TICKER}_one_pager.pdf` — One-page investment summary
3. `{TICKER}_summary.md` — Text summary for quick reference

Pipeline is INCOMPLETE without all 3 files.
After Phase 9, verify all 3 files exist. If any missing → FAIL and retry.

## Key Concept: company_type

Field in `profile.json` that drives Phase 7 model structure and Phase 8 valuation.
Enum: `mature_value`, `growth`, `pre_revenue`, `cyclical`, `financial`, `reit`.

Company type determines:
- Which rows to add/remove in IS (Phase 7)
- Which multiples to use in Comps (Phase 7)
- How to calculate FCF for DCF (Phase 7)
- Which valuation methods to apply (Phase 8)
- Which primary metric to highlight (Phase 9)

Reference: `data-base/company-types/{company_type}.md`

## Path Convention

All paths in SKILL.md files are from project root:
- Phase specs: `equity-engine/phases/phase{N}-*/SKILL.md`
- Execution skills: `equity-engine/skills/{skill}/SKILL.md`
- Type profiles: `data-base/company-types/{company_type}.md`
- Company data: `data-base/companies/{TICKER}/`
- Sector overviews: `data-base/sectors/{sector}/overview.md`
- Sector sub-data: `data-base/sectors/{sector}/{sub_sector}/`
- Final deliverables: `reports/{TICKER}/`

## Financial Model Building Rules

When building financial models ALWAYS:

1. Read `equity-engine/skills/3-statements/SKILL.md` BEFORE building IS/BS/CF
2. Read `equity-engine/skills/dcf-model/SKILL.md` BEFORE building DCF
3. Read `equity-engine/skills/comps-analysis/SKILL.md` BEFORE building Comps
4. After building the model — run `equity-engine/skills/check-model/SKILL.md`
5. After validation — export `model_output.json` (Phase 7 Step 7)
6. When generating charts — read `equity-engine/phases/phase9-report/SKILL.md` Step 1
7. When assembling report — read `equity-engine/phases/phase9-report/SKILL.md` Step 2

## Important Patterns

- Phase 7 build order: IS → BS (partial) → Supporting Schedules → CFS → Complete BS
- Phase 7 produces 9-tab Excel + model_output.json
- Phase 7 check-model blocks Phase 8 on failure
- Sensitivity tables are INSIDE the DCF tab (not a separate tab)

## Execution Timeouts

Default Bash timeout is 120s (2 min). Pipeline scripts (chart generation, model build, report PDF) routinely need more. When running pipeline Python scripts, use `timeout: 300000` (5 min) on the Bash tool call. Max allowed: 600000 (10 min).

## Analytical Checks

- **Deleveraging verification**: When a leverage ratio improves (Debt/EBITDA declining), ALWAYS check what actually happened:
  - Debt decreased? (repayment-driven — durable)
  - EBITDA grew? (growth-driven — fragile, reversible)
  - Both?
  Show absolute debt figures alongside the ratio. Never write "deleveraging" without specifying the type.

## External Data Sources

### FRED (Federal Reserve Economic Data)
- API Key: set via `FRED_API_KEY` environment variable
- Skill: `~/.claude/skills/fred-economic-data/`
- Use for: WACC inputs, macro backdrop, sector-specific indicators
- Universal series:
  - `DGS10`: 10Y Treasury (risk-free rate for WACC)
  - `FEDFUNDS`: Federal Funds Rate (rate cycle)
  - `BAMLC0A4CBBB`: BBB Corporate Spread (cost of debt)
  - `BAMLH0A0HYM2`: HY OAS Spread (credit stress)
  - `GDP`, `CPIAUCSL`, `UNRATE`: Macro backdrop
- REIT-specific series:
  - `MORTGAGE30US`: 30Y Mortgage Rate
  - `COMREPUSQ159N`: CRE Price Index YoY (NAV direction)
  - `RRVRUSQ156N`: Rental Vacancy Rate (occupancy risk)
  - `ERENTUSQ176N`: Vacant Units for Rent (supply)
  - `DRSFRMACBS`: Mortgage Delinquency Rate (systemic risk)
  - `HOUST`: Housing Starts (construction pipeline)

### Market Research Frameworks
- Skill: `equity-engine/skills/market-research-reports/`
- Use for: Phase 4 industry analysis (TAM/SAM/SOM, Porter Five Forces, competitive landscape)
- Output: `data-base/sectors/{sector}/{sub_sector}/` (summary.json + industry.md + matplotlib charts)
- Output feeds into: `industry_context.json` → Phase 9 report "Industry Overview" section

### Sector Data (Shared Asset)
- Structure: `data-base/sectors/{sector}/{sub_sector}/`
  - `summary.json` -- structured data (TAM/SAM/SOM, Porter, competitors, metrics)
  - `industry.md` -- narrative text
  - `charts/` -- PNG charts (Porter radar, cap rates, yield vs growth)
- Sector overview: `data-base/sectors/{sector}/overview.md` -- evergreen KPIs, drivers, valuation norms
- Example: `data-base/sectors/real_estate/net_lease/summary.json`
- Generated once per sector, reused for all companies in that sector
- Data flow:
  - Phase 4 checks for existing sector data before research (skip if current)
  - Phase 6 uses `key_metrics` to ground assumptions (cap rate, occupancy, yields)
  - Phase 7 includes `sector_benchmarks` in model_output.json
  - Phase 8 uses sector context for valuation sanity checks
  - Phase 9 embeds sector charts in Industry Overview section
- Routing: `profile.json -> sector + company_type + sub_sector -> sector_data_path`

# currentDate
Today's date is 2026-03-05.
