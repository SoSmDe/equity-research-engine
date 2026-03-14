# Deep Research Skill vs Raw Web Search: Comparative Evaluation Report

**Date:** March 7, 2026
**Scope:** 5 evaluation pairs across different domains
**Pipeline A (report.md):** Claude deep-research skill — search, filter, verify, structure per criteria
**Pipeline B (report2.md):** Raw Claude web-search — no scaffolding, no structural enforcement

---

## TL;DR

The deep-research skill produces reports that **consistently pass all eval assertions** (structure, citations, methodology, limitations). Raw web-search produces reports with **wider factual coverage and more sources** but **fails structural requirements every time**. The skill's value is not in finding better information — it's in enforcing analytical discipline that raw search cannot self-impose.

---

## Eval-by-Eval Results

### Eval 1: GLP-1 Drugs & US Obesity Market

| Dimension | Deep Research (report.md) | Raw Search (report2.md) |
|-----------|--------------------------|------------------------|
| Word count | ~6,000 | ~3,700 |
| Sources | 18 | 40 |
| Required sections (7/7) | **7/7 PASS** | **3/7 FAIL** (missing Synthesis, Limitations, Recommendations, Methodology) |
| Eval assertions pass | **9/9** | **~5/9** |

**Key difference:** Report2 has over double the sources (40 vs 18), including ICER white paper, KFF Medicaid analysis, RAND, Gallup obesity decline data, and PMC clinical papers. Report2 catches the obesity rate dropping to 37% — arguably the most newsworthy fact in the topic — while report.md misses it. Report2's safety coverage (pancreatitis meta-analysis of 62 RCTs, gallbladder complications, suicidality signals) is substantially deeper. However, report.md's Synthesis section ("Access-Efficacy Paradox," "two-tier obesity treatment system") delivers analytical value that report2 doesn't attempt.

**Verdict:** Report.md wins on eval criteria. Report2 is the strongest "losing" report across all five pairs.

---

### Eval 2: Rust vs Go for HFT Systems

| Dimension | Deep Research (report.md) | Raw Search (report2.md) |
|-----------|--------------------------|------------------------|
| Word count | ~4,500 | ~5,500 |
| Sources | 20 | 32 |
| Required sections (7/7) | **7/7 PASS** | **5/7 FAIL** (missing Limitations, Methodology) |
| Eval assertions pass | **9/9** | **~7/9** |

**Key difference:** Report2 provides a better practical reference — Decision Framework ("Choose Rust When / Choose Go When / Choose Both"), Risk Assessment tables with Severity/Mitigation, broader ecosystem coverage (NautilusTrader, Barter-rs, TickGrinder, go-trader). Report.md has superior critical thinking: explicitly questions the Virtu Financial Go latency claim ("warrants skepticism"), includes a Limitations section acknowledging survivorship bias in migration stories, and the Synthesis identifies three cross-cutting patterns.

**Verdict:** Report.md wins. Report2 is a better handbook; report.md is a better analysis.

---

### Eval 3: NVIDIA's AI Accelerator Moat

| Dimension | Deep Research (report.md) | Raw Search (report2.md) |
|-----------|--------------------------|------------------------|
| Word count | ~5,000 | ~3,200 |
| Sources | 18 | 20 |
| Required sections (7/7) | **7/7 PASS** | **4/7 FAIL** (missing Synthesis, Limitations, Recommendations, Methodology) |
| Eval assertions pass | **9/9** | **~5/9** |

**Key difference:** Report2 catches the NVLink Fusion strategy (Amazon Trainium4 adopting NVLink — turning a competitor into a platform customer), the Rubin/Feynman roadmap table, sovereign AI as a $30B revenue category, NIM microservices (2.4x inference speedup), and a Moat Assessment Framework scoring 8 dimensions at 8.5/10. Report.md has the novel insight that networking moat may be more durable than CUDA, a Counterevidence Register (AMD benchmark discrepancy: 40% vs 74%), and a Claims-Evidence Table with confidence levels.

**Verdict:** Report.md wins on structure. Report2 has better forward-looking content.

---

### Eval 4: Nuclear Energy for AI Data Centers

| Dimension | Deep Research (report.md) | Raw Search (report2.md) |
|-----------|--------------------------|------------------------|
| Word count | ~5,300 | ~3,200 |
| Sources | 18 | 25 |
| Required sections (7/7) | **7/7 PASS** | **3/7 FAIL** (missing Synthesis, Limitations, Recommendations, Methodology) |
| Eval assertions pass | **9/9** | **~5/9** |

**Key difference:** Report.md produces the best Synthesis across all five pairs — "Nuclear's real value proposition is risk management, not cost minimization" reframes the entire LCOE debate. The Limitations section engages counterevidence (solar+storage at $25.11/MWh). Report2 has the Lazard LCOE table (existing nuclear at $30-40/MWh — the key data point explaining existing-plant economics), timeline milestone table, waste/water/HALEU risk coverage, ADVANCE Act details, X-energy deal specifics, and China's Linglong One context.

**Verdict:** Report.md wins. But report2's Lazard table alone is worth importing.

---

### Eval 5: US Commercial Real Estate Risks

| Dimension | Deep Research (report.md) | Raw Search (report2.md) |
|-----------|--------------------------|------------------------|
| Word count | ~5,200 | ~3,500 |
| Sources | 16 | 42 |
| Required sections (7/7) | **7/7 PASS** | **4/7 FAIL** (missing Synthesis, Limitations, Recommendations, Methodology) |
| Eval assertions pass | **9/9** | **~5/9** |

