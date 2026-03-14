---
name: model-builder
description: Build integrated 3-statement financial models (IS, BS, CF) from scratch using only a company ticker. Creates a 5-tab Excel workbook (Assumptions, Income Statement, Balance Sheet, Cash Flow, Validation) with IB-standard formatting, live formulas, and a model_output.json contract for downstream pipeline use. Adapts model structure based on company_type (REIT, growth, cyclical, etc.). Use when asked to "build a model", "create a financial model", "model this company", or when Phase 7 Step 1 runs. Does NOT require an existing template — builds everything from raw financial data. Does NOT build DCF, Comps, or valuation — those are separate skills (dcf-model, comps-analysis).
---

# Model Builder

Build an integrated 3-statement financial model from scratch — no template required.

This skill builds the **foundation**: Assumptions + Income Statement + Balance Sheet + Cash Flow + Validation. Valuation (DCF, Comps, Football Field) is handled by separate skills downstream.

## When to Use

- User says "build a model for {TICKER}" or "model {TICKER}"
- Phase 7 Step 1 of equity research pipeline
- Any request for a 3-statement model without an existing template
- When 3-statements skill can't help because there's no template to fill

## What This Skill Does NOT Do

- **DCF valuation** → use `dcf-model` skill
- **Comparable company analysis** → use `comps-analysis` skill
- **Football Field / valuation synthesis** → Phase 8 responsibility
- **Cover page / target price** → Phase 8-9 responsibility

## Architecture: Agent Team

This skill uses a coordinated agent team. The team lead orchestrates, and specialized agents build different components.

```
TeamCreate("model-builder-{ticker}")
│
├── Lead (you) — orchestrator, reads data, creates task list, validates final model
├── statements-builder (general-purpose) — builds Assumptions, IS, BS, CF tabs
└── checker (general-purpose) — runs validation checks, produces Validation tab
```

### Team Workflow

**Step 1: Lead reads all input data and creates tasks**

Read these files first:
- `profile.json` → ticker, company_type, share_price, shares_outstanding
- `raw_data/financials.json` → 5yr historical IS/BS/CF
- `assumptions/base.json` → base case projections
- `assumptions/conservative.json` → downside projections
- `assumptions/optimistic.json` → upside projections
- `analysis/business_model.json` → segments, business structure
- `data-base/company-types/{company_type}.md` → type-specific model rules

Then create tasks in shared TaskList and spawn team.

**Step 2: statements-builder creates workbook**

1. Creates Excel workbook with openpyxl
2. Builds Tab 1 (Assumptions), Tab 2 (IS), Tab 3 (BS), Tab 4 (CF)
3. Saves intermediate file, messages Lead when done

**Step 3: checker validates**

1. Reads workbook
2. Runs all integrity checks (BS balance, cash tie-out, RE roll-forward, formula errors)
3. Creates Tab 5 (Validation)
4. Messages Lead with pass/fail status

**Step 4: Lead exports model_output.json and delivers**

**Emergency fallback (if TeamCreate unavailable):**
Build sequentially: Assumptions → IS → BS → CF → Validation. Single Python script using openpyxl.

---

## Input Requirements

### Required Files

| File | Source | What It Provides |
|------|--------|-----------------|
| `profile.json` | Phase 1 | Ticker, company_type, share_price, shares_outstanding |
| `financials.json` | Phase 2 | 5yr historical IS/BS/CF (EXACT source for all historical data) |
| `base.json` | Phase 6 | Base case assumptions (growth, margins) |
| `conservative.json` | Phase 6 | Downside assumptions |
| `optimistic.json` | Phase 6 | Upside assumptions |

### Optional Files

| File | Source | What It Provides |
|------|--------|-----------------|
| `business_model.json` | Phase 3 | Revenue segments, business structure |
| `{company_type}.md` | data-base | Type-specific model rules |

### Data Priority (CRITICAL)

Always check for existing pipeline data FIRST before falling back to web search:

```
1. Check: data-base/companies/{TICKER}/raw_data/financials.json exists?
   YES → use it as the SOLE source for historical data (EXACT copy, no overrides)
   NO  → go to step 2

2. Check: data-base/companies/{TICKER}/profile.json exists?
   YES → use ticker, company_type, share_price, shares_outstanding from it
   NO  → gather via WebSearch

3. Check: data-base/companies/{TICKER}/assumptions/*.json exist?
   YES → use them for projection scenarios
   NO  → build assumptions from management guidance + sector medians
```

