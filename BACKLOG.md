# ERB Pipeline Backlog

## Priority 0 — Foundation (DONE)

### Company Registry (DONE)
- Location: `data-base/company-registry/` (project root)
- `registry.json` — auto-populated on every Phase 1 run
- `README.md` — schema + rules
- Phase 1 SKILL.md updated with Registry Update step
- CLAUDE.md updated with path + structure
- Pre-populated with O (Realty Income) from first pipeline run

### Pipeline Systemic Fixes (DONE)
- Root cause analysis of 9 errors from O pipeline run
- 5 fixes applied across 6 SKILL.md files + 3 schema key refs created:
  - FIX 1: Phase 7 Required Rows Checklist (IS/BS/CF) + reit.md additional rows
  - FIX 2: Data Ordering Contract (Phase 2 chronological sort + Phase 9 axis rule + CF tie-out + debt reconciliation)
  - FIX 3: Single Source of Truth (DCF→IS cell reference + cross-tab consistency + Phase 9 canonical sources)
  - FIX 4: REIT Guardrails (Phase 3 segment axis rules + reit.md sanity checks)
  - FIX 5: Schema Key References (`schemas/*.keys.md` for business_model, financial_summary, valuation_summary)
- Patterns fixed: no row checklist (err 4+6+7), no ordering contract (err 2+3), no cross-entity consistency (err 5+9), missing REIT guardrails (err 1+8)

### Sector Profiles (DONE)
- 28 sector folders created in `data-base/sectors/` (each with `overview.md`)
- Sector data structure: `data-base/sectors/{sector}/{sub_sector}/` (summary.json + industry.md + charts/)
- `market-research-reports` skill rewritten: deep-research for data, matplotlib for charts, output Markdown + JSON + PNG
- `generate_sector_charts.py` added: pure matplotlib, 300 DPI, reads summary.json, outputs 4-6 PNGs
- FMP MCP server installed: `financial-modeling-prep` SSE endpoint in `~/.claude/settings.json`
- Phase 2 data source priority updated: FMP MCP → Company IR → Web search
- net_lease sector (real_estate) generated and tested — all 5 charts render correctly

## Priority 1 — Earnings Lifecycle (после теста initial pipeline)

### earnings-analysis (MUST)
- Source: equity-research/skills/earnings-analysis/
- What: Post-earnings update reports (8-12 pages, JPM/GS/MS format)
- Why: Без этого coverage устаревает через 90 дней
- Action: Copy skill → create earnings-update workflow
  (Phase 2→5→6→7→8→earnings-report)

### model-update (MUST)
- Source: equity-research/skills/model-update/
- What: Incremental model updates (не full rebuild Phase 7)
- Why: Быстрее, сохраняет analyst overrides
- Action: Copy skill → integrate as Phase 7 "update" path

## Priority 2 — Living Coverage

### thesis-tracker (SHOULD)
- Source: equity-research/skills/thesis-tracker/
- What: Периодическая валидация thesis.json vs новые данные
- Why: Превращает one-shot report в ongoing research

### catalyst-calendar (SHOULD)
- Source: equity-research/skills/catalyst-calendar/
- What: Multi-company catalyst tracking
- Why: Нужен при coverage 5+ тикеров

## Priority 3 — Earnings Workflow Completion

### earnings-preview (COULD)
- Source: equity-research/skills/earnings-preview/
- What: Pre-earnings scenario analysis
- Why: Preview → Earnings → Update = полный цикл
