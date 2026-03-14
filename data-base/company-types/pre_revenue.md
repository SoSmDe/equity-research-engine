# Company Type: pre_revenue

## Description

Early-stage companies with no or minimal revenue. Valued on TAM potential, team, technology, milestone trajectory, and funding runway. High uncertainty requires scenario-heavy, probability-weighted approaches. Traditional DCF is unreliable because there are no stable cash flows to discount. Instead, use milestone-based valuation (rNPV), comparable transactions, scenario-weighted outcomes, and burn rate analysis. Examples: early Rivian (pre-delivery scale), Phase III biotech before approval, pre-revenue fintech with users but no monetization.

---

## Milestone-Based Valuation

### Framework

Pre-revenue companies are valued by the probability of achieving future states, not by current cash flows. The approach:

1. Identify 3-5 key binary milestones between current state and sustained profitability
2. Assign probability of success to each milestone (cumulative probability declines at each gate)
3. Estimate the company's value conditional on achieving each milestone (using comparable exits, revenue multiples at scale, or DCF from the point revenue begins)
4. Probability-weight the outcomes: Value = Σ(probability_i × value_if_milestone_i_achieved)
5. Discount to present at a rate reflecting the extreme risk (15-30% depending on stage)

### Biotech Milestone Chain (example)

| Stage | Cumulative Probability | Transition Rate (this step) | Typical Timeline | Value Inflection |
|---|---|---|---|---|
| Preclinical → Phase I | ~8% cumulative from here | Preclinical → IND: 60-70% | 1-3 years | Modest — proof of concept only |
| Phase I → Phase II | ~15% from Phase I | Phase I → II: 52% | 1-2 years | Moderate — safety established, dose selected |
| Phase II → Phase III | ~30% from Phase II | Phase II → III: 28% | 2-3 years | Large — efficacy signal is the critical de-risk |
| Phase III → NDA Filing | ~50% from Phase III | Phase III → NDA: 58% | 2-4 years | Very large — pivotal data in hand |
| NDA Filing → Approval | ~70% from NDA | NDA → Approval: 85% | 1-2 years | Moderate incremental — regulatory risk remains |
| Approval → Commercial Launch | ~85% from Approval | Approval → Launch: ~95% | 0.5-1 year | Final de-risk — manufacturing and market access |

Overall probability of a preclinical compound reaching approval: approximately 5-8%. Overall probability from Phase I entry: approximately 10-12%.

### rNPV (Risk-Adjusted NPV)

rNPV = NPV of projected post-launch cash flows × cumulative probability of reaching commercial launch.

Calculation steps:
1. Estimate peak sales (year of maximum revenue) based on TAM, market share, pricing
2. Build a revenue curve: ramp-up (3-5 years), peak (2-4 years), decline (patent cliff, competition)
3. Apply gross margin, operating expenses, tax to get post-launch free cash flows
4. Discount post-launch FCF at commercial-stage discount rate (10-15%)
5. Multiply NPV by cumulative probability of success from current stage
6. Subtract remaining R&D costs to reach market (probability-weighted at each stage)
7. Add cash on balance sheet (at face value — it is real, not probabilistic)

This method is standard in biotech equity research (EvaluatePharma, Datamonitor, sell-side coverage).

---

## Burn Rate Analysis

### Definitions

**Gross Burn Rate** = Total monthly cash operating expenses (salaries, rent, R&D costs, SGA) before any revenue. This is the rate at which the company consumes cash assuming zero revenue.

**Net Burn Rate** = Gross Burn − Monthly Revenue (if any). For truly pre-revenue companies, Net Burn = Gross Burn.

**Monthly Burn Rate (shortcut)** = (Cash at Period Start − Cash at Period End) / Number of Months. Use operating cash flow from the cash flow statement for a cleaner measure (removes financing activity noise from equity raises).

### Cash Runway

Cash Runway (months) = Cash & Cash Equivalents / Monthly Net Burn Rate.

| Runway | Assessment | Implication |
|---|---|---|
| >36 months | Very comfortable — can afford to miss milestones and pivot | Rare, typically right after large funding round |
| 24-36 months | Comfortable — standard runway post-Series B/C | Management has time to execute without distraction |
| 18-24 months | Adequate — should begin fundraising planning | 6+ months needed to close a round, so real runway for operations is shorter |
| 12-18 months | Tight — actively fundraising or should be | Dilution risk is real and increasing; may accept worse terms |
| 6-12 months | Critical — dilution imminent, down-round risk | Management attention split between operations and survival |
| <6 months | Existential — going concern risk | Equity likely worthless unless rescue financing or M&A |

