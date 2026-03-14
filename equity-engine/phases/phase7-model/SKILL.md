# Phase 7: Build Model (Excel)

**Goal:** IB-grade Excel model with live formulas. Blue inputs, black formulas, green cross-sheet links.
**Frequency:** Created once, updated on every data refresh.
**Quality Gate:** check-model 0 Critical + `validate_dcf.py` pass + Data Binding Check 16 pass.

## Data Architecture

### Single Source of Truth
- Historical data: `raw_data/financials.json` (Phase 2 output)
- Projection assumptions: `assumptions/base.json` (Phase 6 output)
- Company profile: `profile.json`, `analysis/business_model.json` (Phase 1-3 output)

### Data Flow Architecture

Phase 7 produces TWO outputs:
1. `{TICKER}_model.xlsx` — Excel model for analyst (deliverable, can be edited manually)
2. `model_output.json` — JSON contract for Phase 8 and Phase 9 (machine-readable)

Both are generated from the same calculations. Excel is for humans. JSON is for pipeline.

```
Phase 2 JSON ──→ Phase 7 Python calculations
                        │
                        ├──→ {TICKER}_model.xlsx (analyst deliverable)
                        └──→ model_output.json (pipeline contract for Phase 8-9)
```

Phase 8 reads: `model_output.json` (DCF results, comps results)
Phase 9 reads: `model_output.json` (projections, historical data, valuation)

DO NOT tell Phase 8 or Phase 9 to read from Excel.
DO NOT tell Phase 9 to read from Phase 2 JSON (raw_data/).
`model_output.json` is the SINGLE SOURCE for all downstream phases.

## CRITICAL: Data Binding Rules

### Historical Data = EXACT Copy from Phase 2
When building the financial model, ALL historical data MUST come from Phase 2 JSON files.
DO NOT re-derive, re-scrape, re-calculate, or independently compute historical numbers.

### Binding Table

`financials.json` → `annual` is an **array** of objects. Each object has `year`, `income_statement`, `balance_sheet`, `cash_flow`.

| Model Field | Source File | JSON Path | Rule |
|-------------|------------|-----------|------|
| Revenue (historical) | financials.json | `annual[i].income_statement.revenue` | EXACT copy, no rounding |
| FFO per share | financials.json | `annual[i].income_statement.ffo_per_share` | EXACT copy |
| AFFO per share | financials.json | `annual[i].income_statement.affo_per_share` | EXACT copy |
| DPS | financials.json | `annual[i].income_statement.dividends_per_share` | EXACT copy |
| EPS | financials.json | `annual[i].income_statement.eps` | EXACT copy |
| EBITDA | financials.json | `annual[i].income_statement.ebitda` | EXACT copy |
| D&A | financials.json | `annual[i].income_statement.d_and_a` | EXACT copy |
| Share Count | financials.json | `annual[i].income_statement.shares_outstanding_mm` | EXACT copy |
| Total Debt | financials.json | `annual[i].balance_sheet.total_debt` | EXACT copy |
| Total Assets | financials.json | `annual[i].balance_sheet.total_assets` | EXACT copy |
| Total Equity | financials.json | `annual[i].balance_sheet.total_equity` | EXACT copy |
| Net Debt | financials.json | `annual[i].balance_sheet.net_debt` | EXACT copy |
| CFO | financials.json | `annual[i].cash_flow.operating_cash_flow` | EXACT copy |
| CapEx | financials.json | `annual[i].cash_flow.capex` | EXACT copy |
| Dividends Paid | financials.json | `annual[i].cash_flow.dividends_paid` | EXACT copy |

### Implementation Rule
```python
# CORRECT: Read from JSON (annual is a list, find year by filtering)
import json
with open(f'data-base/companies/{ticker}/raw_data/financials.json') as f:
    data = json.load(f)
yr = [a for a in data['annual'] if a['year'] == 2024][0]
revenue_2024 = yr['income_statement']['revenue']  # Use EXACT value

# WRONG: Derive independently
revenue_2024 = total_rental_revenue + other_revenue  # DO NOT DO THIS
```

