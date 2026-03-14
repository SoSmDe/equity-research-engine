# Skill Evaluation Status

## Tested

### valuation
- **Path:** `equity-engine/skills/valuation/SKILL.md`
- **Iterations:** 3
- **Final score:** 36/36 (100%) with_skill vs 15/36 (41.7%) baseline
- **Assertions:** 36 (WACC decomposition, FEV ratings, counterarguments, conviction, net debt, scenarios, monitoring items, etc.)
- **Key wins:** Net debt fix, DDM exclusion logic, counterarguments section, WACC CAPM breakdown, at-a-glance summary, rating scale
- **Workspace:** `valuation-workspace/`

### deep-research
- **Path:** `equity-engine/skills/deep-research/SKILL.md`
- **Iterations:** 2
- **Final score:** 57/60 (95.0%) with_skill vs 28/60 (46.7%) baseline
- **Assertions:** 12 (exec summary, required sections, 10+ citations, bibliography match, no placeholders, no truncation, 2000+ words, citation-backed claims, validate_report.py, 25+ sources, 2+ tables, inline counterpoints)
- **Key wins:** Structural discipline (Synthesis/Limitations/Methodology never produced by baseline), source breadth raised from 18 to 28 avg, structured tables and inline counterpoints added in iter-2
- **Iter-2 improvements:** Applied review feedback — source target 15→25, coverage audit phase, structured visual elements, inline counterpoints per finding
- **Remaining edge cases:** GLP-1 had "TBD" placeholder (1 report), NVIDIA exec summary 261 words (11 over limit)
- **Workspace:** `deep-research-workspace/`

## Not Tested

| Skill | Path | Notes |
|-------|------|-------|
| 3-statements | `equity-engine/skills/3-statements/SKILL.md` | IS/BS/CF model builder |
| check-model | `equity-engine/skills/check-model/SKILL.md` | Model validation gate |
| comps-analysis | `equity-engine/skills/comps-analysis/SKILL.md` | Comparable company analysis |
| dcf-model | `equity-engine/skills/dcf-model/SKILL.md` | DCF valuation model |
| fred-economic-data | `equity-engine/skills/fred-economic-data/SKILL.md` | FRED API data fetcher |
| market-research-reports | `equity-engine/skills/market-research-reports/SKILL.md` | Sector/industry reports |
| model-builder | `equity-engine/skills/model-builder/SKILL.md` | Financial model orchestrator |
