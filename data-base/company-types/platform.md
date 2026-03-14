# Company Type: platform

## Description

Two-sided (or multi-sided) marketplace and platform businesses that connect supply and demand, deriving revenue as a percentage of transaction value (take rate) or through subscriptions enabling participation. Valued primarily on GMV-based metrics, unit economics, and engagement. The core analytical challenge is understanding network effects: do more participants on one side attract more on the other, creating a self-reinforcing growth flywheel and defensible moat?

**Archetypes:** Uber (UBER), Airbnb (ABNB), DoorDash (DASH), Etsy (ETSY), Fiverr (FVRR), Roblox (RBLX), Match Group (MTCH), Booking Holdings (BKNG), Mercado Libre (MELI), eBay (EBAY), Instacart (CART), Grab (GRAB).

**Key characteristics:**
- Two-sided or multi-sided market: supply (drivers, hosts, sellers, creators) and demand (riders, guests, buyers, players)
- Cross-side network effects: more supply attracts more demand and vice versa
- GMV (Gross Merchandise/Booking Value) is the primary top-line metric; revenue = GMV x take rate
- Asset-light business model: platform does not own inventory, vehicles, or real estate
- High variable costs in early years (supply/demand incentives, marketing) that decline at scale
- Local or regional network effects: each geography/city is a separate network that must be built individually
- Multi-homing risk: users may participate on multiple competing platforms simultaneously
- Winner-take-most dynamics in many categories (ride-hailing, food delivery) but not all (e-commerce, vacation rentals)
- Contribution margin positive per transaction before marketing is the first key milestone; EBITDA profitability is the second

**Platform typology:**
- **Transaction marketplace** (UBER, ABNB, DASH): facilitates discrete transactions, earns per-transaction fee. GMV-centric.
- **Subscription marketplace** (MTCH, Fiverr Seller Plus): charges subscription for platform access, transaction volume secondary. ARPU-centric.
- **Hybrid** (ETSY, RBLX): combination of transaction fees and subscription/advertising revenue.

---

## Key Metrics — Formulas, Ranges, and Interpretation

### GMV-Based Metrics

**Gross Merchandise Value (GMV) / Gross Booking Value (GBV)**
- Formula: Total dollar value of transactions conducted on the platform in the period. `GMV = Number of Transactions x Average Order Value (AOV)`
- Why it matters: GMV is the broadest measure of platform activity. It captures total economic value flowing through the platform, of which the platform retains a fraction (take rate). GMV growth reflects both user growth and engagement deepening.
- Note: GMV is NOT revenue. A platform with $10B GMV and 15% take rate has $1.5B revenue. Comparing GMV across platforms with different take rates is misleading without normalizing.
- Ranges: Absolute GMV is sector-specific. Growth rates: >30% = rapid scaling. 15-30% = healthy growth. 5-15% = maturing. <5% = saturating.

**Take Rate (Monetization Rate)**
- Formula: `Net Revenue / GMV x 100`
- Why it matters: Measures how effectively the platform monetizes transaction volume. Higher take rate = more revenue per dollar of activity, but take rate has a ceiling — too high, and supply or demand defects to competitors or goes off-platform (disintermediation).
- Ranges by vertical:
  - Ride-hailing: 25-32% (UBER). Includes commission + booking fees + surge pricing.
  - Food delivery: 15-25% (DASH, UBER Eats). Restaurant commissions + delivery fees + advertising.
  - Vacation rental: 12-18% (ABNB). Guest service fee + host service fee.
  - E-commerce marketplace: 10-20% (ETSY 18-20% including ads). Commission + listing + payment processing + ads.
  - B2B marketplace: 5-15%. Lower because transaction values are larger.
  - Gaming platform: 20-30% (RBLX). Developer share = 70-80%.
- Trend: Stable or gradually rising take rate = platform has pricing power and is adding monetization layers (advertising, financial services). Declining take rate = competitive pressure or regulatory limits.
- Composition: Break take rate into components (commission + ads + payments + subscriptions) if disclosed. Advertising take rate growing on a stable commission base is a positive signal.

**Net Revenue**
- Formula: `GMV x Take Rate`
- Why it matters: The actual revenue recognized by the platform. This is the top line in the income statement (not GMV).

### Contribution Economics