### Projection Rules (2026E-2030E)
Projections CAN be calculated/derived, but:
1. Base year for projections = last historical year from financials.json
2. Growth rates should be justified (management guidance, sector median, historical trend)
3. Projected FFO = Revenue projections x margin projections (NOT independent calculation)

### Validation Check (Check 16)
After model is built, run this check:
```
For each historical year in the model:
  model_value = value from Excel cell
  json_value = value from financials.json
  IF abs(model_value - json_value) > tolerance:
    FAIL: "{field} {year}: Model={model_value}, JSON={json_value}, Delta={delta}"
```
Tolerance: ±$0.01 per-share metrics, ±$1M for dollar amounts.
This check MUST pass with 0 failures before proceeding.

## Trigger

Auto after Phase 6, or: "модель {TICKER}", "build model {TICKER}", "phase 7 {TICKER}"

## Prerequisites

All Phase 1-6 outputs. Specifically:
- `data-base/companies/{TICKER}/profile.json` (share_price, shares_outstanding_mm, company_type, peer_tickers[])
- `data-base/companies/{TICKER}/raw_data/financials.json` (5yr historical IS/BS/CF)
- `data-base/companies/{TICKER}/raw_data/peers.json` (peer financial data)
- `data-base/companies/{TICKER}/assumptions/baseline.json`
- `data-base/companies/{TICKER}/assumptions/conservative.json`
- `data-base/companies/{TICKER}/assumptions/base.json`
- `data-base/companies/{TICKER}/assumptions/optimistic.json`
- `data-base/companies/{TICKER}/analysis/business_model.json`

**Company Type:** Check `profile.json → company_type`. Read `data-base/company-types/{company_type}.md` for type-specific IS structure, comps multiples, and DCF methodology.

## Revenue Modeling Rule

Always model revenue at maximum available granularity from 10-K segment reporting.
- **Level 1:** Total Revenue (always)
- **Level 2:** By business segment (REQUIRED if segments exist in `business_model.json`)
- **Level 3:** By geography (if 10-K reports geographic breakdown)

Each segment: own historical actuals + own growth rate from `revenue_growth_by_segment`.
Total Revenue = SUM(segments) — formula, not hardcoded.
Use `revenue_growth_by_segment` from Phase 6 if available, otherwise fall back to `revenue_growth`.

## Excel Formulas Policy

### Preferred: Live Excel formulas
Where possible, write formulas (`=B5*C3`) instead of computed values.
This allows analysts to modify inputs and see results update.

### Acceptable: Computed values
For complex calculations (DCF with 75-cell sensitivity, multi-step projections),
it is acceptable to compute in Python and write values.
openpyxl has limitations with formula dependency chains.

### Required: model_output.json must match Excel
Whatever method is used (formulas or values), the numbers in `model_output.json`
MUST exactly match the numbers shown in Excel.

### Number Formatting
- Revenue, EBITDA, etc.: `#,##0` (millions, no decimals)
- Per share: `#,##0.00` (two decimals)
- Percentages: `0.0%` (one decimal)
- Multiples: `0.0"x"` (one decimal)

## Skills

### Step 1: Three-Statement Model

**Delegate to:** `equity-engine/skills/3-statements/SKILL.md`
**References:** `equity-engine/skills/3-statements/references/formatting.md`, `formulas.md`, `sec-filings.md`

**What it builds:** IS / BS / CF tabs (5yr historical + 5yr projected), linked formulas, IB formatting (blue/black/green), BS balance check, RE roll-forward, debt schedule, PP&E roll-forward, D&A schedule, working capital (DSO/DIO/DPO).

**Build order:** IS → BS (partial) → Supporting Schedules → CFS → Complete BS

**Circularity:** Calculate interest off beginning-of-period debt (no circ breaker needed).

**Data routing:**