### Implied Funding Need

Calculate: how many additional funding rounds are needed to reach breakeven or sustained profitability?

Steps:
1. Estimate months to profitability (or next major milestone that changes the valuation)
2. Compare to current runway
3. Gap = additional funding needed = (months to profitability − current runway) × monthly burn rate
4. Estimate dilution per round: typical VC round sells 15-25% of the company

If a company needs 3+ more rounds to reach profitability, current equity holders face 40-60%+ cumulative dilution.

---

## TAM/SAM/SOM Framework

### Definitions

**TAM (Total Addressable Market):** The entire revenue opportunity if the company achieved 100% market share. This is the theoretical ceiling.
- Top-down: use industry research (Gartner, IDC, Grand View Research) for total market revenue
- Bottom-up: number of potential customers × annual revenue per customer (ARPU)
- TAM is aspirational — no company captures 100%. But it defines the upper bound.

**SAM (Serviceable Addressable Market):** The portion of TAM that the company can realistically target with its current product, geography, and business model. Typically 10-40% of TAM depending on how broad the product is.
- Filter TAM by: geography served, customer segments targeted, product fit
- Example: a US-only fintech's SAM is the US portion of the global fintech TAM

**SOM (Serviceable Obtainable Market):** The realistic market share the company can capture in 3-5 years given competition, go-to-market, and execution. Typically 1-5% of SAM for early-stage companies.
- Based on: competitive landscape, sales capacity, growth rate, switching costs
- Cross-check: does the implied SOM growth rate require faster customer acquisition than comparable companies achieved?

### Valuation Sanity Check Using TAM

**Implied TAM Penetration** = Current Enterprise Value / TAM.

| Implied Penetration | Assessment |
|---|---|
| <1% | Conservative — valuation implies modest success even in a large market |
| 1-5% | Reasonable — achievable penetration for a strong competitor in a large market |
| 5-15% | Aggressive — requires dominant market position or winner-take-most dynamics |
| 15-30% | Very aggressive — requires near-monopoly or market is smaller than claimed |
| >30% | Implausible unless the company defines the market (e.g., Uber defined ride-sharing TAM) |

Also check: at what TAM penetration does the current valuation make sense on a revenue multiple basis? If the company needs >20% penetration at a 10x revenue multiple to justify its valuation, it is aggressively priced.

---

## Per-User / Per-Unit Metrics

### Revenue Metrics

**ARPU (Average Revenue Per User):** Total Revenue / Average Active Users. Report monthly (ARPU/mo) and annualized (ARPU/yr). For pre-revenue companies with freemium models, ARPU of paying users is more meaningful than blended ARPU.

**ARPPU (Average Revenue Per Paying User):** Revenue / Paying Users. This isolates the monetization quality of converted users.

### Engagement Metrics

**DAU/MAU Ratio** = Daily Active Users / Monthly Active Users. Measures how frequently users engage.

| DAU/MAU | Assessment | Comparable |
|---|---|---|
| >50% | Exceptional — daily habit | Social media apps (Instagram, WhatsApp) |
| 25-50% | Strong — frequent usage | Communication tools, gaming, productivity apps |
| 15-25% | Moderate — regular but not daily | News apps, marketplaces, some SaaS |
| <15% | Weak — infrequent engagement | Occasional-use tools, travel booking |

**Retention Curves:** Plot the percentage of a user cohort that returns in month 1, 2, 3, ..., 12. Healthy products show a retention curve that flattens (reaches an asymptote) above 20-30%. If the curve keeps declining toward zero, the product has no long-term stickiness.

### Conversion and Acquisition

**Conversion Rate (Free → Paid):**

| Rate | Assessment |
|---|---|
| >10% | Excellent — strong product-market fit and clear value proposition |
| 5-10% | Good — healthy conversion, typical for strong freemium products |
| 2-5% | Average — room for optimization, but viable |
| <2% | Weak — value proposition unclear, monetization barrier too high, or wrong audience |

**Customer Acquisition Cost (CAC):** Total sales and marketing spend / New customers acquired. Include all fully-loaded costs: marketing spend, sales team salaries, onboarding costs, free trial costs.

