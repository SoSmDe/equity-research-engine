# Company Type: growth

## Description

Fast-growing companies, often unprofitable or early in profitability. Revenue growth is the primary driver of valuation. Valued on revenue multiples, gross profit multiples, and path-to-profitability metrics. Common in SaaS, cloud infrastructure, cybersecurity, e-commerce, and platform businesses. These companies prioritize market share capture and revenue scale over near-term profitability, with the expectation that operating leverage will drive margin expansion over time.

**Archetypes:** Snowflake (SNOW), CrowdStrike (CRWD), Datadog (DDOG), Shopify (SHOP), Cloudflare (NET), MongoDB (MDB), Palantir (PLTR), HubSpot (HUBS), Monday.com (MNDY), Confluent (CFLT).

**Key characteristics:**
- Revenue growth >20% YoY (often 30-60%+ for earlier-stage)
- Often GAAP unprofitable due to heavy S&M and R&D investment
- High gross margins (>70% for software, >50% for marketplace/platform)
- Recurring revenue models (subscriptions, consumption-based)
- Significant stock-based compensation (SBC) as portion of total comp
- Negative or low free cash flow in early years, transitioning to positive
- Valued primarily on EV/Revenue, EV/Gross Profit, and Rule of 40
- Land-and-expand go-to-market motions with net revenue retention >110%

---

## Key Metrics — Formulas, Ranges, and Interpretation

### SaaS / Recurring Revenue Metrics

**Annual Recurring Revenue (ARR)**
- Formula: `MRR × 12` or `sum of all active annualized subscription values at period end`
- Where: `MRR = Monthly Recurring Revenue = sum of all active monthly subscription values`
- Why it matters: ARR is the single most important top-line metric for subscription businesses. It represents the annualized run-rate of committed recurring revenue, excluding one-time fees, professional services, and usage overages. ARR growth rate is the primary driver of revenue multiples.
- Note: Some companies (e.g., Snowflake) use consumption-based models where ARR is harder to define. In those cases, use remaining performance obligations (RPO) and annualized revenue run-rate.
- Not a GAAP metric: ARR is a company-reported KPI. Verify the company's definition matches expectations (does it include usage? Multi-year contracts? Ramps?).

**Monthly Recurring Revenue (MRR)**
- Formula: `ARR / 12` or `sum of all active monthly subscription values`
- Why it matters: More granular than ARR, enables month-over-month trend analysis. MRR decomposition reveals growth quality.
- MRR Decomposition:
  - New MRR: revenue from new customers acquired in the period
  - Expansion MRR: revenue increase from existing customers (upsell, cross-sell, price increases)
  - Contraction MRR: revenue decrease from existing customers (downgrades)
  - Churned MRR: revenue lost from customers who cancelled
  - Net New MRR = New MRR + Expansion MRR - Contraction MRR - Churned MRR

**Net Revenue Retention (NRR) / Net Dollar Retention (NDR)**
- Formula: `(Starting ARR + Expansion - Contraction - Churn) / Starting ARR × 100` for a cohort over 12 months
- Why it matters: The most important indicator of product-market fit and pricing power. NRR >100% means the company grows revenue from existing customers even with zero new customer acquisition. High NRR = compounding revenue base, lower required S&M spend for growth.
- Ranges:
  - >130% = exceptional, best-in-class (Snowflake, Datadog at peak). Indicates massive upsell/cross-sell potential. Often consumption-based models.
  - 120-130% = elite. Strong expansion motion. (CrowdStrike, MongoDB)
  - 110-120% = good. Healthy expansion with manageable churn. (HubSpot, Monday.com)
  - 100-110% = adequate. Expansion roughly offsets contraction and churn. Revenue growth fully dependent on new logos.
  - <100% = net churn. Existing customer base is shrinking. Revenue growth requires accelerating new customer acquisition to overcome the hole. Red flag.
- Trend matters: NRR declining from 130% to 115% over 4 quarters signals saturation within existing accounts or competitive pressure.

**Gross Revenue Retention (GRR)**
- Formula: `(Starting ARR - Contraction - Churn) / Starting ARR × 100`
- Why it matters: Shows churn and downgrade impact WITHOUT expansion. Reveals the "leaky bucket" independent of upsell motion. GRR cannot exceed 100%.
- Ranges: >95% = excellent stickiness. 90-95% = healthy. 85-90% = manageable but watch. <85% = high churn, product or market fit issue.

**Logo Churn Rate (Customer Churn)**
- Formula: `Customers Lost in Period / Customers at Start of Period × 100` (annualized)
- Why it matters: Distinct from revenue churn. High logo churn with stable revenue retention means small customers churn but large customers expand. Low logo churn with low revenue retention means customers stay but don't grow.
- Ranges: <5% annual = excellent. 5-10% = acceptable for SMB-focused. 10-15% = concern, especially for enterprise. >15% = red flag, investigate product-market fit.
- Segmentation: always break logo churn by customer size tier (enterprise, mid-market, SMB). Enterprise churn >5% annual is a serious signal.