| Input | Source |
|-------|--------|
| Historical financials | `data-base/companies/{TICKER}/raw_data/financials.json` |
| Base projections | `data-base/companies/{TICKER}/assumptions/base.json` |
| Conservative projections | `data-base/companies/{TICKER}/assumptions/conservative.json` |
| Optimistic projections | `data-base/companies/{TICKER}/assumptions/optimistic.json` |
| Shares outstanding | `data-base/companies/{TICKER}/profile.json` → `shares_outstanding_mm` |
| Scenario selector | `CHOOSE()` on Assumptions tab, columns B/C/D |

**Output:** Tab 3 (IS) + Tab 4 (BS) + Tab 5 (CF)

---

## Minimum Required Projected Rows

Every projected year (Y1-Y5) MUST have non-empty, non-zero values for:

**Income Statement (all company types):**
- Revenue
- Total Operating Expenses (or COGS + OpEx breakdown)
- EBITDA
- D&A
- EBIT (Operating Income)
- Interest Expense
- EBT
- Tax
- Net Income
- EPS
- Shares Outstanding

**Balance Sheet (all company types):**
- Total Assets
- Total Debt
- Total Liabilities
- Shareholders' Equity
- Total Liabilities + Equity (formula: = Total Liabilities + Equity)
- BS Balance Check (formula: = Total Assets − Total L+E, must = 0)

**Cash Flow (all company types):**
- Cash from Operations
- Maintenance CapEx (or total CapEx)
- Cash from Investing
- Dividends Paid
- Cash from Financing
- Net Change in Cash

Check `data-base/company-types/{company_type}.md` for ADDITIONAL required rows per type.

---

### Step 2: DCF Model

**Delegate to:** `equity-engine/skills/dcf-model/SKILL.md`
**Validation script:** `equity-engine/skills/dcf-model/scripts/validate_dcf.py`
**Troubleshooting:** `equity-engine/skills/dcf-model/TROUBLESHOOTING.md`

**Single Source of Truth Rule:** DCF cash flow input (UFCF for standard companies, AFFO for REITs) MUST be a cell reference to the Income Statement or Cash Flow tab. DCF tab must NOT independently calculate AFFO/UFCF from assumptions. Formula example: `DCF!B5 = 'Income Statement'!G29`. This ensures DCF always matches the 3-statement model.

**What it builds:** DCF tab with sensitivity tables AT BOTTOM. UFCF from 3-statements CF tab, mid-year convention, terminal value (Gordon Growth + Exit Multiple cross-check), equity bridge, 3 scenario sections (each with its own cash flows), probability-weighted target (25/50/25), sensitivity tables (75 cells, full recalc), cell comments on all inputs.
NOTE: Sensitivity is INSIDE the DCF tab (at the bottom), not a separate tab. This matches dcf-model/SKILL.md specification.

**Data routing:**

| Input | Source |
|-------|--------|
| WACC | `data-base/companies/{TICKER}/assumptions/{scenario}.json` → `wacc` |
| Terminal growth | `data-base/companies/{TICKER}/assumptions/{scenario}.json` → `terminal_growth` |
| Net Debt | 3-statements BS tab (formula) |
| Cash | 3-statements BS tab (formula) |
| FCF | 3-statements CF tab (formula) |
| Current price | `data-base/companies/{TICKER}/profile.json` → `share_price` |
| Shares outstanding | `data-base/companies/{TICKER}/profile.json` → `shares_outstanding_mm` |

**Output:** Tab 6 (DCF, with sensitivity tables at bottom)

---

### Step 3: Comparable Company Analysis

**Delegate to:** `equity-engine/skills/comps-analysis/SKILL.md`

**What it builds:** Comps tab. Peer comparison table with quartile stats (Max/75th/Median/25th/Min), multiple implied valuations, cell comments. Times New Roman 11pt, dark blue headers.

**Data routing:**

