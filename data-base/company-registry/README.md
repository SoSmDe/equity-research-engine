# Company Registry

Auto-populated master index of all companies processed by ERB.

## How it works

1. User runs `brief {TICKER}`
2. Phase 1 determines company_type and sector
3. Phase 1 writes to profile.json AND registers company here
4. Next time any phase needs type/sector —
   check registry.json first (instant lookup, no re-research)

## Schema

registry.json entry:
```json
{
  "TICKER": {
    "name": "Full Company Name",
    "type": "reit|growth|mature_value|cyclical|financial|pre_revenue",
    "sector": "data_centers|real_estate|banking|...",
    "sub_sector": "colocation|net_lease|commercial_banking|...",
    "exchange": "NYSE|NASDAQ|...",
    "added": "YYYY-MM-DD",
    "last_updated": "YYYY-MM-DD"
  }
}
```

## Valid Types
- mature_value (KO, JNJ, MSFT)
- growth (SNOW, CRWD, SHOP)
- cyclical (FCX, CAT, NUE)
- financial (JPM, GS, V)
- reit (DLR, PLD, O)
- pre_revenue (early-stage biotech, pre-profit tech)

## Valid Sectors
(will be defined when sectors/ folder is populated)

## Auto-populate Rules
- Phase 1 MUST register every new company
- If company already in registry — Phase 1 reads type/sector
  from here instead of guessing
- Manual override: edit registry.json directly to fix
  misclassification