### Unit Economics

**Customer Acquisition Cost (CAC)**
- Formula: `Total S&M Spend in Period / New Customers Acquired in Period`
- Note: Some analysts use `(S&M Spend + portion of R&D + portion of G&A) / New Customers` for fully loaded CAC.
- Why it matters: Measures the investment required to acquire each new customer. Rising CAC indicates market saturation, increased competition, or declining marketing efficiency.
- Ranges: Highly sector-dependent. Absolute $ matters less than LTV/CAC ratio and payback period.
- Watch for: CAC rising faster than ARPU. If the company needs to spend more to acquire customers who pay less, unit economics are deteriorating.

**Customer Lifetime Value (LTV)**
- Formula: `ARPU × Gross Margin / Annual Revenue Churn Rate`
- Alternative: `ARPU × Gross Margin × Average Customer Lifespan (in years)`
- Where: `Average Customer Lifespan = 1 / Annual Revenue Churn Rate`
- Why it matters: Theoretical total gross profit from a customer over their entire relationship. Core input to LTV/CAC.
- Sensitivity: LTV is highly sensitive to churn rate assumptions. At 5% annual churn, lifespan = 20 years. At 15%, lifespan = 6.7 years. Small changes in churn dramatically shift LTV.

**LTV/CAC Ratio**
- Formula: `LTV / CAC`
- Why it matters: The fundamental unit economics metric. Shows how much value each customer generates relative to acquisition cost. If LTV/CAC < 1, the company destroys value on every customer acquired.
- Ranges:
  - >5x = excellent, may indicate under-investment in growth (could grow faster)
  - 3-5x = healthy and sustainable. The target zone for most growth companies.
  - 2-3x = acceptable but tightening. Watch for further deterioration.
  - 1-2x = concerning. CAC payback is long, risk of capital destruction.
  - <1x = unsustainable. Company loses money on every customer. Requires dramatic churn improvement or ARPU increase.
- Note: LTV/CAC >5x for a rapidly growing company may mean it should be spending MORE on S&M.

**CAC Payback Period**
- Formula: `CAC / (Monthly ARPU × Gross Margin)` → result in months
- Alternative: `CAC / (Annual ARPU × Gross Margin) × 12` → result in months
- Why it matters: Measures how long it takes to recover the acquisition cost from gross profit. Shorter payback = faster capital recycling, less funding needed.
- Ranges:
  - <12 months = excellent. Capital efficient growth.
  - 12-18 months = good. Standard for efficient SaaS.
  - 18-24 months = acceptable. Typical for mid-market / enterprise sales.
  - 24-36 months = long. May be acceptable for enterprise with high NRR.
  - >36 months = concerning. Heavy upfront investment with long recovery. Requires very low churn to justify.

### Growth Efficiency Metrics

**Rule of 40**
- Formula: `Revenue Growth Rate (%) + FCF Margin (%)` or alternatively `Revenue Growth Rate (%) + EBITDA Margin (%)`
- Example: 35% revenue growth + 10% FCF margin = Rule of 40 score of 45
- Why it matters: Balances growth and profitability into a single metric. A company growing 60% at -20% margins (score: 40) is equal in this framework to a company growing 20% at 20% margins (score: 40). The best companies exceed 40 while still growing rapidly.
- Ranges:
  - >60 = elite, best-in-class (early CrowdStrike, Datadog in hypergrowth). Extremely rare sustained.
  - 40-60 = good. Demonstrates growth with emerging profitability or high growth offsetting losses.
  - 25-40 = below standard. Need to see clear trajectory toward 40.
  - <25 = concerning. Neither growing fast enough nor profitable enough.
- Evolution: As growth decelerates, profitability must increase to maintain the score. A company that goes from 50% growth / -10% margin (40) to 25% growth / 5% margin (30) is deteriorating.
- Variant: Some analysts use EBITDA margin instead of FCF margin. Specify which is used. FCF margin is stricter and preferred because it captures SBC and capex reality.

**Magic Number**
- Formula: `Annualized Net New ARR / Prior Quarter S&M Spend`
- Where: `Annualized Net New ARR = (Current Quarter ARR - Prior Quarter ARR) × 4`
- Why it matters: Measures S&M efficiency. For every $1 spent on S&M last quarter, how many $ of annualized new ARR were generated? Guides investment decisions on whether to accelerate or decelerate sales hiring.
- Ranges:
  - >1.5 = highly efficient. Company should aggressively increase S&M spend.
  - 1.0-1.5 = efficient. Healthy return on S&M investment. Scale S&M spend.
  - 0.5-1.0 = acceptable. Returns are positive but moderate. Optimize before scaling.
  - <0.5 = inefficient. S&M spend is generating poor returns. Investigate sales cycle, product-market fit, or market saturation.
