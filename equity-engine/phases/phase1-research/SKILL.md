# Phase 1: Research

**Goal:** Collect everything about the company. Create structured profile.
**Frequency:** Once per company.
**Quality Gate:** profile.json valid, research.md >= 2000 words, peer_tickers >= 3

## Trigger

"brief {TICKER}", "добавь компанию {TICKER}", "research {TICKER}"

## Prerequisites

None. This is the entry point.

## Skills

### Skill 1.1: workspace-setup

**Action:** Create `data-base/companies/{TICKER}/` with all subdirectories.

```
data-base/companies/{TICKER}/
├── raw_data/
├── analysis/
├── assumptions/
├── model/
├── valuation/
└── outputs/
```

**If exists:** Ask "Компания {TICKER} уже существует. Обновить?"

---

### Skill 1.2: company-deep-dive

**Action:** Web search + deep research → comprehensive company information.
**Output:** `data-base/companies/{TICKER}/research.md`

**Key sources:**
- SEC filings (10-K, 10-Q, DEF 14A, 8-K)
- Company IR page (investor presentations, press releases)
- **Earnings call transcripts (last 2-3 quarters)** — guidance, capital allocation, management tone. Often the most valuable primary source.
- Industry research, competitor filings, news

**Required sections (10):**

1. **Company Overview** — what they do, mission
2. **History & Key Events** — founding, IPO, M&A
3. **Business Model** — how they make money
4. **Products & Services**
5. **Management** (500-800 words total)
   - CEO, CFO + 1-2 other key execs
   - Per exec: current role, prior 2-3 positions, key accomplishments, tenure
   - Board: composition, independence, notable members
   - Insider ownership %

6. **Recent News** (last 6 months)
7. **Competitors** — who and why
8. **Market Position** — market share, tier
9. **Key Risks** (top 5)
10. **Latest Earnings** (if public)

**Format:** Markdown with clear headers. Include source links. Aim for 2000-5000 words.
**Validation:** All 10 sections present, >= 2000 words.

---

### Skill 1.3: profile-builder

**Action:** Extract structured profile from research.md.
**Output:** `data-base/companies/{TICKER}/profile.json`

```json
{
  "ticker": "CRGY",
  "name": "Crescent Energy Company",
  "exchange": "NYSE",
  "sector": "Energy",
  "sub_sector": "E&P",
  "company_type": "cyclical",
  "description": "2-3 sentences",
  "headquarters": "Houston, TX",
  "ceo": "David Rockecharlie",
  "cfo": "Brandi Kendall",
  "employees": 1200,
  "founded": 2021,
  "market_cap_mm": 3400,
  "enterprise_value_mm": 8900,
  "share_price": 10.30,
  "shares_outstanding_mm": 330,
  "website": "https://crescentenergy.com",
  "key_assets": ["Eagle Ford Shale", "Rockies"],
  "key_products": ["Crude Oil", "Natural Gas", "NGLs"],
  "geographic_presence": ["Texas", "Colorado", "Wyoming"],
  "peer_tickers": ["FANG", "DVN", "CTRA", "PR", "MTDR", "CHRD"],
  "recent_events": [],
  "data_sources": [],
  "created_at": "2026-03-03T12:00:00Z",
  "confidence": 0.8
}
```

**`company_type`** — CRITICAL for Phase 8 (Valuation). Determines method weights:

| Type | Description | Primary Valuation |
|------|-------------|-------------------|
| `mature_value` | FCF-generating, profitable (KO, JNJ) | DCF primary |
| `growth` | Fast-growing, may be unprofitable (SaaS) | Revenue multiples / comps |
| `pre_revenue` | Startup, no revenue | Comps / funding rounds / TAM |
| `cyclical` | Commodity, cyclical (E&P, mining) | NAV / SOTP / normalized |
| `financial` | Bank, insurance | Book value / P/TBV / DDM |
| `reit` | REIT | FFO/AFFO multiples, NAV |

**Schema:** See `equity-engine/schemas/profile.schema.json`

## Validation

| Check | Rule | Severity |
|-------|------|----------|
| `ticker` | Non-empty, uppercase, 1-5 chars | ERROR |
| `name` | Non-empty | ERROR |
| `sector` | Non-empty | ERROR |
| `company_type` | One of 6 valid types | ERROR |
| `description` | >= 50 characters | ERROR |
| `peer_tickers` | >= 3 tickers | WARNING |
| `research.md` | File exists, >= 2000 words, 10 sections | ERROR |
| `market_cap_mm` | > 0 | WARNING |
| `confidence` | 0.0-1.0 | ERROR |

## Output

| File | Description |
|------|-------------|
| `data-base/companies/{TICKER}/research.md` | Raw research document |
| `data-base/companies/{TICKER}/profile.json` | Structured company profile |

## Registry Update

After creating profile.json, register the company:

1. Read `data-base/company-registry/registry.json`
2. Add entry for {TICKER}:
   - name: from profile.json → `name`
   - type: from profile.json → `company_type`
   - sector: from profile.json → `sector`
   - sub_sector: from profile.json → `sub_sector`
   - exchange: from profile.json → `exchange`
   - added: today's date
   - last_updated: today's date
3. Write updated registry.json

If {TICKER} already exists in registry:
   - Read type/sector FROM registry (source of truth)
   - Use these values in profile.json
   - Update `last_updated` date

## Next Phase

Phase 2 (Data Collection). Requires `profile.json`.