**Contribution Margin (per transaction)**
- Formula: `(Net Revenue - Variable Costs per Transaction) / Net Revenue x 100`
- Where: Variable Costs = payment processing (2-3% of GMV), insurance/trust & safety, customer support per transaction, supply-side incentives/guarantees, delivery costs (for delivery platforms)
- Why it matters: Shows the marginal profitability of each transaction before fixed costs (engineering, product, corporate overhead). Positive contribution margin means the platform makes money on each additional transaction; scale then drives operating leverage.
- Ranges: >40% = strong (ABNB-like, low variable costs). 20-40% = healthy for most marketplaces. 10-20% = typical for delivery platforms with high logistics cost. <10% = thin, need massive volume for profitability. Negative = unit economics broken, each transaction loses money.

**Contribution Profit per Transaction**
- Formula: `AOV x Take Rate x Contribution Margin`
- Why it matters: Absolute dollar profit per transaction. Small absolute profit per transaction requires massive volume to cover fixed costs. Platforms with high AOV (ABNB: $200+ booking, BKNG: $300+) achieve profitability faster than low-AOV platforms (DASH: $30 order, UBER: $15 ride).
- Ranges: >$5 per transaction = attractive. $2-5 = workable with high frequency. $0.50-2 = requires very high volume. <$0.50 = extremely thin, question viability.

### User and Engagement Metrics

**Monthly Active Users (MAU) / Daily Active Users (DAU)**
- Formula: Unique users who completed at least one transaction or session in the period
- Why it matters: Measures platform reach and engagement. DAU/MAU ratio indicates engagement depth.
- DAU/MAU ratio ranges: >30% = high daily engagement (social/gaming platform). 15-30% = moderate (marketplace with regular use). <15% = episodic use (travel booking, home services). Each vertical has a natural engagement ceiling.

**Transactions per Active User (Frequency)**
- Formula: `Total Transactions / Average Active Users` in the period
- Why it matters: Frequency drives GMV and LTV. Higher frequency = more monetization per user, higher switching costs (habit formation), and better unit economics.
- Ranges: Ride-hailing: 4-8 trips/month/active rider. Food delivery: 3-6 orders/month/active orderer. Vacation rental: 1-2 bookings/year/active guest. E-commerce marketplace: 2-4 purchases/month/active buyer.
- Trend: Rising frequency = platform is becoming habitual. Declining frequency = competitive pressure or demand saturation.

**Repeat Rate**
- Formula: `Transactions from Repeat Users / Total Transactions x 100`
- Why it matters: High repeat rate means the platform has product-market fit and low marginal acquisition cost for incremental transactions. If >60% of transactions come from repeat users, the platform is working as a retention engine.
- Ranges: >70% = excellent (UBER, ABNB in mature markets). 60-70% = healthy. 50-60% = developing. <50% = acquisition-dependent, high marketing spend required.

**Supply Utilization Rate**
- Formula: `Active Supply Units Used / Total Available Supply Units x 100` in the period
- Where: Supply Units = drivers online, listings available, restaurants active, etc.
- Why it matters: Measures supply-demand balance. Under-utilization means excess supply (good for buyers, bad for supplier economics — suppliers may leave). Over-utilization means supply shortage (long wait times, higher prices — may lose demand).
- Optimal range: 60-80% utilization. Enough slack to maintain service quality but enough demand to keep suppliers engaged and earning.

### Unit Economics

**Customer Acquisition Cost (CAC)**
- Formula: `Total S&M Spend / New Users Acquired` (blended organic + paid)
- Alternative: separate Paid CAC = `Paid Marketing Spend / Paid-Acquired Users` and Organic CAC (effectively $0 per organic user)
- Why it matters: Platforms often have high early CAC driven by supply-side and demand-side incentives. As network effects strengthen, organic user growth increases and blended CAC should decline.
- Ranges: Ride-hailing: $5-15 per rider, $100-500 per driver. Vacation rental: $30-80 per guest, $50-200 per host. E-commerce: $10-40 per buyer, $20-100 per seller. Food delivery: $5-15 per orderer, $50-200 per restaurant.