**LTV/CAC Ratio** = Customer Lifetime Value / CAC. For pre-revenue or early-revenue companies, LTV is estimated from ARPU × expected customer lifetime (1/monthly churn rate).

| LTV/CAC | Assessment |
|---|---|
| >5x | Very efficient — may be under-investing in growth |
| 3-5x | Strong — unit economics work, can scale profitably |
| 1-3x | Marginal — unit economics are borderline, need to improve retention or reduce CAC |
| <1x | Broken — acquiring customers at a loss, not sustainable |

**CAC Payback Period** = CAC / (Monthly ARPU × Gross Margin). Measures months to recover acquisition cost.

| Payback | Assessment |
|---|---|
| <6 months | Excellent — fast capital recovery |
| 6-12 months | Good — typical for healthy SaaS |
| 12-18 months | Acceptable — but cash-intensive during scaling |
| >18 months | Concerning — requires significant upfront capital to grow |

---

## Comparable Transaction Analysis

### Sources

- Recent funding rounds (from Crunchbase, PitchBook, company press releases) — provides private market valuations at similar stages
- M&A transactions of comparable-stage companies — provides exit valuations
- IPO pricing of companies that were pre-revenue at listing (biotech IPOs, EV SPACs)

### Adjustment Factors

When comparing to transactions, adjust for:
- **Stage difference:** later stage = 2-5x higher valuation for same company, all else equal
- **Market conditions:** bull market rounds can be 30-50% higher than bear market for same quality
- **Sector premium:** AI/biotech may trade at 2-3x premium to fintech at same stage due to TAM assumptions
- **Management team quality:** serial founders with exits command 20-50% premium
- **IP / moat strength:** patents, regulatory approval, network effects justify premium

### Expression Formats

| Metric | When to Use | Example |
|---|---|---|
| EV / TAM Penetration | When TAM is well-defined | $2B EV / $50B TAM = 4% implied penetration |
| EV / Active Users | Consumer tech, social, marketplace | $500M EV / 5M users = $100/user |
| EV / Monthly Active Users | When engagement matters | $1B EV / 20M MAU = $50/MAU |
| EV / Molecular Target | Biotech pipeline | $800M EV / 3 clinical programs = $267M/program |
| EV / MW capacity | Clean energy, data center | $3B EV / 500 MW = $6M/MW |
| EV / Forward Revenue | When revenue is starting | $5B EV / $200M NTM revenue = 25x |
| EV / Bookings or Pipeline | Enterprise SaaS pre-revenue | $1B EV / $50M bookings = 20x bookings |

---

## Scenario-Weighted Valuation

### Framework

For pre-revenue companies, a single-point DCF is unreliable. Instead, model 3-5 discrete scenarios and probability-weight them.

### Standard Three-Scenario Model

**Bear Case (20-30% weight):**
- Fails key milestone (Phase III failure, product launch delays, regulatory rejection)
- Requires dilutive emergency funding at down-round valuation
- Pivot to secondary indication/product/market may preserve some value
- Terminal outcome: acqui-hire ($50-200M for tech), salvage value of IP (biotech), or zero

**Base Case (40-50% weight):**
- Hits key milestone on time or with modest delay
- Moderate adoption curve — achieves SOM at expected rate
- Requires 1-2 additional funding rounds at flat-to-up valuations
- Terminal outcome: IPO at market multiples or strategic acquisition at 3-5x invested capital

**Bull Case (20-30% weight):**
- Exceeds milestone expectations (faster enrollment, better efficacy, viral adoption)
- Faster-than-expected revenue ramp or market expansion
- Competitive moat proves durable — winner-take-most dynamics emerge
- Terminal outcome: premium IPO, competitive bidding in M&A, or breakout growth trajectory

### Calculation

Probability-Weighted Value = Σ(probability_i × scenario_value_i)

Discount the probability-weighted value to present at a high discount rate reflecting pre-revenue risk:
- Biotech (Phase I/II): 20-30%
- Biotech (Phase III): 15-20%
- Pre-revenue tech (pre-PMF): 25-35%
- Pre-revenue tech (post-PMF, pre-monetization): 15-25%
- Pre-revenue hardware/EV: 20-30%

### Example

