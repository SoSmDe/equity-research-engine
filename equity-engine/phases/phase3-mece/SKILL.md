# Phase 3: Business Analysis (MECE)

**Goal:** Decompose business model. Mutually Exclusive, Collectively Exhaustive.
**Frequency:** Once. Update on M&A, pivot, strategy change. Lives 1-3 years.
**Quality Gate:** sum(segment.pct_of_total) = 98-102%, >= 2 segments, >= 1 competitive advantage

## Trigger

Auto after Phase 2 (first run only), or: "mece {TICKER}", "business model {TICKER}", "phase 3 {TICKER}"

## Prerequisites

- `data-base/companies/{TICKER}/profile.json`
- `data-base/companies/{TICKER}/research.md`
- `data-base/companies/{TICKER}/raw_data/financials.json`

## Skills

### Skill 3.1: revenue-decomposition

**Action:** Break down revenue by segments. Rules:
1. Choose ONE primary decomposition axis: by product/service type, OR by geography, OR by business unit. Do NOT mix axes in one array.
2. Each revenue dollar must appear in EXACTLY one segment.
3. `sum(pct_of_total)` must be 1.00 (tolerance: 0.98-1.02). If sum > 1.02 or < 0.98 → you have overlapping or missing segments. Fix before proceeding.
4. If BOTH product-type AND geographic views are useful, create TWO arrays: `revenue_segments` (primary, by type) and `revenue_by_geography` (secondary, by region). Both must independently sum to 1.00.

**Sources:** research.md + financials.json + 10-K segment reporting. Check `data-base/company-types/{company_type}.md` for type-specific segmentation guidance.

Output (part of `business_model.json`):
```json
{
  "revenue_segments": [
    {
      "name": "Eagle Ford",
      "revenue_mm": 2800,
      "pct_of_total": 0.42,
      "growth_rate": 0.05,
      "margin": 0.55,
      "key_driver": "Production volume × realized price",
      "outlook": "Stable, mature basin, low decline",
      "data_quality": "high"
    }
  ]
}
```

**Validation:** sum(pct_of_total) 98-102%, >= 2 segments. If sum > 1.02 → CRITICAL (likely overlapping segments from mixed axes).

---

### Skill 3.2: cost-structure-analysis

**Action:** Decompose cost structure.

Output (part of `business_model.json`):
```json
{
  "cost_structure": [
    {"category": "LOE", "pct_of_revenue": 0.18, "trend": "stable", "vs_peers": "below median"},
    {"category": "GP&T", "pct_of_revenue": 0.08, "trend": "declining", "vs_peers": "in-line"},
    {"category": "SG&A", "pct_of_revenue": 0.05, "trend": "stable", "vs_peers": "below median"},
    {"category": "D&A", "pct_of_revenue": 0.12, "trend": "increasing", "vs_peers": "above median"},
    {"category": "Interest", "pct_of_revenue": 0.07, "trend": "declining", "vs_peers": "above median"}
  ],
  "operating_leverage": "moderate — high fixed costs from D&A, but LOE scales with production"
}
```

---

### Skill 3.3: competitive-moat-analysis

**Action:** Identify competitive advantages and their durability.

Output (part of `business_model.json`):
```json
{
  "competitive_advantages": [
    {
      "type": "Asset Quality",
      "description": "Low-decline PDP base with 10+ year reserve life",
      "durability": "high",
      "evidence": "RLI of 12.5 years vs peer median 8.2"
    },
    {
      "type": "Hidden Asset",
      "description": "Embedded royalty portfolio not reflected in equity valuation",
      "durability": "high",
      "evidence": "Royalties generate ~$200M/yr at zero cost"
    }
  ]
}
```

---

### Skill 3.4: business-model-assembly

**Action:** Combine Skill 3.1 + 3.2 + 3.3 into one file.
**Output:** `data-base/companies/{TICKER}/analysis/business_model.json`

Add metadata:
- `created_at`: ISO8601
- `valid_until`: created_at + 2 years
- `trigger_update_if`: ["M&A", "segment change", "strategy pivot"]

## Validation

| Check | Rule | Severity |
|-------|------|----------|
| `business_model.json` exists | File present | ERROR |
| MECE compliance | sum(pct_of_total) between 0.98 and 1.02 | ERROR |
| >= 2 revenue segments | revenue_segments length >= 2 | WARNING |
| >= 1 competitive advantage | competitive_advantages length >= 1 | WARNING |
| Cost structure present | cost_structure length >= 3 | WARNING |
| Metadata valid | created_at + valid_until present | ERROR |

## Output

| File | Description |
|------|-------------|
| `data-base/companies/{TICKER}/analysis/business_model.json` | MECE business decomposition |

## Lifecycle

This file is **long-lived**. It does NOT re-run on every update.
Update triggers: M&A, pivot, segment change, or when `valid_until` expires.

## Next Phase

Phase 4 (Industry). Requires `profile.json` + `research.md`.