| Input | Source |
|-------|--------|
| Subject company LTM metrics | `data-base/companies/{TICKER}/raw_data/financials.json` |
| Peer data | `data-base/companies/{TICKER}/raw_data/peers.json` |
| Peer list | `data-base/companies/{TICKER}/profile.json` → `peer_tickers[]` |
| Multiples to show | Company Type Overrides (see below) |

**Output:** Tab 7 (Comps)

---

### Step 4: Model Validation

**Delegate to:** `equity-engine/skills/check-model/SKILL.md`

**What it does:** Validation tab. BS balance check, cash tie-out, RE roll-forward, formula errors (#REF!, #VALUE!, #DIV/0!), reasonableness (growth rates, margins, TV dominance), hardcoded overrides detection, Issue Log (Tab/Cell/Severity/Description/Fix).

**Runs AFTER Steps 1-3.**
- If Critical issues → fix and re-run.
- If Warning only → log and continue.

**Additional Validation Checks:**

- **Row Completeness Check:** For each row in "Minimum Required Projected Rows" list, verify ALL projected year columns have non-empty non-zero values. If any required row is empty → CRITICAL.
- **BS Balance Check:** BS Check row must exist. Value must = 0 (±$1M) for every year (historical + projected). If empty or non-zero → CRITICAL.
- **CF Completeness:** Cash from Operations and Net Change in Cash must have values for ALL projected years. If empty → CRITICAL.
- **Cross-Tab Consistency Check:**
  - DCF AFFO (or UFCF) for each projected year must equal IS/CF AFFO (or UFCF). Tolerance: ±0.5%. If mismatch → CRITICAL.
  - Comps EPS/FFO must match IS EPS/FFO. Tolerance: $0.00. If mismatch → CRITICAL.

**Additional Validation Checks:**

### Check 16: Data Binding Verification

Write and run a cross-verification script that compares EVERY historical value
in the Excel model against financials.json source.

Fields checked: Revenue, EBITDA, D&A, FFO/sh, AFFO/sh, DPS, Total Debt, Total Assets, Net Debt, CFO, CapEx.
Years checked: All historical years present in financials.json.
Tolerance: ±$0.01 per-share metrics, ±$1M for dollar amounts.
Result: PASS only if ALL fields match. ANY mismatch = CRITICAL FAIL.

This check ensures that the Excel deliverable shows the same numbers as model_output.json.
Both are generated from the same Python calculations, so they MUST match.

**Output:** Tab 9 (Validation)

---

### Step 5: Cover + Football Field (ERB-native)

**Cover tab (Tab 1):**
- Company name, ticker, date, sector, `company_type`
- Current price, target price, upside %, rating
- Key metrics (3-5 per `company_type`)

**Football Field tab (Tab 8):**
- Data from DCF tab (3 scenarios) + Comps tab (implied prices)
- Table: Method | Low | Mid | High
- Current price line
- (chart_32 generated in Phase 9 as PNG; here only data table)

**Output:** Tab 1 (Cover) + Tab 8 (Football Field)

---

### Step 6: Assumptions Tab (ERB-native)

Create Tab 2 (Assumptions) with 3 columns: Conservative | Base | Optimistic.

`CHOOSE()` selector for scenario switching. Contents:
- Revenue growth Y1-Y5
- EBITDA margin Y1-Y5
- Capex %
- D&A %
- Working capital %
- Tax rate
- WACC breakdown (Rf, ERP, Beta, CoE, CoD, weights, WACC)
- Terminal growth

All cells editable (blue background).

**Data routing:**

| Input | Source |
|-------|--------|
| Conservative | `data-base/companies/{TICKER}/assumptions/conservative.json` |
| Base | `data-base/companies/{TICKER}/assumptions/base.json` |
| Optimistic | `data-base/companies/{TICKER}/assumptions/optimistic.json` |

**Output:** Tab 2 (Assumptions)

---

## Formatting Rules (IB Convention)

| Element | Format |
|---------|--------|
| Hardcoded inputs | Blue font |
| Formulas | Black font |
| Cross-sheet links | Green font |
| Negative numbers | Red in parentheses |
| Check rows (OK) | Green |
| Check rows (Error) | Red |
| Editable inputs | Blue background |
| All amounts | In $ millions, labeled "($ millions)" |
| Headers | Bold, borders |
| Panes | Freeze on row labels + header row |

## Output

| File | Description |
|------|-------------|
| `data-base/companies/{TICKER}/model/{TICKER}_model.xlsx` | 9-tab Excel model |
| `data-base/companies/{TICKER}/model/model_output.json` | JSON contract for Phase 8-9 |

## Excel Tab Structure (9 tabs)

| Tab # | Name | Content |
|-------|------|---------|
| 1 | Cover | Company info, target price, key metrics, date |
| 2 | Assumptions | 3 columns (Conservative/Base/Optimistic), all input parameters |
| 3 | Income Statement | Historical + projected IS |
| 4 | Balance Sheet | Historical + projected BS |
| 5 | Cash Flow | Historical + projected CF |
| 6 | DCF | DCF valuation (3 scenarios) + Sensitivity tables AT BOTTOM |
| 7 | Comps | Trading comps analysis |
| 8 | Football Field | Valuation range visualization data |
| 9 | Validation | All checks, pass/fail status |

NOTE: Sensitivity is INSIDE the DCF tab (at the bottom), not a separate tab.

## Quality Gate

1. **check-model** MUST pass: 0 Critical, ≤3 Warnings.
2. **validate_dcf.py** MUST pass: `terminal_growth < WACC`, WACC 5-20%, TV 40-80% of EV.

**BLOCKS Phase 8 on failure.**

---

### Step 7: Export Model Output JSON

After Excel model is built and validated, create `data-base/companies/{TICKER}/model/model_output.json`.
This file is the CONTRACT between Phase 7 and Phases 8-9.
Phase 8 and Phase 9 read from this file, NOT from Excel.

**Schema:**

```json
{
  "metadata": {
    "ticker": "{TICKER}",
    "company_name": "...",
    "company_type": "reit|mature_value|growth|...",
    "model_date": "YYYY-MM-DD",
    "price_at_model": 0.00,
    "shares_outstanding_mm": 0.0
  },
  "historical": {
    "years": ["2021", "2022", "2023", "2024", "2025"],
    "income_statement": {
      "revenue": [],
      "noi": [],
      "ebitda": [],
      "ffo": [],
      "affo": [],
      "net_income": [],
      "interest_expense": []
    },
    "per_share": {
      "ffo": [],
      "affo": [],
      "dps": [],
      "eps": []
    },
    "balance_sheet": {
      "total_assets": [],
      "total_debt": [],
      "net_debt": [],
      "equity": []
    },
    "cash_flow": {
      "cfo": [],
      "capex": [],
      "fcf": []
    }
  },
  "projections": {
    "years": ["2026E", "2027E", "2028E", "2029E", "2030E"],
    "income_statement": {
      "revenue": [],
      "ebitda": [],
      "ffo": [],
      "affo": [],
      "net_income": []
    },
    "per_share": {
      "ffo": [],
      "affo": [],
      "dps": []
    }
  },
  "dcf": {
    "methodology": "AFFO-based|UFCF-based",
    "wacc": 0.0,
    "terminal_growth_rate": 0.0,
    "terminal_value_pct_ev": 0.0,
    "scenarios": {
      "bear": {"implied_price": 0, "wacc": 0, "terminal_growth": 0, "probability": 0.25},
      "base": {"implied_price": 0, "wacc": 0, "terminal_growth": 0, "probability": 0.50},
      "bull": {"implied_price": 0, "wacc": 0, "terminal_growth": 0, "probability": 0.25}
    },
    "weighted_implied_price": 0.0
  },
  "comps": {
    "peer_count": 0,
    "multiples": {
      "ev_ebitda": {"peer_median": 0, "implied_price": 0},
      "p_ffo": {"peer_median": 0, "implied_price": 0},
      "p_affo": {"peer_median": 0, "implied_price": 0}
    }
  },
  "sensitivity": {
    "wacc_range": [],
    "tg_range": [],
    "matrix": []
  },
  "sector_benchmarks": {
    "source": "data-base/sectors/{company_type}s/{sub_sector}_summary.json",
    "sector_avg_cap_rate": 0.0,
    "sector_avg_occupancy": 0.0,
    "sector_avg_dividend_yield": 0.0,
    "sector_avg_walt_years": 0.0,
    "peer_median_p_ffo": 0.0,
    "peer_median_p_affo": 0.0,
    "peer_median_ev_ebitda": 0.0,
    "company_vs_sector": {
      "cap_rate_vs_avg": "below/in-line/above",
      "occupancy_vs_avg": "below/in-line/above",
      "yield_vs_avg": "below/in-line/above"
    }
  }
}
```

**Rules:**
- `model_output.json` is a FIXED-SCHEMA contract. Phase 8 and Phase 9 depend on it.
- `comps.multiples` keys are dynamic based on `company_type` (REIT: p_ffo, p_affo; Standard: pe, ev_revenue).
- `sector_benchmarks` is populated from sector summary if available; null/omitted if no sector data exists.
- All numbers MUST exactly match what appears in the Excel model.
- If schema changes, update Phase 8 and Phase 9 SKILL.md accordingly.

**Output:** `data-base/companies/{TICKER}/model/model_output.json`

---

## End of Phase 7: Checkpoint

After ALL validation checks pass (including Check 16 Data Binding) AND model_output.json is created,
write `data-base/companies/{TICKER}/checkpoint.json` with validation results and file inventory.

If any required file is missing — fix before proceeding.
When checkpoint is created — STOP this session. Do not start Phase 8.

The script creates `data-base/companies/{TICKER}/checkpoint.json` with:
   - List of completed phases
   - Validation results summary
   - Paths to all generated files
   - `ready_for_session_2: true` (or false if critical failures)

```json
{
  "ticker": "{TICKER}",
  "company_name": "...",
  "checkpoint_timestamp": "ISO-8601",
  "session_1_phases_completed": [1, 2, 3, 4, 5, 6, 7],
  "phase_7_validation": {
    "total_checks": 16,
    "passed": 16,
    "warnings": 0,
    "critical": 0
  },
  "files_ready": {
    "raw_data": "data-base/companies/{TICKER}/raw_data/financials.json",
    "business_model": "data-base/companies/{TICKER}/analysis/business_model.json",
    "financial_summary": "data-base/companies/{TICKER}/analysis/financial_summary.json",
    "risk_assessment": "data-base/companies/{TICKER}/analysis/risk_assessment.json",
    "model": "data-base/companies/{TICKER}/model/{TICKER}_model.xlsx",
    "model_output": "data-base/companies/{TICKER}/model/model_output.json",
    "assumptions_base": "data-base/companies/{TICKER}/assumptions/base.json",
    "assumptions_conservative": "data-base/companies/{TICKER}/assumptions/conservative.json",
    "assumptions_optimistic": "data-base/companies/{TICKER}/assumptions/optimistic.json"
  },
  "ready_for_session_2": true
}
```

2. Print to console:
```
═══════════════════════════════════════
SESSION 1 COMPLETE — Phase 7 checkpoint saved
Validation: {N} checks passed, {M} warnings, {K} critical

TO CONTINUE: Start a new Claude Code session and run:
"Continue ERB pipeline for {TICKER} — Session 2 (Phase 8-9)"
═══════════════════════════════════════
```

3. STOP. Do not proceed to Phase 8 in this session.

## Next Phase

Phase 8 (Valuation & Thesis). Requires `model_output.json` + `{TICKER}_model.xlsx` + quality gate passed + checkpoint.json with `ready_for_session_2: true`.