| Scenario | Probability | Value/Share | Weighted |
|---|---|---|---|
| Bear (Phase III fails) | 25% | $5 | $1.25 |
| Base (Approval, moderate launch) | 50% | $40 | $20.00 |
| Bull (Blockbuster launch) | 25% | $80 | $20.00 |
| **Probability-Weighted Value** | | | **$41.25** |
| Discount to present (20%, 2 years) | | | **$28.65** |

---

## Dilution Modeling

### Key Concepts

**Pre-money valuation:** The company's value before new investment.
**Post-money valuation:** Pre-money + new investment amount.
**Ownership dilution per round** = New Investment / Post-Money Valuation.

### Typical Round Economics

| Round | Typical Raise | Dilution | Implied Valuation Step-Up |
|---|---|---|---|
| Seed | $1-5M | 15-25% | N/A (first priced round) |
| Series A | $5-20M | 20-30% | 2-4x Seed post-money |
| Series B | $20-60M | 15-25% | 2-3x Series A post-money |
| Series C+ | $50-200M+ | 10-20% | 1.5-3x prior round |
| Pre-IPO / Crossover | $100-500M+ | 5-15% | 1.2-2x prior round |

### Fully Diluted Share Count

Must include all potential shares:
- Common shares outstanding
- Preferred shares (converted to common at conversion ratio)
- Stock options (treasury method — in-the-money options only)
- Warrants (same treatment as options)
- Convertible notes (converted at conversion price or discount)
- SAFE notes (converted at cap or discount to next round)
- Employee stock option pool (reserved but unissued — typically 10-20% of fully diluted)

### Cumulative Dilution Trajectory

Founders starting at 100% ownership typically hold:
- Post-Seed: 70-80%
- Post-Series A: 50-60%
- Post-Series B: 35-45%
- Post-Series C: 25-35%
- At IPO: 15-25% (including employee option pool dilution)

If the company needs 3+ more rounds, current investors face 30-50% additional dilution from future rounds alone.

---

## Biotech-Specific Considerations

### Pipeline Valuation (Sum-of-Parts)

Each clinical program is valued independently:

**Program Value** = Peak Annual Sales × Royalty Rate (if partnered) or Profit Margin (if self-commercialized) × NPV Factor (annuity over patent life) × Cumulative Probability of Success from Current Stage − Remaining Development Costs (probability-weighted)

Sum across all programs + cash on hand − debt = Enterprise Value.

### Key Inputs for Each Program

- **Peak sales estimate:** Based on patient population × treatment rate × pricing × market share. Use epidemiology data and analogous drug launches. Typical peak sales: $500M-$2B for specialty, $2-10B+ for large primary care.
- **Time to peak:** Typically 3-5 years post-launch for specialty, 5-8 years for primary care.
- **Patent / exclusivity cliff:** Revenue declines 60-90% within 2 years of generic entry. Biologics face less severe biosimilar erosion (30-50% decline over 5 years).
- **Probability of success:** Use historical stage-specific transition rates (see milestone section above), adjusted for: quality of data to date, competitive landscape, regulatory precedent, unmet medical need.

### Typical Discount Rates for Biotech rNPV

| Stage | Discount Rate | Rationale |
|---|---|---|
| Preclinical | 25-30% | Maximum uncertainty — biology, safety, efficacy all unproven |
| Phase I | 20-25% | Safety data emerging but no efficacy signal |
| Phase II | 15-20% | Efficacy signal in hand, but Phase III confirmation needed |
| Phase III | 12-15% | Pivotal data pending — binary outcome but de-risked vs earlier |
| NDA Filed | 10-12% | Regulatory risk only — data package complete |
| Commercial | 8-12% | Standard commercial-stage pharma/biotech risk |

### Platform Optionality

Companies with platform technologies (mRNA, gene therapy vectors, antibody-drug conjugates) have option value beyond their disclosed pipeline. This is hard to quantify but real — the platform can generate additional programs at lower marginal cost. Analysts sometimes add 10-20% to the sum-of-parts NPV for platform value, or value it as 1-3 additional undisclosed programs at early-stage probabilities.

---

## Burn Multiple and Cash Efficiency Benchmarks

### Burn Multiple

Burn Multiple = Net Burn / Net New ARR.

This measures how efficiently the company converts cash burn into revenue growth. Only applicable when the company has some revenue (even if small).