**Key difference:** Report2 has nearly triple the sources (42 vs 16), adds two entire risk categories absent from report.md (multifamily oversupply and lease restructuring wave), and provides unique data points: Moody's 24% vacancy peak projection, CMBS office delinquency at 12.3% by January 2026, 1,788 banks exceeding 300% CRE-to-equity (vs report.md's 59 among top 158), $145B catastrophic insurance losses in 2025, 13% entry-level hiring decline from AI, and a five-point feedback loop diagram connecting all risks. Report.md delivers "Extend-and-Pretend Endgame" as a novel pattern, insurance as a hidden value destruction catalyst, and a municipal fiscal impact recommendation.

Report2 also has a "Risk Interaction and Compounding Effects" section that functions as an informal Synthesis — the closest any report2 has come to delivering this missing section.

**Verdict:** Report.md wins on eval. Report2 is the most comprehensive factual treatment in any pair.

---

## Aggregate Scorecard

| Metric | Deep Research (5 reports) | Raw Search (5 reports) |
|--------|--------------------------|----------------------|
| Eval assertions pass rate | **45/45 (100%)** | **~27/45 (~60%)** |
| Required sections (7/7) | **5/5 reports pass** | **0/5 reports pass** |
| Average word count | ~5,200 | ~3,500 |
| Average sources | 18 | 32 |
| Has Synthesis | 5/5 | 0/5 |
| Has Limitations | 5/5 | 0/5 |
| Has Methodology | 5/5 | 0/5 |
| Has Recommendations | 5/5 | 1/5 (partial in CRE) |
| Has counterevidence | 5/5 | 0/5 |
| Has claims-evidence table | 3/5 | 0/5 |
| Critical source skepticism | 4/5 | 0/5 |

---

## What the Deep Research Skill Actually Does

Based on five pairs, the skill's contribution breaks down into three categories:

### 1. Structural Enforcement (100% impact)

This is the skill's primary value. It forces generation of Synthesis, Limitations, Recommendations, and Methodology sections that raw search never produces. These sections are not cosmetic — they contain the highest analytical value in each report:

- Synthesis sections identify cross-cutting patterns invisible in individual findings
- Limitations sections engage counterevidence and build reader trust
- Methodology sections make the research auditable
- Recommendations sections translate analysis into action

Without the skill, Claude produces competent factual summaries. With the skill, it produces analytical documents.

### 2. Analytical Discipline (high impact)

The skill appears to enforce several analytical behaviors:

- **Counterevidence engagement:** Every report.md includes at least one "here's why this analysis might be wrong" section. No report2 does this.
- **Source skepticism:** Report.md questions specific claims (Virtu Financial Go latency, AMD self-reported benchmarks, solar-only LCOE comparisons). Report2 accepts sources at face value.
- **Novel insight generation:** Synthesis sections consistently produce 2-3 non-obvious analytical conclusions that go beyond summarizing sources. Examples: "networking moat may outlast CUDA," "nuclear's value is risk management not cost minimization," "insurance as hidden value destruction."
- **Confidence calibration:** Claims-evidence tables with explicit confidence levels appear in 3/5 reports.

### 3. Information Retrieval (negative impact)

This is the skill's weakness. Across all five pairs:

- Raw search averages 32 sources vs skill's 18 (78% more)
- Raw search consistently finds higher-authority sources (ICER, KFF, RAND, Lazard, Brookings, Columbia Business School, PMC papers)
- Raw search covers more dimensions of each topic (report2 adds multifamily risk, nuclear waste, health equity, HALEU supply)
- Raw search catches newsworthy data points that the skill misses (obesity rate decline, Moody's vacancy peak projection, NVLink Fusion strategy)

The skill's search/filter/verify pipeline appears to trade breadth for structure. It retrieves fewer sources but wraps them in stronger analytical scaffolding.

---

## Recommendations for Improvement

### For the Deep Research Skill

1. **Increase source target from 15-18 to 25-35.** The skill's structural advantage is overwhelming, but its information retrieval is consistently narrower than raw search. Setting a higher source floor would close the factual gap while preserving analytical rigor.

2. **Add a "factual coverage check" pass.** After initial findings are assembled, run a verification search asking "what major dimensions of this topic have I not covered?" Report2 consistently finds risk categories and data points that report.md misses entirely.

3. **Import report2's table/framework habits.** Decision frameworks, risk assessment tables, timeline milestones, and LCOE comparison tables consistently appear in report2 but not report.md. These are high-value visual formats that improve readability without sacrificing analytical depth.

4. **Require at least one quantitative counterpoint per finding.** The skill already does counterevidence in Limitations, but embedding "the other side" within each finding (as report2's CRE "Risk Interaction" section does) would strengthen inline analysis.

### For Raw Web Search (if structural compliance is desired)

1. **Add a mandatory post-generation pass** that checks for and generates: Synthesis (patterns + novel insights), Limitations (counterevidence + gaps + uncertainty), Recommendations (immediate + next steps + further research), and Methodology (process + sources + verification).

2. **Add source skepticism prompting.** Raw search accepts all sources uncritically. A simple prompt addition ("for each major claim, note if the source has potential bias or if contradictory evidence exists") would significantly improve analytical quality.

3. **Add confidence calibration.** Even a simple HIGH/MEDIUM/LOW per claim would improve reader trust.

---

## Bottom Line

The deep-research skill is not a better search engine — it's a **structural discipline layer** that transforms factual retrieval into analytical documents. Its 100% eval pass rate vs raw search's 0% on required sections is not a marginal difference; it's the difference between a research report and a topic summary.

The optimal configuration would combine the skill's structural enforcement and analytical discipline with raw search's broader sourcing and factual coverage. The fix is straightforward: teach the skill to search wider while keeping the scaffolding that makes its output analytically valuable.