Pipeline data is authoritative — if financials.json exists, NEVER override it with web-sourced numbers. Web search data is unverified and may use different accounting standards.

### Standalone Mode (no pipeline)

If none of the pipeline files exist, the skill can work with just a ticker:
1. Use WebSearch + SEC filings to gather financial data
2. Build assumptions from management guidance + sector medians
3. Skip company_type customization (default to mature_value)
4. Flag in Validation tab: "Standalone mode — data sourced from web search, not verified pipeline data"

---

## Excel Structure (5 Tabs)

| Tab # | Name | Content |
|-------|------|---------|
| 1 | Assumptions | 3 scenarios (Conservative/Base/Optimistic), CHOOSE() selector |
| 2 | Income Statement | 5yr historical + 5yr projected |
| 3 | Balance Sheet | 5yr historical + 5yr projected, BS balance check |
| 4 | Cash Flow | 5yr historical + 5yr projected |
| 5 | Validation | All checks, pass/fail, issue log |

---

## Tab Specifications

### Tab 1: Assumptions

Three columns: Conservative | Base | Optimistic
CHOOSE() selector cell for scenario switching.

Contents:
- Revenue growth Y1-Y5
- EBITDA margin Y1-Y5 (or gross margin + opex breakdown)
- CapEx as % of revenue
- D&A as % of revenue
- Working capital (DSO, DIO, DPO)
- Tax rate
- Interest rate on debt (for interest expense calculation)
- Dividend payout ratio

All cells editable (blue font). Source comments on every input cell.

### Tab 2: Income Statement

**Build order: IS is built FIRST — other tabs depend on it.**

Historical (from financials.json — EXACT copy, no rounding):
- Revenue (by segment if available from business_model.json)
- COGS / Cost of Revenue
- Gross Profit (= Revenue - COGS)
- SG&A / Operating Expenses
- EBITDA
- D&A
- EBIT (Operating Income)
- Interest Expense
- EBT (Pre-tax Income)
- Tax Expense
- Net Income
- Shares Outstanding
- EPS

Projected (5yr, driven by Assumptions tab):
- Revenue = Prior Year x (1 + growth rate from Assumptions)
- Each expense line = Revenue x margin % from Assumptions
- All formulas reference Assumptions tab (no hardcodes)

**Company type additions** (read from company-types/{type}.md):
- REIT: Add FFO, AFFO, FFO/sh, AFFO/sh, DPS, Payout Ratio
- Growth: Add ARR, Net Revenue Retention, Rule of 40
- Financial: Add NII, Provision for Losses, Book Value/sh

Margins section below (Gross Margin %, EBITDA Margin %, EBIT Margin %, Net Margin %).

### Tab 3: Balance Sheet

Historical (from financials.json — EXACT copy):
- Cash & Equivalents
- Accounts Receivable
- Inventory
- Other Current Assets
- Total Current Assets
- PP&E (Net)
- Goodwill & Intangibles
- Other Non-Current Assets
- **Total Assets**
- Accounts Payable
- Current Portion of Debt
- Other Current Liabilities
- Total Current Liabilities
- Long-Term Debt
- Other Non-Current Liabilities
- **Total Liabilities**
- Common Stock / APIC
- Retained Earnings
- **Total Equity**
- **Total Liabilities + Equity** (formula)
- **BS Balance Check** (= Total Assets - Total L+E, must = 0)

Projected:
- Working capital driven by DSO/DIO/DPO from Assumptions
- PP&E = Prior PP&E + CapEx - D&A
- Retained Earnings = Prior RE + Net Income - Dividends
- Debt per debt schedule assumptions
- Cash = plug from Cash Flow Statement ending cash

### Tab 4: Cash Flow Statement

**Build order: CF is built AFTER IS and partial BS.**

Operating:
- Net Income (link to IS)
- D&A add-back (link to IS)
- SBC add-back (if applicable)
- Working capital changes (delta-AR, delta-Inventory, delta-AP — from BS)
- Cash from Operations

