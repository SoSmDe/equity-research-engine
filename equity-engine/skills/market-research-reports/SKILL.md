---
name: market-research-reports
description: Generate sector/sub-sector research for the equity pipeline. Produces 3 outputs -- summary.json (structured data), industry.md (narrative), and charts/ (matplotlib PNGs). Uses deep-research skill for data gathering and multi-framework strategic analysis (Porter Five Forces, TAM/SAM/SOM, competitive positioning). Called by Phase 4 when sector data is missing or stale.
allowed-tools: Read Write Edit Bash WebSearch Agent
license: MIT license
metadata:
    skill-author: ERB Pipeline (adapted from K-Dense Inc.)
    version: 2.0
---

# Sector Research Reports

## Overview

This skill generates **sector-level research** for the equity pipeline. It produces structured data + narrative + charts that feed into Phase 4 (Industry Analysis), Phase 6 (Assumptions), and Phase 9 (Report).

**Not** a standalone 50-page consulting report. This is a **pipeline component** that creates reusable sector intelligence for any company in the same sub-sector.

**Outputs (3 files, all mandatory):**

```
data-base/sectors/{sector}/{sub_sector}/
  summary.json    # Structured data: TAM/SAM/SOM, Porter, competitors, trends, risks
  industry.md     # 5-section narrative (~200-300 lines)
  charts/         # 4-6 matplotlib PNGs (300 DPI)
```

**Dependencies:**
- `deep-research` skill (for data gathering)
- `matplotlib` (for chart generation, Python stdlib + pip)
- No external APIs required

## When to Use

Phase 4 calls this skill when:
1. `sector_data_path` in profile.json points to a path that doesn't exist
2. Existing sector data has `valid_until` in the past
3. User explicitly requests sector refresh

**Check before running:** Read `profile.json` for `sector` and `sub_sector` fields. Construct path `data-base/sectors/{sector}/{sub_sector}/summary.json`. If exists and `valid_until` > today, SKIP.

---

## Output Schemas

### summary.json

```json
{
  "sector": "string — display name (e.g. 'Net Lease REIT')",
  "geography": "string — primary market (e.g. 'United States')",
  "created_at": "ISO 8601 timestamp",
  "valid_until": "ISO 8601 date — 1 year from creation",

  "industry": "string — formal industry name",
  "industry_stage": "string — e.g. 'mature, consolidating' | 'growth' | 'emerging'",
  "barriers_to_entry": "string — high/medium/low with brief rationale",

  "market_size": {
    "tam": { "value_usd_bn": 0, "description": "string" },
    "sam": { "value_usd_bn": 0, "description": "string" },
    "som": { "value_usd_bn": 0, "description": "string", "company_share_pct": 0 }
  },

  "porter_five_forces": {
    "rivalry":       { "rating": "low|medium-low|medium|medium-high|high", "score": 0.0, "summary": "string" },
    "new_entrants":  { "rating": "...", "score": 0.0, "summary": "string" },
    "substitutes":   { "rating": "...", "score": 0.0, "summary": "string" },
    "buyer_power":   { "rating": "...", "score": 0.0, "summary": "string" },
    "supplier_power":{ "rating": "...", "score": 0.0, "summary": "string" }
  },

  "competitors": [
    {
      "name": "string",
      "ticker": "string",
      "market_cap_bn": 0,
      "properties": 0,
      "occupancy_pct": 0,
      "positioning": "string — 1-2 sentence description"
    }
  ],

  "industry_trends": [
    {
      "trend": "string",
      "impact": "positive|negative|neutral",
      "timeframe": "string",
      "detail": "string"
    }
  ],

  "market_position": {
    "tier": "string",
    "rank_by_market_cap": "string",
    "positioning": "string",
    "competitive_strategy": "string"
  },

  "peer_positioning": {
    "vs_growth": "string",
    "vs_margins": "string",
    "vs_leverage": "string",
    "vs_valuation": "string"
  },

  "regulatory_environment": {
    "key_regulations": ["string"],
    "upcoming_changes": ["string"],
    "impact_on_sector": "string"
  },

  "key_metrics": {},
  "key_risks": ["string"],
  "key_drivers": ["string"]
}
```

