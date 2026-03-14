# Company Types

Type-specific overrides for each pipeline phase. The `company_type` field in `profile.json` determines which file to read.

Each phase SKILL.md references this directory:
> **Company Type:** Check `profile.json → company_type`. Read `data-base/company-types/{company_type}.md` for type-specific requirements.

## Available Types

| Type | File | Example Companies |
|------|------|-------------------|
| `mature_value` | [mature_value.md](mature_value.md) | KO, JNJ, PG, MSFT, AAPL |
| `growth` | [growth.md](growth.md) | SNOW, DDOG, NET, CRWD, SHOP |
| `cyclical` | [cyclical.md](cyclical.md) | FCX, SLB, CAT, NUE, DVN |
| `financial` | [financial.md](financial.md) | JPM, GS, CHUBB, MET |
| `reit` | [reit.md](reit.md) | DLR, AMT, PLD, EQR, O |
| `pre_revenue` | [pre_revenue.md](pre_revenue.md) | Early biotech, pre-IPO |
| `conglomerate` | [conglomerate.md](conglomerate.md) | BRK, GE, DHR, HON, MMM |
| `distressed` | [distressed.md](distressed.md) | Restructuring, Ch.11 proximity |
| `platform` | [platform.md](platform.md) | UBER, ABNB, DASH, ETSY |
| `subscription_media` | [subscription_media.md](subscription_media.md) | NFLX, SPOT, DIS+, NYT |

## How It Works

1. Phase 1 sets `company_type` in `profile.json`
2. Every subsequent phase reads the corresponding `.md` file
3. Type file specifies additional data to collect, KPIs to calculate, model structure, valuation methods, and report sections
4. If a type file says nothing for a phase — use default behavior from the phase SKILL.md