Investing:
- CapEx (negative)
- Acquisitions (if applicable)
- Cash from Investing

Financing:
- Debt issuance / (repayment)
- Equity issuance / (buyback)
- Dividends paid (negative)
- Cash from Financing

- Net Change in Cash
- Beginning Cash (= prior period Ending Cash)
- **Ending Cash** (must tie to BS Cash)
- **Free Cash Flow** (= CFO - CapEx)

### Tab 5: Validation

Automated checks (run by checker agent):

| # | Check | Formula | Pass Criteria |
|---|-------|---------|---------------|
| 1 | BS Balance | Assets - Liabilities - Equity | = 0 (+/-$1M) every period |
| 2 | Cash Tie-Out | CF Ending Cash - BS Cash | = 0 every period |
| 3 | NI Link | IS Net Income - CF Net Income | = 0 every period |
| 4 | RE Roll-Forward | Prior RE + NI - Dividends - Ending RE | = 0 (+/-$1M) |
| 5 | No Formula Errors | Count of #REF!, #DIV/0!, #VALUE! | = 0 |
| 6 | No Hardcodes in Projections | Projection cells reference Assumptions | All formula-driven |
| 7 | Required Rows | All minimum rows have non-zero values | Complete |
| 8 | Data Binding | Excel historical = financials.json | Match (+/-$0.01/sh, +/-$1M) |

Master check: ALL pass = "ALL CHECKS PASS". ANY fail = "ERRORS DETECTED"

---

## Formatting Rules (Equity Research Style)

### Layout per Statement Tab (IS, BS, CF)

```
Row 1: Title — "APPLE INC. (AAPL) — INCOME STATEMENT"
        bold, dark blue font (#1F3864), Calibri 14pt, left-aligned

Row 2: Subtitle — "Apple Inc. (AAPL) | All figures in $ millions"
        gray font (#888888), Calibri 9pt, italic

Row 3: Header row — "Line Item | FY2021 | FY2022 | ... | FY2030E"
        dark blue fill (#1F3864), white font (#FFFFFF), Calibri 11pt, bold, center-aligned

Row 4: Period labels — "Historical" / "Projected"
        Historical cols: light gray fill (#F2F2F2), gray font (#666666), 8pt, italic, centered
        Projected cols:  light yellow fill (#FFF2CC), gray font (#666666), 8pt, italic, centered

Row 5+: Data rows
```

### Cell Formatting