**Note on `competitors` schema:** The fields beyond `name`, `ticker`, `market_cap_bn`, `positioning` are sector-specific. For REITs use `properties`, `occupancy_pct`. For tech use `revenue_bn`, `growth_pct`. Adapt fields to what matters for the sector.

### industry.md

5 sections, ~200-300 lines:

```markdown
# {Sub-Sector} -- Industry Analysis

**Date:** {month year} | **Sector:** {formal industry name}
**Primary Reference Company:** {company_name} ({ticker})

---

## 1. Market Overview
- What is this sector? Business model characteristics
- Key metrics table
- Why this sector stands out

## 2. Market Size & Growth
- TAM/SAM/SOM table
- Market penetration analysis
- Growth dynamics with data points
- Embedded chart references: ![Chart](charts/chart_XX.png)

## 3. Competitive Landscape
- Top 5-10 competitors table (ticker, market cap, key metrics, positioning)
- Tier classification (Scale Leaders / Growth Engines / Mature Compounders)
- Recent M&A / consolidation events

## 4. Porter's Five Forces Analysis
- Score each force with rating + rationale
- Embedded chart: ![Porter](charts/chart_porter.png)

## 5. Key Industry Drivers & Risks
- Interest rate / macro sensitivity (if applicable)
- Key operating metrics and benchmarks
- 5 positive drivers with detail
- 5-6 negative risks with detail

---

## Sources
- [Source Name](URL) — for each data point cited
```

### charts/ (4-6 PNGs)

Mandatory charts (generate all 4):
1. **Market cap comparison** — horizontal bar chart of top competitors
2. **Porter's Five Forces** — radar/spider chart with 5 axes
3. **Key operating metric comparison** — grouped bar (sector-specific: cap rates, margins, growth)
4. **Yield vs Growth positioning** — scatter plot of competitors

Optional charts (2-3 depending on sector):
5. Property/store count comparison (REITs, retail)
6. Interest rates vs sector returns (rate-sensitive sectors)
7. Revenue growth trends (growth sectors)

---

## Workflow

### Phase 1: Research (deep-research skill)

**Step 1: Define Scope**

Read `profile.json` to determine:
- `sector` (e.g. `"real_estate"`)
- `sub_sector` (e.g. `"net_lease"`)
- `company_name`, `ticker` (primary reference company)
- `company_type` (drives which metrics matter)

Construct output path: `data-base/sectors/{sector}/{sub_sector}/`

**Step 2: Gather Data via deep-research**

Invoke the `deep-research` skill in **standard mode** (5-10 min, 15-30 sources).

Research queries to execute (adapt to sector):

```
Query 1: "What is the current market size, TAM, and growth rate for the
{sub_sector} sector in the {geography}? Include CAGR projections for 2025-2030."

Query 2: "Who are the top 5-10 public companies in the {sub_sector} sector?
Include market cap, key operating metrics, and competitive positioning."

Query 3: "What are the major trends, growth drivers, and risks for the
{sub_sector} industry in 2025-2027?"

Query 4: "What is the regulatory environment and recent M&A activity in
the {sub_sector} sector?"

Query 5: "What are current industry benchmarks and key metrics for
{sub_sector} companies? (e.g. margins, yields, multiples, growth rates)"
```

**How to use deep-research:**
- Use the `deep-research` skill (invoke via `/deep-research` or Agent tool)
- Mode: `standard` (balanced depth for sector research)
- The skill handles parallel search execution, source triangulation, and citation tracking
- Collect all findings into a structured working document before proceeding

**Fallback if deep-research unavailable:**
- Use `WebSearch` tool directly with 10-15 targeted queries
- Use `Agent` tool with `subagent_type: Explore` for codebase references
- Cross-reference at least 3 sources per key data point

**Step 3: Organize Findings**

Structure raw research into the 5 sections of the output. Flag data gaps.
For any gaps, run targeted follow-up searches.