| Burn Multiple | Assessment |
|---|---|
| <1x | Extremely efficient — adding more revenue than cash burned, very rare pre-revenue |
| 1-1.5x | Excellent — strong capital efficiency |
| 1.5-2x | Good — healthy scaling for Series B+ stage |
| 2-4x | Normal for early stage — acceptable if growth rate is high |
| 4-8x | Concerning — cash is being spent inefficiently relative to revenue generation |
| >8x | Poor — likely spending on R&D (biotech) or pre-launch (hardware). Acceptable only with clear milestone justification |

### Cash Efficiency Ratio

Cash Efficiency = Cumulative Revenue / Total Capital Raised.

| Ratio | Assessment |
|---|---|
| >1.0x | Capital efficient — has generated more revenue than total capital raised |
| 0.5-1.0x | Good — approaching capital efficiency |
| 0.2-0.5x | Normal for growth stage — revenue growing but capital-intensive |
| <0.2x | Capital intensive — common for biotech, deep tech, hardware. Needs clear path to scale. |

### Hype-Adjusted Burn Rate

For consumer tech: compare burn rate to comparable companies at the same user/engagement stage, not at the same revenue stage. A company with 10M DAU and $0 revenue burns differently than a company with 0 DAU and $0 revenue — the former has optionality the latter does not.

---

## Transition Triggers

### Pre-Revenue → Growth Company

The company transitions from pre-revenue to growth when:
- **Revenue crosses $10M ARR** (SaaS/tech) or **first commercial product sale reaches meaningful scale** (biotech/hardware)
- **Repeatable sales process** established — not just founder-led deals, but a scalable GTM motion
- **Unit economics are measurable** — CAC, LTV, gross margin can be calculated with real data
- **Revenue visibility** — pipeline/backlog provides 6+ months of forward visibility
- **Positive gross margin** — revenue exceeds direct cost of delivery

At this point, the valuation methodology shifts from scenario-weighted/milestone-based to revenue multiple and growth-adjusted DCF.

### Failed Pre-Revenue Company

Warning signs of a pre-revenue company that will not make the transition:
- **Cash runway <12 months** with no clear funding path and no milestone catalyst
- **Key milestone failure** — Phase III clinical trial fails, product launch misses targets by >50%
- **TAM thesis invalidated** — market did not develop as expected, or a competitor captured it
- **Team departure** — founder/key technical leaders leave before key milestones
- **Pivot required** — original thesis failed, new direction unclear
- **Down-round at >50% valuation cut** — market has re-priced the company's probability of success

---

## Phase 2 — Additional Data to Collect

Standard IS/BS/CF collection PLUS these pre-revenue-specific items:

**Funding history:**
- All prior rounds: date, amount raised, pre-money valuation, post-money valuation, lead investor, round type (Seed, A, B, etc.)
- Outstanding convertible notes, SAFEs, warrants (conversion terms, caps, discounts)
- Current fully diluted share count (include all instruments)
- Cap table summary (founders %, investors %, employee pool %)

**Burn rate and runway:**
- Monthly burn rate (gross and net, from cash flow statement)
- Cash and cash equivalents (most recent quarter-end)
- Cash runway (months) at current burn
- Quarterly burn rate trend (increasing, stable, decreasing)

**User and customer metrics (if applicable):**
- MAU, DAU, DAU/MAU ratio
- Registered users vs active users
- Conversion rate (free → paid, trial → subscription)
- Net user growth (new users − churned users)
- Waitlist size, beta applications, LOIs (letters of intent)

**Product and milestone data:**
- Product stage: concept, prototype, MVP, beta, GA (general availability), scaling
- Key milestones achieved and upcoming (with expected dates)
- Clinical trial status (biotech): phase, enrollment, data readouts, regulatory submissions
- Patent portfolio: granted, pending, key expirations
- Regulatory status: approvals, applications, designations (FDA breakthrough, fast track, orphan)

**Market data:**
- TAM/SAM/SOM estimates with sources
- Competitive landscape: direct competitors, funding levels, product stage
- Partnership/licensing deals (terms if disclosed)

**Sources:** S-1/prospectus, quarterly 10-Q (for public pre-revenue), investor presentations, press releases on funding and milestones, ClinicalTrials.gov (biotech), Crunchbase/PitchBook (private valuations).

## Phase 5 — Additional Analysis

Add to `financial_summary.json`:

```json
{
  "pre_revenue_metrics": {
    "monthly_gross_burn": 8500000,
    "monthly_net_burn": 8200000,
    "cash_and_equivalents": 245000000,
    "cash_runway_months": 30,
    "total_capital_raised": 380000000,
    "last_round_post_money_valuation": 1200000000,
    "fully_diluted_shares": 150000000,
    "tam_estimate": 50000000000,
    "sam_estimate": 12000000000,
    "som_estimate": 600000000,
    "implied_tam_penetration_at_current_ev": 0.03,
    "dau": 2500000,
    "mau": 8000000,
    "dau_mau_ratio": 0.31,
    "conversion_rate_free_to_paid": 0.04,
    "mrr": 300000,
    "arr": 3600000,
    "burn_multiple": 6.5,
    "key_milestone_next": "Phase III data readout",
    "key_milestone_date": "2026-Q4",
    "cumulative_probability_of_success": 0.35,
    "rnpv_per_share": 28.65,
    "scenario_weighted_value_per_share": 41.25
  }
}
```

**Key analytical checks:**

1. **Cash runway vs next milestone** — if milestone is 18 months away and runway is 15 months, the company must raise capital before de-risking. This means dilution at current (pre-milestone) valuation, which is worse for existing shareholders.
2. **Burn rate trajectory** — is monthly burn increasing (scaling up operations) or stable/decreasing (capital discipline)? Increasing burn without corresponding user/milestone progress is a red flag.
3. **Implied TAM penetration at current EV** — if the market is pricing in >15% penetration of a $50B TAM, the valuation assumes dominant market position. Is that realistic given competition?
4. **Comparable stage valuations** — is the company's EV/user or EV/program in line with peers at the same stage? 2x+ premium to peers requires clear justification.
5. **Dilution impact** — model 1-2 additional funding rounds. What is the founder/current-investor ownership at each stage? Does the return still make sense after dilution?
6. **Engagement quality** — high user counts with low DAU/MAU (<15%) suggest vanity metrics. Engaged users (DAU/MAU >25%) are far more valuable.
7. **Burn multiple** — if >4x and the company is post-MVP, capital is not converting efficiently into revenue. Investigate why.
8. **Milestone credibility** — has the team hit prior milestones on time? Serial delays erode credibility and raise execution risk.

## Phase 6 — Assumption Overrides

- **Revenue:** Starts from near-zero. Model an S-curve ramp: slow initial adoption (year 1-2), acceleration (year 3-4), deceleration toward market maturity (year 5+). Anchor to comparable company revenue trajectories at the same stage.
- **Operating expenses:** Front-loaded. R&D is the dominant cost line pre-revenue. SGA ramps with commercial launch. Margins are deeply negative initially (−100% to −500% operating margin is normal).
- **Funding rounds and dilution:** Model explicit dilution events. Each round increases share count by 15-25%. Incorporate warrants, convertible note conversions, and option pool refreshes.
- **Tax rate:** 0% for years of losses. Accumulate NOL carryforwards. Model limited NOL utilization (Section 382 limitations if ownership changes >50%). Do not assume NOLs are fully monetized.
- **Terminal year:** May still be unprofitable. Use revenue exit multiple (EV/Revenue from comparable public companies at similar growth rate) rather than terminal FCF. If profitable by terminal year, standard DCF terminal value applies.
- **Discount rate:** 15-30% depending on stage and sector. Much higher than standard WACC. Reflects binary risk (success/failure), not just systematic risk.
- **Scenario weights:** Bear 20-30%, Base 40-50%, Bull 20-30%. Never use a single scenario — the range of outcomes is too wide.

## Phase 7 — Model Overrides

### IS Structure

Standard IS with these additions:
- **R&D expense detail:** break into programs/products if identifiable
- **SGA ramp:** model separately from R&D as it scales with commercialization
- **Stock-based compensation:** often very large (20-50% of opex) — report with and without SBC
- **Burn Rate row:** Monthly Gross Burn and Net Burn, below operating income
- **Cash Runway row:** Cash / Monthly Net Burn, in months

### Comps Multiples