| Element | Format |
|---------|--------|
| Data cells | Calibri 10pt, right-aligned |
| Historical columns | Light gray background fill (#F2F2F2) |
| Projected columns | Light yellow background fill (#FFF2CC) |
| Subtotal/total rows | Bold, dark blue font (#1F3864), medium top+bottom borders |
| Margin/ratio rows | Gray font (#666666), Calibri 9pt, italic, indented with "  " prefix |
| Section headers (ASSETS, LIABILITIES) | Bold, Calibri 10pt, no fill |
| All amounts | In $ millions, `#,##0` format |
| Per-share | Two decimals: `$#,##0.00` |
| Percentages | One decimal: `0.0%` |
| Check rows (OK) | Green fill (#C6EFCE) |
| Check rows (Error) | Red fill (#FFC7CE) |

### Column Widths

| Column | Width |
|--------|-------|
| A (labels) | 35-38 |
| Data columns | 16 |

### Tab Colors

| Tab | Color |
|-----|-------|
| Assumptions | Orange (#ED7D31) |
| Income Statement | Dark blue (#1F3864) |
| Balance Sheet | Medium blue (#2E75B6) |
| Cash Flow | Dark green (#548235) |
| Validation | Red (#C00000) |

### Other

| Element | Format |
|---------|--------|
| Freeze panes | B5 on every statement tab (freeze labels + header row) |
| Font family | Calibri throughout (NOT Times New Roman) |
| Negative numbers | Standard negative sign (no red parentheses) |

---

## Build Order (Critical)

```
1. Read all input data
2. Create workbook + Tab 1 (Assumptions)
3. Tab 2: Income Statement (historical exact copy + projected from Assumptions)
4. Tab 3: Balance Sheet (partial — everything except Cash plug)
5. Supporting: Working Capital schedule, D&A schedule, Debt schedule (inline or hidden rows)
6. Tab 4: Cash Flow Statement (links to IS and BS)
7. Tab 3: Complete BS (Cash = CF Ending Cash plug)
8. Tab 5: Validation (run all checks)
9. Export model_output.json
```

**Circularity handling:** Calculate interest expense off beginning-of-period debt balance. This avoids the circular reference (interest -> NI -> cash -> debt -> interest) without needing iterative calculation.

---

## model_output.json Contract

After Excel is built and validated, export JSON for downstream skills and pipeline phases. This JSON is the SINGLE SOURCE for all financial numbers consumed by dcf-model, comps-analysis, Phase 8, and Phase 9.

```json
{
  "metadata": {
    "ticker": "{TICKER}",
    "company_name": "...",
    "company_type": "...",
    "model_date": "YYYY-MM-DD",
    "price_at_model": 0.00,
    "shares_outstanding_mm": 0.0
  },
  "historical": {
    "years": ["2021", "2022", "2023", "2024", "2025"],
    "income_statement": {
      "revenue": [], "cogs": [], "gross_profit": [],
      "operating_expenses": [], "ebitda": [], "da": [],
      "ebit": [], "interest_expense": [], "ebt": [],
      "tax_expense": [], "net_income": []
    },
    "per_share": { "eps": [], "dps": [] },
    "balance_sheet": {
      "cash": [], "accounts_receivable": [], "inventory": [],
      "total_current_assets": [], "ppe_net": [],
      "goodwill_intangibles": [], "total_assets": [],
      "accounts_payable": [], "current_debt": [],
      "total_current_liabilities": [], "long_term_debt": [],
      "total_liabilities": [], "total_equity": []
    },
    "cash_flow": {
      "cfo": [], "capex": [], "cfi": [],
      "cff": [], "fcf": [], "net_change_cash": []
    }
  },
  "projected": {
    "years": ["2026E", "2027E", "2028E", "2029E", "2030E"],
    "income_statement": { "..." : "same structure as historical" },
    "per_share": { "..." : "same structure" },
    "balance_sheet": { "..." : "same structure" },
    "cash_flow": { "..." : "same structure" }
  },
  "assumptions": {
    "scenarios": {
      "conservative": {
        "revenue_growth": [], "ebitda_margin": [], "capex_pct": [], "tax_rate": 0
      },
      "base": {
        "revenue_growth": [], "ebitda_margin": [], "capex_pct": [], "tax_rate": 0
      },
      "optimistic": {
        "revenue_growth": [], "ebitda_margin": [], "capex_pct": [], "tax_rate": 0
      }
    },
    "working_capital": { "dso": 0, "dio": 0, "dpo": 0 },
    "active_scenario": "base"
  }
}
```

**Key changes vs old schema:**
- No `valuation` section — that's dcf-model and comps-analysis output
- `assumptions` includes all 3 scenarios — downstream skills read from here
- Numbers in JSON MUST exactly match Excel. Both come from same Python calculations.

---

## Data Binding Rules (CRITICAL)

### Historical Data = EXACT Copy from financials.json

Every historical number in the model MUST come from financials.json. No re-derivation, no rounding, no independent calculation.

```python
# CORRECT
revenue_2024 = financials['annual'][i]['income_statement']['revenue']

# WRONG — never re-derive historical
revenue_2024 = segment_a + segment_b + segment_c
```

### Projections = Formulas from Assumptions

Every projected number MUST reference Assumptions tab. No hardcoded values in projection cells.

```
# CORRECT (in Excel)
=Assumptions!C5 * (1 + Assumptions!C10)

# WRONG
=1500000  (hardcoded projection)
```

---

## Quality Gate

Model is complete when:
1. Tab 5 Validation: ALL checks pass (0 Critical)
2. model_output.json exported and matches Excel
3. Excel opens without errors in Excel/LibreOffice

**BLOCKS downstream skills (dcf-model, comps-analysis) and Phase 8 on failure.**

---

## Error Handling

- Missing financials.json → STOP, cannot build without historical data
- Missing assumptions → Use sector median defaults, flag in Validation tab
- BS doesn't balance → Debug: check RE roll-forward, then WC, then Cash plug
- Excel formula errors → Check cell references, verify tab names match exactly