**Lifetime Value (LTV)**
- Formula: `(Transactions per Year x AOV x Take Rate x Contribution Margin) / Annual Churn Rate`
- Or simplified: `Annual Revenue per User x Contribution Margin x Average Lifespan`
- Why it matters: Total value generated by a user over their platform lifetime. Compare to CAC for unit economics assessment.
- Ranges: LTV varies enormously by vertical. Ride-hailing rider LTV: $100-500. Vacation rental guest LTV: $200-1000. E-commerce buyer LTV: $50-300.

**LTV/CAC**
- Formula: `LTV / CAC`
- Why it matters: Determines whether user acquisition is value-creating. Platforms with strong network effects can achieve very high LTV/CAC because organic acquisition (word-of-mouth, network referrals) drives blended CAC toward zero in mature markets.
- Ranges: >5x = strong, organic flywheel working. 3-5x = healthy. 2-3x = acceptable for early-stage market. <2x = unsustainable acquisition economics unless network effects will improve. >10x = platform may be under-investing in growth.

**Market-Level Payback Period**
- Formula: `Total Investment in Market (supply incentives + demand marketing + local ops) / Monthly Contribution Profit from Market`
- Result in months.
- Why it matters: Platforms often launch market by market (city by city). Each market has its own network effect and its own economics. Some markets become contribution-positive in months; others take years or never break even.
- Ranges: <12 months = efficient market launch (dense urban). 12-24 months = normal. 24-36 months = slow, verify market density supports the business model. >36 months = expensive, may not be worth pursuing.

### Geographic / Market Expansion Metrics

**Market Density Economics**
- Formula: Compare unit economics (contribution margin, frequency, supply utilization) across market types: dense urban, suburban, mid-size city, rural
- Why it matters: Network effects are local. A platform may be highly profitable in New York City but lose money in a mid-size city because supply and demand density is insufficient. Expansion into less dense markets dilutes overall margins.
- Typical pattern: Top 10 metros: contribution margin >30%. Metro 10-50: contribution margin 10-25%. Below top 50: often contribution-negative, subsidized by profitable markets.

**New Market Cohort Performance**
- Formula: Track GMV, take rate, contribution margin, and user growth by market launch cohort (markets launched in same quarter)
- Why it matters: Reveals whether new market economics are improving (learning curve, brand recognition) or deteriorating (moving into less attractive markets).

---

## Phase 2 — Additional Data to Collect

### GMV and Transaction Data
- GMV (quarterly, trailing 8 quarters): total and by segment/vertical/geography if disclosed
- Transaction count and AOV (quarterly)
- Take rate (quarterly): total and decomposed (commission + ads + payments + other)
- Net revenue and cost of revenue (quarterly, to calculate contribution margin)

### User Metrics
- MAU / DAU (quarterly or monthly if disclosed): demand-side and supply-side separately
- Active buyers/riders/guests (demand) and active sellers/drivers/hosts (supply) — quarterly
- Frequency: transactions per active user per month/quarter
- Repeat rate: % of transactions from repeat users
- New user growth: demand-side and supply-side separately
- Multi-homing indicators: if management discloses competitive overlap data or if third-party data (App Annie, SimilarWeb) is available

### Unit Economics Data
- S&M spend (quarterly, trailing 8 quarters): break into demand acquisition, supply acquisition, brand marketing
- Incentive/subsidy spend (quarterly): demand-side incentives (coupons, discounts) and supply-side incentives (driver bonuses, host guarantees) — often embedded in COGS or contra-revenue
- Payment processing costs (quarterly)
- Insurance/trust & safety costs (quarterly)
- Customer support costs (quarterly)
- Delivery/logistics costs (for delivery platforms)

### Geographic Data
- Revenue or GMV by geography (at least by major region: North America, Europe, APAC, LatAm)
- Active users by geography
- Take rate by geography (may vary due to regulation, competition, maturity)
- Contribution margin by geography (if disclosed or estimable)
- Number of active markets/cities and expansion cadence

### Competitive and Regulatory Data
- Market share by geography (if available from industry data)
- Competitor GMV, user counts, take rates (for relative analysis)
- Regulatory environment: gig worker classification laws (AB5 in California, EU directives), price caps on commissions (delivery platforms), tax collection requirements (marketplace facilitator laws)
- Regulatory risk assessment: pending legislation that could increase costs or reduce take rate

---

## Phase 5 — Additional Analysis