- Limitation: Lumpy enterprise deals can distort quarterly magic number. Use trailing 4-quarter average for enterprise-focused companies.

**Net New ARR per S&M Dollar (S&M Efficiency)**
- Formula: `Net New ARR / S&M Spend`
- Why it matters: Similar to magic number but without the annualization and lag. More intuitive: for every dollar of S&M, how much new ARR was created?
- Ranges: >$1.00 = efficient. $0.50-$1.00 = typical. <$0.50 = investigate.

**Revenue per Employee**
- Formula: `Total Revenue / Total Employees`
- Why it matters: Proxy for operational efficiency and scalability. Should increase over time as the company scales. Declining revenue per employee suggests the company is hiring faster than it is growing.
- Ranges (SaaS): >$300K = very efficient. $200-300K = good. $150-200K = typical for scaling. <$150K = early stage or inefficient.
- Trend: should increase 5-15% annually for scaling growth companies.

### Profitability Metrics (Growth Context)

**Gross Margin**
- Formula: `(Revenue - COGS) / Revenue × 100`
- Why it matters for growth: High gross margins are a prerequisite for the growth model to work. Gross profit funds S&M, R&D, and G&A. Low gross margins mean the company needs massive scale before operating leverage kicks in.
- Ranges (SaaS):
  - >80% = best-in-class (pure software, minimal hosting costs). Datadog, CrowdStrike.
  - 70-80% = strong. Standard for SaaS. Adequate margin for heavy S&M investment.
  - 65-70% = acceptable. May include hardware component, professional services, or high hosting costs.
  - <65% = red flag for SaaS. Investigate whether this is truly a software business or has significant services/hardware mix.
- Ranges (marketplace/platform): >50% = strong. 30-50% = typical (depends on take rate and fulfillment model). <30% = low margin, need very high volume.
- Trend: Gross margin should be stable or expanding as the company scales (hosting cost efficiencies, price increases, mix shift to higher-margin products).

**Non-GAAP Operating Margin**
- Formula: `(Revenue - COGS - S&M - R&D - G&A + SBC Add-back) / Revenue × 100`
- Why it matters: Growth companies often report non-GAAP metrics that add back SBC. This shows operating leverage trajectory before dilution impact.
- Ranges: >20% = profitable and efficient. 0-20% = approaching profitability. -20% to 0% = burning but manageable. <-20% = heavy investment phase, monitor cash runway.
- IMPORTANT: Always present GAAP and non-GAAP side by side. Non-GAAP alone can be misleading if SBC is 20%+ of revenue.

**GAAP Operating Margin**
- Formula: `EBIT / Revenue × 100`
- Why it matters: The real operating profitability including SBC. Many growth companies are GAAP-profitable on a non-GAAP basis but deeply unprofitable on GAAP.
- Red flag: Non-GAAP operating margin is +15% but GAAP is -10%. The 25 pp gap is SBC — that is real dilution.

**Stock-Based Compensation (SBC) as % of Revenue**
- Formula: `SBC Expense / Revenue × 100`
- Why it matters: SBC is real compensation cost paid in equity rather than cash. High SBC inflates non-GAAP margins and dilutes shareholders. Investors increasingly penalize excessive SBC.
- Ranges:
  - <10% = efficient. Rare for high-growth, typical for more mature growth companies.
  - 10-20% = typical for growth-stage companies. Acceptable if growth is >30%.
  - 20-30% = elevated. Tolerable only for very early-stage hypergrowth (>50% revenue growth).
  - >30% = excessive. Massive dilution destroying per-share value. Red flag regardless of growth rate.
- Trend: SBC as % of revenue MUST decline over time. If it stays flat or rises as growth decelerates, management is not disciplining comp structure.
- Impact: Calculate dilution-adjusted returns. If SBC is 20% of revenue and revenue multiple is 10x, each year SBC creates ~2% dilution to existing shareholders.

**FCF Margin**
- Formula: `FCF / Revenue × 100`
- Why it matters: For growth companies, FCF margin shows real cash generation. Many growth companies generate positive FCF even while GAAP unprofitable because of SBC (non-cash) and deferred revenue (cash collected upfront).
- Ranges: >15% = strong. 5-15% = healthy. 0-5% = breakeven. -10% to 0% = modest burn. <-10% = significant burn, assess cash runway.

### Cash Position Metrics