| Multiple | Formula | When to Use | Typical Range |
|---|---|---|---|
| EV / Forward Revenue | EV / NTM or N+2 Revenue | When revenue is starting or imminent | 10-30x for fast-growth, 5-10x for moderate |
| EV / Active Users | EV / MAU or DAU | Consumer tech, marketplace, social | $10-500/user depending on monetization potential |
| EV / Bookings | EV / Forward Bookings or LOIs | Enterprise pre-revenue with contracts | 8-20x bookings |
| EV / TAM | EV / Total Addressable Market | Early-stage sizing | 1-5% implied penetration is normal |
| EV / Clinical Program | EV / Number of Clinical Programs | Biotech with multiple programs | $100-500M per program depending on stage and indication |
| Price / Last Round | Share Price / Last Private Round Price | Recently public pre-revenue | 0.5-2.0x — below 1x = market disagrees with private valuation |

### DCF Methodology

**Standard DCF is generally not appropriate for pre-revenue companies.** Use instead:

- **rNPV (Risk-Adjusted NPV):** For biotech — NPV of post-launch cash flows × probability of success (see milestone section)
- **Scenario-Weighted DCF:** Build 3-5 scenario models, each with its own revenue ramp and probability. Weighted-average the terminal values.
- **Reverse DCF:** Calculate what revenue/growth the current stock price implies, then assess if those assumptions are reasonable

If DCF is used anyway (e.g., late pre-revenue with revenue imminent):
- Use AFFO or unlevered FCF from the year the company becomes cash-flow positive
- Apply high discount rate (15-25%)
- Terminal growth: 3-5% (higher than mature companies to reflect secular growth)
- Terminal multiple cross-check: implied terminal EV/Revenue should be 3-8x (not 20x+)

### Additional Model Rows
- Monthly Burn Rate (Gross and Net)
- Cash Runway (months)
- MRR / ARR (if any revenue exists)
- User Count (MAU, DAU)
- Conversion Rate (free → paid)
- CAC, LTV, LTV/CAC ratio
- Fully Diluted Share Count (show dilution at each round)
- Burn Multiple (Net Burn / Net New ARR)
- Cumulative Cash Consumed vs Total Capital Raised
- Key Milestone Status (binary: achieved / not achieved / in progress)

## Phase 8 — Valuation Notes

**Primary methods:**
- Comparable transactions (recent funding rounds, M&A of similar-stage companies — adjusting for stage, market, and sector)
- Scenario-weighted valuation (probability × outcome for 3-5 scenarios, discounted to present)
- rNPV for biotech (probability-weighted NPV of pipeline programs)

**Secondary methods:**
- EV/Forward Revenue (when revenue is starting — apply peer multiple to NTM or N+2 revenue)
- Reverse DCF (what does the current price imply about future outcomes? Is it plausible?)
- Sum-of-parts pipeline valuation (biotech — value each program independently)

**Avoid:**
- Standard DCF with terminal value (too speculative with no revenue base — tiny changes in assumptions cause >100% swings in valuation)
- P/E or EV/EBITDA (no earnings exist, ratio is meaningless or negative)
- Book value (assets are mostly cash and IP, neither of which reflects economic value)

**Cross-checks:**
- Implied TAM penetration at current EV — if >15%, valuation is aggressive
- Comparable stage valuation — EV/user or EV/program vs peers
- Implied funding rounds to profitability — at what dilution does current ownership reach breakeven?
- Bear case floor — if the company fails, what is the liquidation/acqui-hire value? This is the downside anchor.

## Phase 9 — Report Sections

**Key sections unique to pre-revenue:**
- Milestone timeline and execution risk assessment (visual timeline with probability gates)
- Funding history and dilution trajectory (chart showing ownership % erosion per round)
- TAM/SAM/SOM sizing (concentric circle chart with implied penetration at current EV)
- Cash runway visualization (burn rate chart with runway countdown)
- Scenario waterfall (bar chart: bear, base, bull values with probability weights)
- Pipeline summary (biotech: program-by-program stage, probability, peak sales, rNPV contribution)
- User engagement funnel (if applicable: registered → active → engaged → paying → retained)
- Comparable transaction table (recent deals at similar stage with valuation metrics)

**Additional charts:**
- Burn Rate Trend (line chart, monthly or quarterly, last 8 quarters)
- Cash Runway Countdown (area chart showing cash balance declining over time, with milestone markers)
- Scenario Sensitivity (tornado chart: which assumptions drive the biggest valuation swings)
- Dilution Waterfall (stacked bar: ownership % pre-round → post-round for each expected round)
- rNPV Bridge (biotech: waterfall showing contribution of each program to total rNPV)

**Summary Line 3 multiples:** EV/Forward Revenue (if any), Burn Rate, Cash Runway (months), Implied TAM Penetration