### Network Effect Strength Assessment
- **Cross-side network effect test**: Does more supply measurably attract more demand (and vice versa)? Look for: (a) positive correlation between supply density and demand growth by market, (b) declining CAC as supply/demand ratio improves, (c) improving frequency as marketplace liquidity increases.
- **Same-side network effect assessment**: Positive same-side effects (social features, content creation) vs negative same-side effects (competition among suppliers driving down prices/earnings).
- **Multi-homing risk**: How easy is it for users to switch? Ride-hailing: very easy to multi-home (both apps on phone). Airbnb: moderate (listings often exclusive or differentiated). Etsy: moderate (sellers can sell on multiple platforms). High multi-homing risk = weaker network effects and thinner moat.

### Unit Economics Deep Dive
- Calculate contribution margin per transaction for each major segment/geography.
- Trend contribution margin: is it improving (operating leverage) or deteriorating (competitive pressure, higher incentive spend)?
- Break down CAC into paid and organic components. If organic share is growing, blended CAC improves without additional spending — this is the network effect at work.
- Compare LTV/CAC across customer cohorts: are newer cohorts as valuable as older ones?
- Identify the "tipping point" where a market becomes self-sustaining (organic growth > paid growth, contribution margin positive without incentives).

### Take Rate Decomposition and Trajectory
- Break take rate into: base commission + advertising revenue per GMV $ + payment processing margin + subscription/premium services + other
- Advertising take rate is the key expansion lever for mature platforms. UBER, DASH, and ETSY are all growing advertising revenue as a new high-margin monetization layer.
- Model take rate trajectory: base commission stable or slightly increasing + advertising take rate growing 100-200 bps per year + payments margin contribution
- Ceiling analysis: what is the maximum take rate before supply or demand defects? Compare to competitor take rates and market willingness to pay.

### Path to EBITDA Profitability
- Model operating leverage: fixed costs (engineering, product, corporate) grow slower than revenue as GMV scales.
- Incentive wind-down: model demand-side and supply-side incentives declining as network effects strengthen. Incentives as % of GMV should decline from 5-15% in early markets to 1-3% in mature markets.
- S&M leverage: total S&M as % of revenue should decline as organic user growth increases and brand awareness reduces paid acquisition needs.
- Timeline: when does the company achieve (a) contribution margin positive across all major markets, (b) EBITDA positive (after corporate overhead), (c) FCF positive?

### Geographic Portfolio Analysis
- Rank markets by maturity, contribution margin, and growth rate
- Identify: profitable markets (subsidize expansion), growth markets (investing for future), and questionable markets (never reaching breakeven)
- Model impact of exiting unprofitable markets: revenue loss vs margin improvement
- Compare unit economics by market density tier (dense urban vs suburban vs smaller cities)

---

## Phase 6 — Assumption Overrides

### GMV Growth Assumptions
- Build GMV bottom-up: Active Users x Transactions per User x AOV = GMV
- Active user growth: decelerate as TAM penetration increases. High-growth markets (new geographies): 20-40% user growth. Mature markets: 5-10% user growth.
- Frequency: model gradual increase as platform becomes habitual (+5-10% per year in growing markets, stable in mature markets).
- AOV: relatively stable, may increase with inflation or mix shift (higher-value services). Model 2-4% annual growth for inflation, 0-5% for mix shift.
- GMV growth: typically 20-40% for scaling platforms, 10-20% for maturing, 5-10% for mature.
- Year 1-2: anchor to recent quarterly trends.
- Year 3-5: decelerate toward 10-15% as large markets mature.
- Terminal: 5-8% nominal (platforms tend to sustain above-GDP growth longer than traditional businesses due to secular shift toward online transactions).

### Take Rate Assumptions
- Model take rate stable or gradually increasing (20-50 bps per year) as advertising and payments monetization layers are added.
- Do NOT model take rate increases above competitor levels or regulatory ceilings.
- If regulatory risk is material (gig worker reclassification, commission caps), model a take rate reduction scenario.