**Cash Runway**
- Formula: `(Cash + Short-term Investments) / Monthly Cash Burn Rate`
- Where: `Monthly Cash Burn = -Operating Cash Flow / 12` (if negative)
- Result in months.
- Why it matters: For pre-profit growth companies, cash runway determines survival and need for dilutive financing.
- Ranges: >36 months = comfortable. 24-36 months = adequate. 12-24 months = watch closely, may need to raise. <12 months = critical, fundraising imminent, dilution risk.
- If FCF is already positive, cash runway is infinite — focus shifts to FCF margin and conversion.

**Deferred Revenue Growth**
- Formula: `(Current Deferred Revenue - Prior Period Deferred Revenue) / Prior Period Deferred Revenue × 100`
- Why it matters: Deferred revenue = cash collected for services not yet delivered. Growing deferred revenue is a leading indicator of future recognized revenue. For annual subscription SaaS, deferred revenue growth should track or exceed ARR growth.
- Red flag: Revenue growing 30% but deferred revenue growing only 10% — may indicate shift to shorter contract terms, or future revenue deceleration.

**Remaining Performance Obligations (RPO)**
- Formula: Company-reported metric = total contracted but unrecognized revenue
- Why it matters: Broader than deferred revenue because it includes the full value of multi-year contracts, not just the billed portion. RPO growth is a forward indicator.
- Ranges: RPO growth > revenue growth = acceleration ahead. RPO growth < revenue growth = potential deceleration.
- Short-term RPO (to be recognized within 12 months) is more useful than total RPO.

### Cohort Analysis

**Net Dollar Retention by Cohort**
- Formula: For each acquisition cohort (e.g., Q1 2023 customers), track ARR at 12, 24, 36 months post-acquisition
- Why it matters: Reveals whether newer cohorts behave differently from older ones. If recent cohorts show lower NRR, expansion opportunities may be saturating or the company is acquiring lower-quality customers.
- Healthy pattern: All cohorts >100% NRR at 12 months. Newer cohorts should be comparable to or better than older ones.
- Warning pattern: Newer cohorts showing 105% NRR vs older cohorts at 120%. Indicates go-to-market is reaching less ideal customer segments.

**Cohort Revenue Contribution**
- Formula: Track cumulative revenue from each customer cohort over time
- Why it matters: A company with high NRR generates a "wedding cake" chart where each cohort's revenue layer grows over time. Flat or shrinking cohort layers indicate churn pressure.

---

## Phase 2 — Additional Data to Collect

### Core SaaS Metrics
- ARR / MRR (current and trailing 8 quarters, to calculate growth trajectory)
- Net Revenue Retention / Net Dollar Retention (quarterly for trailing 8 quarters)
- Gross Revenue Retention (if disclosed)
- Customer count: total, by tier (enterprise, mid-market, SMB), and by geography
- Customers >$100K ARR (or company-specific large customer threshold): count and growth
- Average Revenue per Customer (ARPU) or Average Contract Value (ACV): by segment and trend
- RPO and short-term RPO (trailing 8 quarters)
- Deferred revenue balance (trailing 8 quarters)

### Unit Economics Data
- S&M spend as % of revenue (quarterly, trailing 8 quarters)
- CAC if disclosed (rare for public companies — may need to estimate)
- LTV/CAC or CAC payback if disclosed
- Calculated Magic Number (quarterly, trailing 8 quarters)
- Number of new customers per quarter (for CAC calculation)

### Operational Metrics
- Employee count by function (if disclosed): engineering, sales, G&A
- Revenue per employee (quarterly, trailing 8 quarters)
- R&D as % of revenue (quarterly)
- G&A as % of revenue (quarterly)
- SBC: total $ and as % of revenue (quarterly, trailing 8 quarters)
- Diluted share count trend (quarterly, trailing 8 quarters) — measure net dilution

### Product / Platform Metrics
- Number of products / modules / SKUs
- Multi-product adoption rate (% of customers using 2+ products)
- Platform usage metrics if consumption-based (e.g., data processed, queries, compute hours)
- Gross margin by product if available (professional services vs software)

### Go-to-Market Structure
- Sales model: direct enterprise, inside sales, product-led growth (PLG), channel/partner
- Geographic revenue split and growth by region
- Partner ecosystem: channel revenue as % of total, marketplace presence
- Free tier / freemium conversion metrics if PLG

### Competitive Landscape
- TAM / SAM / SOM estimates (from company, analyst reports, or calculated)
- Market share and share trajectory
- Key competitors and their growth rates (for relative performance)
- Win rates if disclosed in earnings calls or analyst days

---

## Phase 5 — Additional Analysis

### Rule of 40 Analysis
- Calculate Rule of 40 for trailing 8 quarters: `Revenue Growth % + FCF Margin %`
- Plot trend: is the score improving (margin expansion offsetting growth deceleration) or deteriorating?
- Decompose: what is driving changes? Growth deceleration? Margin expansion? Both?
- Stress test: if revenue growth decelerates 10 pp, can margin expansion close the gap to maintain >40?
- Comparison: rank against peer group. Top-quartile Rule of 40 in the peer set = premium valuation deserved.

