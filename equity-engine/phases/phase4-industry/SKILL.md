# Phase 4: Industry

**Goal:** Industry context. Where the company stands, what's happening around it.
**Frequency:** Once. Update on regulatory change, industry disruption. Lives 1-2 years.
**Quality Gate:** market_position defined, >= 3 industry trends, peer positioning filled

## Trigger

Auto after Phase 3 (first run only), or: "industry {TICKER}", "phase 4 {TICKER}"

## Prerequisites

- `data-base/companies/{TICKER}/profile.json`
- `data-base/companies/{TICKER}/research.md`
- `data-base/companies/{TICKER}/raw_data/peers.json`

## Sector Data — Check Before Research

BEFORE starting industry research:

1. Determine sector from `profile.json`:
   - `sector` (e.g. `"real_estate"`)
   - `sub_sector` (e.g. `"net_lease"`)
   - `sector_data_path` (e.g. `"data-base/sectors/real_estate/net_lease/summary.json"`)

2. Check if sector data exists at `sector_data_path`:

   For O: `data-base/sectors/real_estate/net_lease/summary.json`

3. If file EXISTS:
   - Read it
   - Check `valid_until` -- if not expired, data is current
   - Check if company is in `competitors[]` by ticker
   - If company found AND data current -> SKIP sector research, use existing data
   - If company NOT in competitors -> add it to existing file
   - If data expired (`valid_until` < today) -> regenerate fully

4. If file DOES NOT EXIST:
   - Create directory `data-base/sectors/{sector}/{sub_sector}/`
   - Generate full sector analysis (use `market-research-reports` skill frameworks)
   - Save `summary.json` and `industry.md`
   - Generate charts in `data-base/sectors/{sector}/{sub_sector}/charts/`

### Output: industry_context.json

`industry_context.json` for a specific company = EXTRACT from sector data + company-specific context.

DO NOT copy the entire sector file. Extract:
- `market_size` (TAM/SAM/SOM) from sector summary
- `porter_five_forces` from sector summary
- `competitors` (peer list) from sector summary
- `industry_trends` relevant to this company
- `key_risks` and `key_drivers`
- `company_position`: where the company sits in competitive landscape (tier, rank, positioning)

Add company-specific:
- Company market share
- Competitive advantages vs peers
- Unique risk factors for this company
- `sector_data_source`: path to sector summary file used

---

## Skills

### Skill 4.1: industry-landscape

**Action:** Industry overview — market size, growth, key players, trends.

Output (part of `industry_context.json`):
```json
{
  "industry": "US E&P (Exploration & Production)",
  "market_size_bn": 450,
  "growth_rate": 0.03,
  "key_players": ["EOG", "PXD", "FANG", "DVN", "CTRA"],
  "industry_stage": "mature, consolidating",
  "barriers_to_entry": "high (capital intensive, regulatory, technical)",
  "industry_trends": [
    {"trend": "Capital discipline / shareholder returns", "impact": "positive", "timeframe": "ongoing"},
    {"trend": "M&A consolidation wave", "impact": "positive", "timeframe": "2024-2027"},
    {"trend": "Energy transition risk", "impact": "negative", "timeframe": "long-term"},
    {"trend": "AI/data center power demand", "impact": "positive", "timeframe": "2025-2030"}
  ]
}
```

---

### Skill 4.2: market-positioning

**Action:** Where the company stands relative to peers.

Output (part of `industry_context.json`):
```json
{
  "market_position": {
    "tier": "Mid-cap E&P",
    "rank_by_production": "Top 15 US onshore",
    "rank_by_ev": "Top 20 US E&P",
    "positioning": "Acquirer/consolidator — buy mature assets, optimize, generate FCF",
    "competitive_strategy": "Cost leadership on existing base + disciplined M&A"
  },
  "peer_positioning": {
    "vs_growth": "below median (acquirer, not organic grower)",
    "vs_margins": "above median (low-cost operator)",
    "vs_leverage": "above median (acquisition debt, deleveraging)",
    "vs_fcf_yield": "significantly above median (top quartile)",
    "vs_valuation": "discount to peers (complexity discount + leverage)"
  }
}
```

---

### Skill 4.3: regulatory-commodity-context

**Action:** Regulatory environment + commodity/input cost exposure.