### Margin Assumptions
- Gross margin (after COGS including variable costs): model improving from 40-55% to 55-70% as incentives decline and take rate expands.
- S&M as % of revenue: declining 200-400 bps per year as organic acquisition grows. From 25-40% at scale-up to 12-20% at maturity.
- R&D as % of revenue: 10-18%, declining modestly (100-200 bps per year) as platform matures.
- G&A as % of revenue: 8-15%, declining 100-200 bps per year.
- EBITDA margin trajectory: from -10% to +5% in early profitability, expanding to 20-35% at maturity (ABNB: ~35%, BKNG: ~35%, UBER: ~15% and growing).
- Incentive spend: model declining as % of GMV. Mature market incentive intensity: 1-3% of GMV. Growing market: 5-15%.

### Capital Expenditure
- Asset-light model: CapEx typically 2-5% of revenue.
- Capitalized software development may be significant (5-10% of R&D capitalized).
- Data center / infrastructure costs growing with transaction volume but more slowly (cloud economies of scale).

### Working Capital
- Platforms often have favorable working capital: collect from buyers before paying suppliers (float).
- Deferred revenue: if subscription component exists. Model growing in line with subscriber growth.
- Model NWC as modest cash source (not use), improving slightly as platform scales.

---

## Phase 7 — Model Overrides

### Income Statement Structure
- **Revenue build from GMV:** GMV x Take Rate = Net Revenue (recognized revenue).
- If company reports Gross Revenue (full transaction value) vs Net Revenue, use Net Revenue as the top line. Clearly state which basis is used.
- Revenue decomposition: Marketplace revenue (commission) + Advertising revenue + Subscription/membership revenue + Payment services revenue + Other.
- **COGS**: Payment processing + Insurance/trust & safety + Customer support + Supply costs (delivery for food platforms) + Hosting/infrastructure. Model as % of GMV or % of revenue depending on cost driver.
- **Incentives**: May be classified as contra-revenue (reducing Net Revenue) or as S&M / COGS expense. Standardize treatment across comparisons. Model as explicit line item declining over time.
- **S&M**: Demand acquisition + Supply acquisition + Brand marketing. Model as % of revenue, declining.
- **R&D**: Product development + Engineering. Model as % of revenue, stable to declining.
- **G&A**: Corporate overhead. Model as % of revenue, declining.
- **D&A**: from capitalized software and PP&E.
- **SBC**: explicit line. Platform companies often have 5-15% SBC/revenue.
- **Interest**: usually minimal (asset-light balance sheet with cash from IPO/operations).
- **Tax**: may have NOLs from early loss years. Model 0% ETR until NOLs exhausted, then 15-22%.

### Balance Sheet Structure
- Cash & investments: large cash balance from IPO proceeds and FCF generation
- Receivables: from payment processing timing (typically settle within days)
- Deferred revenue: if subscription components exist
- PP&E: light (offices, data centers / leased capacity)
- Intangibles: may be significant if acquisitions made (goodwill from bolt-on acquisitions)
- Debt: many platforms are debt-light or have convertible notes
- Equity: accumulated deficit common (years of losses), offset by large APIC from equity raises

### Cash Flow Statement Structure
- Operating: Net Income + D&A + SBC + Working Capital (favorable due to float) + Deferred Revenue
- Investing: CapEx (light) + Capitalized Software + Acquisitions
- Financing: equity proceeds, debt issuance/repayment, stock option exercises
- Key insight: positive operating cash flow can precede GAAP profitability due to SBC add-back and favorable working capital timing.

### Comparable Companies Analysis
- **Primary multiples:**
  - EV/GMV: 0.5-3.0x depending on take rate and margin profile. Higher take rate = higher EV/GMV. ABNB: ~2-3x. UBER: ~0.7-1.5x. ETSY: ~1.0-2.0x.
  - EV/Revenue (NTM): 5-15x for growing platforms, 3-8x for maturing. ABNB: ~10-15x. UBER: ~4-8x. BKNG: ~10-15x.
  - EV/Gross Profit (NTM): 10-25x. Adjusts for variable cost differences across platforms.
- **Secondary multiples:**
  - EV/EBITDA (NTM): 20-40x for emerging profitability, 15-25x for established profitability. Only meaningful once EBITDA is positive and stable.
  - P/E (NTM): 25-50x for profitable platforms. Applicable to mature platforms (BKNG, ABNB).
  - EV/Active User: $50-500 per active buyer/rider. Highly variable by vertical and monetization.
- **Avoid:**
  - EV/EBITDA on negative EBITDA (meaningless)
  - P/E on negative earnings
  - Comparing EV/GMV across platforms with very different take rates without adjusting