### Path to Profitability Analysis
- Non-GAAP operating margin trend (quarterly, trailing 8 quarters). Is there a clear trajectory toward positive?
- GAAP vs non-GAAP gap: is SBC narrowing as % of revenue?
- FCF margin trend: when does FCF inflect positive? Has it already?
- Operating leverage by line item: S&M as % of revenue (should decline), R&D as % of revenue (may hold flat), G&A as % of revenue (should decline).
- Timeline estimate: based on current trajectory, when will the company achieve (a) non-GAAP profitability, (b) GAAP profitability, (c) sustained positive FCF?

### Unit Economics Assessment
- Calculate or estimate LTV/CAC: is it >3x?
- CAC payback period: is it <24 months?
- Magic Number trend: is S&M efficiency improving or deteriorating?
- New customer growth vs S&M growth: if S&M is growing faster than new customer adds, efficiency is declining.
- ARPU expansion: is revenue per customer increasing? Driven by price increases, upsell, or usage growth?

### Revenue Quality and Sustainability
- Recurring vs non-recurring revenue split (subscriptions vs professional services vs one-time)
- NRR trend: stable, improving, or declining?
- Customer concentration: top 10 customers as % of ARR. >25% = concentration risk for growth companies.
- Cohort analysis: are newer customer cohorts exhibiting similar NRR to older ones?
- Revenue predictability: what % of next-quarter revenue is visible from existing contracts? (RPO / forward revenue)

### Cash Burn and Runway Analysis
- Monthly cash burn rate (operating cash flow if negative)
- Cash runway in months at current burn rate
- If cash runway <24 months and FCF negative: flag dilution risk from capital raise
- Cash flow from operations vs FCF: separate out capex, capitalized software, acquisition spend
- FCF to GAAP Net Income bridge: identify SBC and deferred revenue contributions

### Competitive Position and TAM Penetration
- Current revenue as % of TAM (TAM penetration). <5% = early innings, massive runway. 5-15% = scaling. >15% = nearing saturation, growth deceleration expected.
- Market share trend: gaining, stable, or losing
- Relative growth: is the company growing faster or slower than the market?

---

## Phase 6 — Assumption Overrides

### Revenue Growth Deceleration Curve
- Growth companies experience law of large numbers: 50%+ growth rates are unsustainable as the revenue base scales.
- Model deceleration framework:
  - If current growth >60%: decelerate 8-12 pp per year
  - If current growth 40-60%: decelerate 5-8 pp per year
  - If current growth 25-40%: decelerate 3-5 pp per year
  - If current growth 15-25%: decelerate 1-3 pp per year
  - Floor: long-term growth converges to 10-15% for successful platform companies, or 5-10% for niche players.
- NRR-driven growth: `Organic Growth ≈ NRR - 100% + New Logo ARR Growth`. If NRR is 120% and new logo growth is 15%, total growth ≈ 35%.
- Adjust deceleration speed for: market expansion (slower deceleration), competition (faster deceleration), new product launches (may temporarily re-accelerate).

### Margin Expansion (Operating Leverage)
- Model each OpEx line item separately:
  - **S&M as % of revenue**: should decline 200-400 bps per year as the company benefits from brand awareness, word-of-mouth, expansion revenue (which has near-zero acquisition cost), and PLG flywheel. From 50%+ at early stage → 25-35% at scale.
  - **R&D as % of revenue**: holds roughly flat at 15-25% of revenue. R&D does not leverage as aggressively because product development needs to continue. May decline modestly from 30%+ → 18-22%.
  - **G&A as % of revenue**: should decline 100-200 bps per year. G&A scales sub-linearly with revenue (finance, legal, HR headcount grows slower than revenue). From 15%+ early stage → 7-10% at scale.
- Total OpEx leverage: combined OpEx as % of revenue should decline 300-600 bps per year in the expansion phase.
- Terminal operating margin for successful SaaS: 25-35% non-GAAP, 15-25% GAAP (after SBC).

### SBC Assumptions
- Model SBC as % of revenue declining over time: from 20-30% early stage → 10-15% at scale → <10% at maturity.
- If management is not showing SBC leverage (flat or rising % of revenue), flag as concern and model conservatively.
- Dilution impact: calculate annual dilution from SBC and RSU vesting. Typically 3-6% at growth stage, target <2% at scale.
- Model diluted share count increasing until buybacks begin (usually when FCF is sustainably positive and growth <25%).