---

### Phase 2: Analysis & Framework Application

**Step 4: Apply Frameworks**

Using gathered data, compute:

1. **TAM/SAM/SOM** — see `references/data_analysis_patterns.md` for methodology
   - TAM: total market value (top-down from industry reports)
   - SAM: addressable segment (apply geographic + product filters)
   - SOM: obtainable share (current public company holdings)

2. **Porter's Five Forces** — rate each force 1.0-5.0:
   - Use the factor tables in `references/data_analysis_patterns.md`
   - Each force needs: rating (low/medium/high), score (1-5), summary (2-3 sentences)

3. **Competitive Positioning** — classify competitors into tiers:
   - Tier 1: Scale leaders (largest market cap, lowest cost of capital)
   - Tier 2: Growth engines (fastest growing, differentiated strategy)
   - Tier 3: Mature compounders (consistent, conservative)

4. **Risk Assessment** — identify 5-6 key risks with impact assessment

**Step 5: Cross-Validate**

- Verify market size numbers across 2+ sources
- Check competitor data against latest SEC filings / earnings releases
- Ensure metrics are internally consistent (e.g. market shares sum to ~100%)

---

### Phase 3: Chart Generation (matplotlib)

**Step 6: Generate Charts**

Use the batch generation script:

```bash
python equity-engine/skills/market-research-reports/scripts/generate_sector_charts.py \
  --sector "{sector}" \
  --sub-sector "{sub_sector}" \
  --data-file "data-base/sectors/{sector}/{sub_sector}/summary.json" \
  --output-dir "data-base/sectors/{sector}/{sub_sector}/charts/"
```

Or generate charts inline using matplotlib. All charts must be:
- **300 DPI** PNG format
- **Professional styling**: white background, clean grid, labeled axes
- **Consistent color palette**: use `tab10` or custom blues/greens
- **Named descriptively**: `chart_01_market_cap.png`, `chart_04_porter_five_forces.png`

**Chart specifications:**

**Chart 1: Market Cap Comparison** (horizontal bar)
```python
# Data: competitors[].market_cap_bn
# Sort: descending by market cap
# Colors: gradient from dark to light blue
# Labels: company name + ticker on y-axis, $XB on bars
```

**Chart 2: Porter's Five Forces** (radar/spider)
```python
# Data: porter_five_forces.{force}.score (5 values)
# Axes: Rivalry, New Entrants, Substitutes, Buyer Power, Supplier Power
# Fill: semi-transparent blue polygon
# Scale: 0-5 with gridlines at 1,2,3,4,5
```

**Chart 3: Key Operating Metrics** (grouped bar, sector-specific)
```python
# REITs: cap_rates or occupancy by company
# Tech: revenue growth or margins by company
# Adapt metric to what matters for the sector
```

**Chart 4: Yield vs Growth Scatter** (positioning chart)
```python
# X-axis: growth metric (AFFO growth, revenue growth)
# Y-axis: yield metric (dividend yield, FCF yield)
# Bubble size: market cap
# Labels: ticker on each point
```

---

### Phase 4: Output Assembly

**Step 7: Write summary.json**

Assemble all structured data into summary.json following the schema above.

Critical fields:
- `created_at`: current ISO timestamp
- `valid_until`: 1 year from now
- All numeric fields must be actual numbers, not strings
- `competitors` array: minimum 5 entries, sorted by market cap descending

**Step 8: Write industry.md**

Write the 5-section narrative following the template above.

Writing guidelines:
- Lead with insights, not definitions
- Use specific numbers with sources
- Embed chart references: `![Chart Title](charts/filename.png)`
- Include markdown tables for structured comparisons
- Professional, analytical tone (not promotional)
- 200-300 lines total

**Step 9: Verify Outputs**

Check all 3 outputs exist and are valid:

```bash
# Verify files exist
ls -la data-base/sectors/{sector}/{sub_sector}/summary.json
ls -la data-base/sectors/{sector}/{sub_sector}/industry.md
ls -la data-base/sectors/{sector}/{sub_sector}/charts/*.png

# Validate JSON
python -c "import json; json.load(open('data-base/sectors/{sector}/{sub_sector}/summary.json'))"

# Check chart count
ls data-base/sectors/{sector}/{sub_sector}/charts/*.png | wc -l  # expect 4-6
```

---

## Quality Standards

### Data Quality
- **Currency**: Data no older than 2 years (prefer current year)
- **Sourcing**: All statistics in industry.md must cite sources in Sources section
- **Validation**: Cross-reference market size / competitor data across 2+ sources
- **Assumptions**: Projections must state underlying assumptions

### Chart Quality
- **Resolution**: 300 DPI minimum
- **Format**: PNG only
- **Styling**: White background, clean grid, labeled axes and legend
- **Consistency**: Same color palette across all charts in a sector
- **File size**: Under 500KB per chart

### Content Quality
- **Objectivity**: Balanced analysis, no promotional language
- **Precision**: Specific numbers over vague qualifiers ("$53B" not "large")
- **Completeness**: All 5 sections in industry.md must have substance
- **Freshness**: `valid_until` must be set to 1 year from creation

### Structural Quality
- summary.json must parse as valid JSON
- industry.md must render as valid Markdown
- All chart references in industry.md must point to existing files
- Competitor tickers must be real, verifiable symbols

---

## Integration with Pipeline

### Phase 4 (Industry Analysis)
Phase 4 SKILL.md checks `sector_data_path` from profile.json.
If missing/stale, it invokes this skill to generate sector data.
Phase 4 then reads summary.json to populate industry context.

### Phase 6 (Assumptions)
Reads `key_metrics`, `industry_trends`, and `key_risks` from summary.json
to inform scenario assumptions (base/conservative/optimistic).

### Phase 8 (Valuation & Thesis)
Uses `porter_five_forces`, `market_position`, `peer_positioning` from summary.json
to contextualize valuation relative to sector dynamics.

### Phase 9 (Report)
Embeds charts from `charts/` directory into the final report.
Pulls narrative from industry.md for the Industry Overview section.

---

## Reference Files

- **`references/data_analysis_patterns.md`**: TAM/SAM/SOM methodology, Porter's Five Forces factor tables, PESTLE template, SWOT framework, competitive positioning dimensions
- **`references/report_structure_guide.md`**: Detailed section-by-section content requirements (legacy reference, adapted for 5-section format)

## Scripts

- **`scripts/generate_sector_charts.py`**: Matplotlib chart generator (reads summary.json, outputs PNGs)

---

## Sector-Specific Adaptations

The skill adapts chart types and metrics based on `company_type` from profile.json:

| company_type | Key Metric Charts | Positioning Axes |
|-------------|-------------------|------------------|
| `reit` | Cap rates, occupancy, WALT | Dividend yield vs AFFO growth |
| `mature_value` | Margins, FCF yield, payout | Dividend yield vs revenue growth |
| `growth` | Revenue growth, TAM penetration | Revenue growth vs gross margin |
| `cyclical` | Capacity utilization, margins | EV/EBITDA vs ROIC |
| `financial` | ROE, NIM, efficiency ratio | P/TBV vs ROE |
| `pre_revenue` | Cash runway, TAM, user growth | TAM vs funding stage |

---

## Example: Net Lease REIT Sector

Input: `profile.json` with `sector: "real_estate"`, `sub_sector: "net_lease"`

Output:
```
data-base/sectors/real_estate/net_lease/
  summary.json    # 190 lines, TAM $21T, SAM $3.5T, 5 competitors, 6 trends
  industry.md     # 246 lines, 5 sections + sources
  charts/
    chart_01_market_cap.png
    chart_02_property_count.png
    chart_03_cap_rates.png
    chart_04_porter_five_forces.png
    chart_05_rates_vs_returns.png
    chart_06_yield_vs_growth.png
```

This output is referenced by Phase 4 for Realty Income (O) and would be reused for any other net lease REIT (NNN, WPC, ADC, EPRT) without regeneration.