For commodity companies:
```json
{
  "regulatory_environment": {
    "key_regulations": ["EPA methane rules", "BLM drilling permits", "SEC climate disclosure"],
    "upcoming_changes": ["Potential carbon tax", "Pipeline permitting reform"],
    "impact_on_company": "moderate — well-positioned for methane compliance"
  },
  "commodity_exposure": {
    "primary": {"commodity": "WTI Crude Oil", "pct_revenue": 0.60, "current_price": 72},
    "secondary": {"commodity": "Henry Hub Natural Gas", "pct_revenue": 0.25, "current_price": 3.50},
    "tertiary": {"commodity": "NGLs", "pct_revenue": 0.15, "current_price": 28},
    "hedging": "~50% of next 12mo production hedged at $68 WTI floor",
    "breakeven": "Corporate breakeven ~$45 WTI"
  }
}
```

**NOTE:** For non-commodity companies (tech, consumer) this skill adapts: instead of `commodity_exposure` → `key_input_costs`, `supply_chain`, `pricing_power`.

---

### Skill 4.4: ma-landscape

**Action:** M&A activity in the industry + company's deal history.

Output (added to `industry_context.json`):
```json
{
  "ma_landscape": {
    "industry_trend": "consolidating/stable/fragmenting",
    "recent_transactions": [
      {
        "date": "YYYY-MM",
        "acquirer": "Company A",
        "target": "Company B",
        "value_mm": 0,
        "multiple": "X.Xx EV/EBITDA",
        "rationale": "Strategic logic",
        "status": "completed/pending"
      }
    ],
    "company_deals": [],
    "acquisition_capacity_mm": 0,
    "strategic_logic": "1 sentence summary"
  }
}
```

**Minimum:** 3-5 transactions in last 3 years (industry-wide + company-specific).
**Sources:** 10-K M&A footnotes, press releases, industry news.

---

### Skill 4.5: industry-assembly

**Action:** Combine 4.1 + 4.2 + 4.3 + 4.4 into one file.
**Output:** `data-base/companies/{TICKER}/analysis/industry_context.json`

Add metadata:
- `created_at`: ISO8601
- `valid_until`: created_at + 1 year

---

## Market Research Frameworks

When analyzing the industry, apply the following frameworks (from skill `market-research-reports`):

### Required:
- **TAM/SAM/SOM** — total addressable market, serviceable available market, company's obtainable share
- **Porter Five Forces** — competitive intensity in the industry
- **Competitive Landscape** — key players, market shares, positioning

### Optional (based on company_type and sector):
- **PESTLE** — Political, Economic, Social, Technological, Legal, Environmental factors
- **Industry Lifecycle** — stage (growth, mature, declining)
- **Regulatory Environment** — key regulators, upcoming changes, compliance burden

### Enhanced industry_context.json Schema

The assembled file must include these structured sections:

```json
{
  "market_size": {
    "tam": {"value_usd_bn": 0, "description": "..."},
    "sam": {"value_usd_bn": 0, "description": "..."},
    "som": {"value_usd_bn": 0, "description": "...", "company_share_pct": 0}
  },
  "porter_five_forces": {
    "rivalry": {"rating": "high/medium/low", "summary": "..."},
    "new_entrants": {"rating": "...", "summary": "..."},
    "substitutes": {"rating": "...", "summary": "..."},
    "buyer_power": {"rating": "...", "summary": "..."},
    "supplier_power": {"rating": "...", "summary": "..."}
  },
  "competitors": [
    {"name": "...", "ticker": "...", "market_share_pct": 0, "positioning": "..."}
  ],
  "industry_trends": ["...", "...", "..."],
  "regulatory_factors": ["...", "..."],
  "industry_lifecycle_stage": "growth/mature/declining",
  "key_risks": ["...", "..."],
  "key_drivers": ["...", "..."]
}
```

These fields are in addition to existing 4.1-4.4 output. The assembled `industry_context.json` contains ALL data from skills 4.1-4.4 plus the framework outputs above.

## Validation

| Check | Rule | Severity |
|-------|------|----------|
| `industry_context.json` exists | File present | ERROR |
| `market_position` defined | tier + positioning present | ERROR |
| >= 3 industry trends | industry_trends length >= 3 | ERROR |
| Peer positioning filled | All vs_ fields present | WARNING |
| Regulatory section present | key_regulations non-empty | WARNING |
| M&A landscape present | ma_landscape field exists | WARNING |
| >= 3 transactions | recent_transactions + company_deals >= 3 | WARNING |
| Metadata valid | created_at + valid_until present | ERROR |

## Output

| File | Description |
|------|-------------|
| `data-base/companies/{TICKER}/analysis/industry_context.json` | Industry positioning |

## Lifecycle

This file is **long-lived**. It does NOT re-run on every update.
Update triggers: regulatory change, industry disruption, or when `valid_until` expires.

## Next Phase

Phase 5 (Analysis). Requires `financials.json`.