### FCF Inflection
- Model FCF turning positive when: Non-GAAP operating margin exceeds CapEx as % of revenue.
- For SaaS: CapEx is typically 3-7% of revenue (hosting, data centers) + 5-10% capitalized software development.
- FCF turns positive typically when revenue reaches $1-2B for companies with 70%+ gross margins and moderate S&M efficiency.
- Once FCF is positive, model FCF margin expanding 200-400 bps per year toward 20-30% terminal FCF margin.

### Working Capital Dynamics (SaaS Negative Working Capital)
- SaaS companies typically have negative net working capital because:
  - Deferred revenue (liability): cash collected upfront for annual subscriptions, recognized over 12 months
  - Low receivables: enterprise customers may pay annually upfront
  - Low inventory: software companies have minimal physical inventory
- Model deferred revenue growing roughly in line with ARR growth
- Working capital should be a modest cash source (not use) for SaaS companies. Model NWC as slight tailwind to FCF.

### Tax Rate
- Many growth companies have significant NOL carryforwards from years of losses.
- Model 0% effective tax rate until cumulative GAAP pre-tax income exceeds cumulative NOL balance.
- After NOL exhaustion: ramp to 15-21% ETR over 2-3 years (depending on jurisdiction mix, R&D credits, and IP structure).
- For companies with significant international revenue: may sustain lower ETR (12-18%) due to IP in favorable jurisdictions.

---

## Phase 7 — Model Overrides

### Income Statement Structure
- Revenue: build from ARR model if SaaS. Components:
  - Beginning ARR + New Logo ARR + Expansion ARR - Contraction ARR - Churned ARR = Ending ARR
  - Recognized revenue = average of beginning and ending ARR (simplified) or quarterly cohort model
  - Non-recurring revenue (professional services, one-time): model as % of total revenue, declining over time
- COGS: hosting/infrastructure + customer support + professional services delivery. Model as (1 - Gross Margin %) × Revenue.
- S&M: model as % of revenue, declining per leverage assumptions above
- R&D: model as % of revenue, roughly flat
- G&A: model as % of revenue, declining per leverage assumptions above
- SBC: model explicitly as separate line. Show GAAP and non-GAAP operating income.
- D&A: typically small for software. Model from capitalized software amortization + PP&E depreciation.
- Interest: from cash/investment income (growth companies often have large cash balances from IPO/raises) minus interest on any debt (often convertible notes).
- Tax: per NOL and ETR assumptions above
- Shares: model diluted count increasing 2-5% annually from SBC vesting, declining if/when buybacks begin

### Balance Sheet Structure
- Cash & investments: beginning + FCF + financing activities (debt raises, equity raises)
- Deferred revenue: model growth in line with ARR growth
- Capitalized software: cumulative R&D capitalization minus amortization
- PP&E: typically small. CapEx minus depreciation.
- Convertible debt: if applicable, model conversion or maturity
- Equity: accumulated deficit (negative retained earnings is normal), additional paid-in capital from SBC and equity raises

### Cash Flow Statement Structure
- Operating: Net Income (often negative) + D&A + SBC (large non-cash add-back) + Change in Deferred Revenue (positive = cash tailwind) + Change in Working Capital
- Investing: CapEx + Capitalized Software + Acquisitions
- Financing: Equity raises + Debt issuance/repayment + Proceeds from employee stock plans
- Key insight: SaaS companies can have positive operating cash flow while GAAP unprofitable because SBC is a large non-cash charge and deferred revenue provides cash upfront.

### Comparable Companies Analysis
- **Primary multiples:**
  - EV/Revenue (NTM): the default multiple for growth companies.
    - Growth >40%: 15-30x (elite growers with strong NRR and Rule of 40 >60)
    - Growth 30-40%: 10-20x
    - Growth 20-30%: 6-12x
    - Growth <20%: 4-8x (transitioning toward mature_value multiples)
  - EV/Gross Profit (NTM): adjusts for gross margin differences across peers. Preferred when comparing companies with materially different gross margins (e.g., 65% vs 82%). Typical range: 20-50x for high growth, 10-20x for moderate growth.
  - Rule of 40 Score: not a multiple, but critical for relative ranking and multiple justification.
- **Secondary multiples:**
  - EV/Revenue (TTM): use when NTM estimates are unreliable or consensus is thin
  - EV/ARR (NTM): if ARR is disclosed, more precise than revenue for SaaS-pure companies
  - P/S (NTM): equity-based revenue multiple. Less useful than EV-based for companies with significant cash or debt.
- **Avoid:**
  - P/E: usually negative or extremely high due to GAAP losses or thin margins. Misleading.
  - EV/EBITDA: EBITDA is often negative or distorted by SBC treatment. Not standard for growth.
- **Peer selection criteria:** Same sector (SaaS, cybersecurity, cloud infra), similar growth rate (within 10 pp), similar margin profile, similar NRR range. Size match less critical than growth/margin match. Minimum 4 peers, target 6-8.