### DCF Model — Platform Adjustments
- **Projection period:** 7-10 years (platform businesses take time to reach steady-state profitability)
- **UFCF calculation:** Standard, but expect negative UFCF in years 1-3 for pre-profit platforms.
- **Revenue build:** GMV x Take Rate. Model GMV from users x frequency x AOV.
- **Margin ramp:** Model contribution margin, then operating margin, each improving annually.
- **WACC range:** 9-13% depending on profitability and volatility.
  - Beta: 1.1-1.8 (platform businesses have moderate to high beta).
  - Cost of equity: 10-15%.
  - Most platforms have minimal debt, so WACC ≈ Cost of equity.
- **Terminal growth rate:** 3-5% (platforms benefit from secular shift to online commerce, support above-GDP growth).
- **Terminal margin:** 20-35% EBITDA margin for successful platforms.
- **Terminal value:** 65-80% of total DCF value (back-loaded profitability).
- **Sensitivity:** WACC x Terminal EBITDA Margin (critical swing factor for platforms).

### Additional Model Rows (Below Net Income)
- GMV: total and by segment
- GMV Growth Rate: YoY %
- Take Rate: Revenue / GMV
- Contribution Margin: (Revenue - Variable Costs) / Revenue
- Active Users: demand-side and supply-side
- Transactions per User (frequency)
- AOV: GMV / Transactions
- Incentive Spend as % of GMV
- S&M as % of Revenue (excluding incentives if separated)
- SBC as % of Revenue
- EBITDA Margin
- FCF Margin
- Revenue per Active User (ARPU)
- LTV/CAC (if estimable)

---

## Phase 8 — Valuation Notes

### Primary Valuation: EV/Revenue and EV/GMV Multiples
- Apply peer median EV/Revenue to NTM estimated revenue
- Adjust multiple for: relative GMV growth, take rate trajectory, path to profitability, contribution margin, network effect strength
- Premium/discount framework:
  - +20-30% premium: >30% GMV growth, rising take rate, contribution margin >30%, strong network effects
  - Peer median: 15-25% GMV growth, stable take rate, contribution margin positive
  - -10-20% discount: <15% GMV growth, declining take rate, thin contribution margin, high multi-homing risk
- EV/GMV as sanity check: compare implied EV/GMV to peers and to historical ranges. If EV/GMV implies a take rate or margin assumption that is unrealistic, the valuation is wrong.
- Weight: 40-50% of blended valuation

### Secondary Valuation: DCF
- DCF as described in Phase 7 with extended projection period
- Higher uncertainty than mature_value DCF due to margin trajectory assumptions
- Weight: 25-35% of blended valuation
- Key sanity checks: implied terminal market share (should be <30% of addressable market), implied terminal EBITDA margin (should be <40% for marketplace businesses)

### Cross-Check: Unit Economics Implied Valuation
- `Fair Value = Active Users x LTV` (demand-side) or `Active Users x Revenue per User / Target Revenue Yield`
- Tests whether the market price implies reasonable user economics or requires heroic assumptions
- If market cap implies LTV > 5x comparable platform LTV, the stock may be overpriced

### Cross-Check: EV/EBITDA on Normalized Earnings (for mature platforms)
- For platforms that have achieved stable profitability (BKNG, ABNB): EV/EBITDA 15-25x is applicable
- Compare to mature_value peers in adjacent industries (travel, e-commerce, logistics)
- Weight: 10-20% for mature platforms, 0% for pre-profit platforms

### Avoid
- Single-metric valuation (e.g., EV/user alone without connecting to monetization)
- P/E on negative or wildly volatile earnings
- EV/EBITDA when EBITDA is negative or in early positive territory (not representative of steady state)
- Ignoring incentive spend in revenue quality assessment

### Blended Target Price
- EV/Revenue comps (40-50%) + DCF (25-35%) + Unit Economics or EV/EBITDA cross-check (10-20%)
- Show range: bear case (lower take rate, slower GMV growth, wider losses) to bull case (higher take rate, new verticals, faster margin expansion)
- Key swing factors: take rate trajectory, incentive intensity, regulatory outcome