### DCF Model — Growth Company Adjustments
- **Projection period:** 7-10 years (longer than mature_value because the company needs time to reach steady-state margins)
- **UFCF calculation:** Same formula, but expect negative UFCF in years 1-3, inflecting positive in years 3-5.
- **If FCF is negative in Year 5:** do NOT calculate terminal value using Gordon Growth Model on negative FCF. Instead:
  - Option A: Extend projection period until FCF is positive (Year 7-10), then apply terminal value.
  - Option B: Use exit multiple method. Apply target EV/Revenue or EV/EBITDA multiple to projected Year 5 metrics. This is common for growth companies.
- **Discount rate (WACC):** typically higher than mature_value due to higher beta.
  - Beta: 1.2-2.0 for growth companies (use 2-year weekly vs NASDAQ or S&P 500)
  - Cost of equity: 10-16% (higher beta + higher ERP for smaller / more volatile companies)
  - Most growth companies have minimal debt, so WACC ≈ Cost of Equity
  - WACC range: 10-14% for growth companies (vs 7-9.5% for mature_value)
- **Terminal growth rate:** 3.0-5.0% (higher than mature_value because these companies are becoming the large companies of the future). Must still be below long-term nominal GDP growth.
- **Terminal margin assumption:** critical input. Model steady-state operating margin at terminal year. For SaaS: 25-35% non-GAAP operating margin at maturity. For marketplace: 20-30%.
- **Terminal value as % of total DCF:** typically 70-85% for growth companies (vs 55-75% for mature). This is expected due to back-loaded cash flows.
- **Sensitivity table:** WACC (rows: 10%, 11%, 12%, 13%, 14%) × Terminal Revenue Multiple or Terminal Growth Rate (columns). Show implied share price.

### Additional Model Rows (Below Net Income)
- ARR (if SaaS): ending ARR by year
- ARR Growth Rate: YoY %
- NRR Assumption: input driving expansion ARR
- Rule of 40: Revenue Growth % + FCF Margin %
- SBC as % of Revenue: explicit tracking
- SBC Dilution: annual dilution from vesting
- Diluted Share Count: increasing from SBC, potentially declining later from buybacks
- Revenue per Employee: Revenue / headcount assumption
- FCF Margin: FCF / Revenue × 100
- FCF Conversion: FCF / GAAP Net Income (may be negative/meaningless if NI is negative; use FCF / Non-GAAP NI)
- Gross Margin: tracking stability
- Non-GAAP Operating Margin: GAAP OpInc + SBC / Revenue
- GAAP Operating Margin: comparison
- Implied Magic Number: calculated from modeled ARR growth and S&M spend
- Cash Balance: ending cash (for runway assessment in early years)
- Deferred Revenue: ending balance

---

## Phase 8 — Valuation Notes

### Primary Valuation: EV/Revenue and EV/Gross Profit
- Apply NTM median peer EV/Revenue multiple to estimated NTM revenue
- Adjust multiple for: relative growth rate, relative NRR, relative Rule of 40, relative gross margin
- Premium/discount framework:
  - +20-30% premium for: NRR >130%, Rule of 40 >60, growth >40% with improving margins
  - Peer median for: NRR 110-120%, Rule of 40 = 40-50, growth 25-35%
  - -10-20% discount for: NRR <110%, Rule of 40 <40, growth <25%, high SBC
  - -20-30% discount for: NRR <100%, Rule of 40 <25, decelerating growth with no margin progress
- Weight: 40-50% of blended valuation
- EV/Gross Profit as secondary lens: normalizes for margin differences. Use when comparing companies with >15 pp gross margin spread.

### Secondary Valuation: DCF
- DCF as described in Phase 7, with extended projection period
- DCF for growth companies has wider confidence interval due to more assumptions (margin trajectory, deceleration speed)
- Weight: 20-30% of blended valuation
- Key DCF sanity checks:
  - Implied terminal revenue: is it realistic given TAM?
  - Implied terminal margin: is it achievable given comparable mature companies in the sector?
  - Implied terminal growth: should be 3-5%, not more

### Cross-Check: Implied Growth Rate
- Formula: Reverse-engineer the revenue growth rate implied by the current market valuation
- Method: given current EV and an assumed terminal margin and discount rate, what revenue CAGR is the market pricing in?
- If implied growth rate is higher than management guidance or analyst estimates, the stock may be overvalued
- If implied growth rate is lower than company's historical growth, the stock may be undervalued or the market is pricing in deceleration

### Cross-Check: TAM-Based Ceiling
- Calculate maximum achievable revenue = TAM × realistic market share (typically 10-25% for a category leader)
- Implied terminal revenue from DCF should not exceed this ceiling
- If DCF implies >25% market share, assumptions are too aggressive