### Rating Framework
- Strong Buy: >25% upside with improving unit economics and strengthening network effects
- Buy: 10-25% upside with stable fundamentals
- Hold: -10% to +10% with balanced risk/reward
- Sell: >10% downside or deteriorating unit economics
- Strong Sell: >25% downside with weakening network effects, rising multi-homing, or regulatory disruption

---

## Phase 9 — Report Sections

### Required Sections
1. **Investment Thesis** (1 paragraph): network effect strength, GMV trajectory, path to profitability, competitive moat, key risks
2. **Company Overview**: platform model (2-sided vs multi-sided), supply and demand description, value proposition for each side, competitive landscape
3. **Network Effect & Moat Assessment**: cross-side effects, same-side effects, multi-homing risk, switching costs, data moat
4. **GMV & Unit Economics**: GMV trends, take rate, contribution margin, CAC, LTV/CAC, market-level economics
5. **Path to Profitability**: margin trajectory, incentive wind-down, operating leverage by line item
6. **Geographic / Segment Analysis**: market-by-market economics, expansion strategy, portfolio maturity
7. **Valuation**: EV/Revenue comps, EV/GMV, DCF, unit economics cross-check
8. **Risk Factors**: 3-5 key risks — regulatory (gig worker laws, commission caps), competition and multi-homing, take rate pressure, geographic execution risk, unit economics sustainability
9. **Catalysts**: 2-3 upside (new vertical launch, advertising monetization, market expansion, margin inflection) and 2-3 downside (regulatory adverse ruling, competitor aggressive pricing, macroeconomic impact on consumer spending)

### Required Charts
1. **GMV & Take Rate Trend**: dual-axis chart with GMV (bar, left axis) and take rate % (line, right axis) over 8 quarters + 5 years projected
2. **Contribution Margin Waterfall**: waterfall from GMV → Net Revenue → (minus variable costs) → Contribution Profit. Show each variable cost component.
3. **User Growth (Supply & Demand)**: dual-line chart showing demand-side users and supply-side users over 8 quarters. Supply/demand ratio as secondary line.
4. **Frequency & Engagement**: bar chart of transactions per active user per month/quarter, with repeat rate overlay
5. **Market Maturity Scatter**: scatter plot of markets/cities by maturity (x-axis: quarters since launch) vs contribution margin (y-axis). Shows cohort learning curve.
6. **Path to EBITDA**: stacked area chart showing S&M, R&D, G&A, incentives as % of revenue converging toward EBITDA break-even line
7. **Peer Comparison**: horizontal bar chart showing EV/Revenue, EV/GMV, take rate, GMV growth for company vs peers

### Summary Line 3 (one-liner for report header)
Format: `EV/GMV: [X]x | Take Rate: [X]% | GMV Growth: [X]% | Contribution Margin: [X]% | MAU: [X]M`

---

## Transition Signals

### platform -> mature_value (Maturation)
- GMV growth decelerates below 10% for 4+ consecutive quarters
- EBITDA margin stabilizes at 25-35%
- FCF is sustainably positive and growing
- Take rate is stable (no longer expanding)
- Company initiates dividend or buyback program
- Network effects are fully established in core markets; growth is incremental
- Action: reclassify to mature_value, shift valuation to EV/EBITDA, P/E, DCF. Blend platform and mature_value multiples during 2-3 year transition.

### platform -> growth (Platform Pivots to SaaS/Subscription)
- Company shifts business model from transaction-based to subscription-based (or adds significant SaaS layer)
- Recurring revenue becomes >50% of total revenue
- NRR/NDR metrics become relevant
- GMV becomes secondary to ARR/MRR
- Action: reclassify to growth, apply SaaS valuation framework (EV/Revenue, Rule of 40, NRR)

### platform -> distressed (Failed Unit Economics)
- Contribution margin remains negative after 5+ years of operation in core markets
- Cash burn accelerating with no path to profitability
- Take rate declining under competitive pressure
- Active users declining (both sides of marketplace)
- Cash runway <12 months
- Action: reclassify to distressed, focus on liquidity and recovery analysis

### platform -> cyclical (Macro Sensitivity Revealed)
- GMV shows strong correlation to consumer discretionary spending (R^2 > 0.7)
- Revenue swings >20% peak-to-trough during economic cycles
- Travel platforms (BKNG, ABNB) showed this during COVID
- Action: consider cyclical overlay, apply mid-cycle valuation, widen scenario ranges