### Avoid
- P/E: often meaningless (negative earnings). Only use if company has achieved sustained GAAP profitability.
- Dividend Yield: growth companies do not pay dividends. Capital is reinvested.
- Book Value: intangible-heavy businesses. Book value is not meaningful.

### Blended Target Price
- Weighted average: 40-50% EV/Revenue comps + 20-30% DCF + 20-30% EV/Gross Profit comps
- Show range: bear case (10th percentile peer multiple × conservative growth), base case (median multiple × base growth), bull case (75th percentile multiple × optimistic growth)
- For high-uncertainty growth companies, the bear-to-bull range may be 50-100%+ wide. This is normal. Present the range and explain key swing factors.

### Rating Framework
- Strong Buy: >30% upside with improving fundamentals (accelerating growth, expanding margins, rising NRR)
- Buy: 15-30% upside with stable fundamentals
- Hold: -15% to +15% (wide neutral zone reflects higher uncertainty)
- Sell: >15% downside with deteriorating fundamentals
- Strong Sell: >30% downside with structural deterioration (declining NRR, decelerating growth, no margin progress)

---

## Phase 9 — Report Sections

### Required Sections
1. **Investment Thesis** (1 paragraph): growth narrative, TAM opportunity, competitive positioning, path to profitability, key risks
2. **Company Overview**: business model, products, go-to-market (direct vs PLG vs channel), customer segments, competitive landscape
3. **SaaS / Unit Economics Dashboard**: ARR, NRR, GRR, LTV/CAC, CAC payback, Magic Number — all with trends
4. **Growth Analysis**: revenue growth trajectory, deceleration analysis, organic vs inorganic, geographic expansion, new product contributions
5. **Path to Profitability**: margin trend analysis, operating leverage by line item, FCF inflection timeline, SBC trajectory
6. **Valuation**: EV/Revenue comps, EV/Gross Profit comps, DCF summary, implied growth rate cross-check, TAM ceiling analysis
7. **Risk Factors**: 3-5 key risks — competition, growth deceleration, churn acceleration, dilution from SBC, customer concentration
8. **Catalysts**: 2-3 upside (new product launch, large enterprise wins, margin inflection, M&A) and 2-3 downside (macro slowdown, competitive loss, NRR decline)

### Required Charts
1. **Revenue Growth & Rule of 40 Trend**: dual-axis chart with revenue growth rate (bar, left axis) and Rule of 40 score (line, right axis) over 8 quarters + 5 years projected
2. **Path to Profitability Waterfall**: stacked area chart showing S&M, R&D, G&A as % of revenue over time, with gross margin line overlay. Shows operating leverage visually.
3. **NRR / GRR Trend**: line chart of NRR and GRR over 8+ quarters. NRR declining toward 100% is a critical warning chart.
4. **Unit Economics Summary**: bar chart of LTV/CAC ratio by quarter with CAC Payback Period overlay
5. **Revenue Composition**: stacked bar showing recurring vs non-recurring revenue, or by product/segment
6. **ARR Bridge / Waterfall**: waterfall chart showing Beginning ARR → New Logo → Expansion → Contraction → Churn → Ending ARR (quarterly)
7. **SBC as % of Revenue Trend**: line chart showing SBC/Revenue declining over time. If flat or rising, it is a dilution red flag chart.
8. **Peer Comparison Scatter**: scatter plot with Revenue Growth (x-axis) vs EV/Revenue multiple (y-axis), with each peer labeled. Shows relative valuation positioning.

### Summary Line 3 (one-liner for report header)
Format: `EV/Rev: [X]x | Rev Growth: [X]% | Rule of 40: [X] | NRR: [X]% | Gross Margin: [X]%`

---

## Transition Signals

### growth → mature_value (Maturation)
- Revenue growth decelerates below 20% for 4+ consecutive quarters
- FCF is sustainably positive for 4+ quarters
- Rule of 40 driven more by profitability than growth (e.g., 15% growth + 25% FCF margin = 40)
- Company initiates dividend or significant buyback program
- NRR stabilizes around 110-115% (still expanding but moderating)
- SBC as % of revenue drops below 10%
- Action: begin transitioning valuation framework toward P/E, EV/EBITDA, FCF Yield. Blend growth and mature_value multiples during transition (typically 2-3 year overlap).

### growth → pre_revenue (De-growth / Pivot)
- Revenue growth turns negative or product-market fit is lost
- NRR drops below 90% sustained
- Major product pivot or strategy change
- Cash runway becomes primary concern again
- Action: reclassify to pre_revenue, shift focus to TAM validation and cash runway

### growth → distressed
- Revenue declining with accelerating churn (NRR <85%)
- Cash runway <12 months with no clear path to profitability
- Multiple down-rounds of financing or distressed debt
- Key talent departures and customer losses
- Action: shift to distressed valuation framework, focus on liquidation value and restructuring scenarios
