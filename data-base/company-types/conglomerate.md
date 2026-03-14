# Company Type: conglomerate

## Description

Diversified multi-business enterprises operating across multiple distinct industries or segments through a holding or operating structure. Valued primarily through Sum-of-Parts (SOTP) analysis because no single multiple captures the blended business mix. The key analytical question is whether the conglomerate creates or destroys value versus standalone segment valuations — the "conglomerate discount" or, rarely, a "conglomerate premium."

**Archetypes:** Berkshire Hathaway (BRK), General Electric (GE), Danaher (DHR), Honeywell (HON), 3M (MMM), Samsung, Siemens (SIEGY), Johnson Controls (JCI), Textron (TXT), Loews (L).

**Key characteristics:**
- 3+ distinct business segments contributing >10% of revenue each
- Segments operate in different end markets with different growth profiles, margin structures, and cyclicality
- Centralized capital allocation with corporate overhead layer
- Active portfolio management: acquisitions, divestitures, spinoffs
- Holding company (BRK: owns subsidiaries, look-through valuation) vs operating conglomerate (HON: integrated operations, segment reporting)
- Typically large-cap ($20B+) with investment-grade credit
- Conglomerate discount of 10-25% is the norm; premium is rare and signals exceptional capital allocation

**Holding vs Operating distinction:**
- **Holding company** (BRK, Loews): parent holds equity stakes in subsidiaries that operate independently. Valuation = look-through to subsidiary values. Minimal operational synergy between units.
- **Operating conglomerate** (HON, DHR, MMM): parent operates integrated divisions with shared services, cross-selling, technology transfer. Valuation = segment SOTP with synergy adjustments.

---

## Key Metrics — Formulas, Ranges, and Interpretation

### Sum-of-Parts Valuation Metrics

**Conglomerate Discount / Premium**
- Formula: `(Sum-of-Parts NAV - Market Cap) / Sum-of-Parts NAV x 100`
- Where: Sum-of-Parts NAV = sum of each segment's estimated standalone value minus net debt plus corporate-level items (excess cash, investments, tax assets)
- Why it matters: Quantifies the market's implicit penalty (or reward) for operating as a conglomerate vs standalone businesses. Persistent wide discount invites activist pressure or breakup.
- Ranges: 10-25% discount = typical for diversified conglomerates. 5-10% discount = well-managed, focused portfolio (DHR). 0-5% discount = near parity, strong capital allocation. Premium (negative discount) = rare, signals market values synergies or capital allocation skill above standalone (BRK historically). >25% discount = market pricing in value destruction, activist target.
- Factors narrowing discount: announced spinoffs, activist involvement, portfolio simplification, demonstrated ROIC > WACC on acquisitions, transparent segment reporting.
- Factors widening discount: unclear strategy, cross-subsidization of weak units, empire-building M&A at rich valuations, weak ROIC on acquisitions, excessive corporate overhead.

**Segment ROIC (per segment)**
- Formula: `Segment NOPAT / Segment Invested Capital x 100`
- Where: `Segment NOPAT = Segment Operating Income x (1 - Corporate Tax Rate)` and `Segment Invested Capital = Segment Assets - Segment Current Liabilities` (or allocated capital if disclosed)
- Why it matters: Identifies which segments create value (ROIC > WACC) and which destroy value (ROIC < WACC). Essential for SOTP — value-creating segments deserve premium multiples, value-destroying segments deserve discount or divestiture consideration.
- Ranges: >15% = strong value creator. 10-15% = adequate, clearing most WACCs. 7-10% = marginal, near WACC. <7% = likely destroying value, candidate for divestiture or restructuring.

**Segment ROIC Spread**
- Formula: `Segment ROIC - Corporate WACC`
- Why it matters: Shows economic value creation at the segment level. Wide positive spread = segment justifies capital allocation. Negative spread = capital should be redeployed elsewhere.
- Ranges: >8 pp = excellent, segment is a compounder. 3-8 pp = good, creating value. 0-3 pp = marginal. <0 pp = value destruction, divestiture candidate.

### Capital Allocation Metrics

**M&A Track Record Score**
- Formula: Qualitative assessment based on: (a) ROIC on acquisitions vs WACC at 3-year mark, (b) % of acquisitions requiring goodwill impairment, (c) organic growth contribution vs inorganic
- Why it matters: Capital allocation is the single most important management skill for conglomerates. A serial acquirer with ROIC on acquisitions below WACC is destroying shareholder value regardless of reported earnings.
- Assessment framework: Excellent = ROIC on acquisitions >WACC+5pp, zero goodwill impairments, track record spanning 10+ acquisitions (DHR). Good = ROIC on acquisitions >WACC, <10% impairment rate. Poor = ROIC on acquisitions <WACC, >20% impairment rate, frequent write-downs. Destructive = ROIC on acquisitions <WACC consistently, large goodwill impairments, rising Goodwill/Total Assets ratio.

**Goodwill & Intangibles as % of Total Assets**
- Formula: `(Goodwill + Other Intangible Assets) / Total Assets x 100`
- Why it matters: High ratio indicates heavy M&A history. Goodwill is the premium paid above fair value of net assets acquired. If acquisitions fail to deliver, goodwill is impaired — a direct admission of value destruction.
- Ranges: <20% = light M&A history or organic grower. 20-40% = moderate M&A activity. 40-60% = heavy acquirer, verify ROIC includes full goodwill. >60% = acquisition-driven enterprise, impairment risk is high.
- Red flag: Goodwill impairments in any of the last 5 years. Each impairment represents a capital allocation failure.

**Corporate Overhead as % of Revenue**
- Formula: `Corporate/Unallocated Expenses / Total Revenue x 100`
- Where: Corporate expenses = costs not allocated to any operating segment (CEO office, board, corporate finance, legal, shared services not allocated)
- Why it matters: Measures the "tax" of being a conglomerate. Lean corporate structures suggest the conglomerate adds value through capital allocation without burdening segments. Bloated overhead erodes the case for staying combined.
- Ranges: <1.5% = very lean (BRK). 1.5-2.5% = efficient. 2.5-4.0% = normal for operating conglomerate with shared services. >4.0% = bloated, contributes to conglomerate discount.

**Portfolio Concentration (Revenue HHI)**
- Formula: `Sum of (Segment Revenue Share)^2` for all segments
- Why it matters: Measures diversification. High HHI = concentrated in one segment (less "conglomerate-like"). Low HHI = well-diversified. Extremely low HHI with many unrelated segments increases discount.
- Ranges: <0.20 = highly diversified (5+ segments of similar size). 0.20-0.35 = moderately diversified. 0.35-0.50 = somewhat concentrated. >0.50 = dominated by one segment, question whether conglomerate classification is appropriate.

### Profitability Metrics (Consolidated)

**Consolidated ROIC**
- Formula: `NOPAT / Invested Capital x 100` (same as mature_value)
- Why it matters: Shows overall value creation at the group level. For conglomerates, compare consolidated ROIC to the weighted-average segment ROIC to see if corporate overhead and intercompany friction destroy value.
- Ranges: >12% = strong for a diversified company. 8-12% = adequate. <8% = likely below WACC for many capital structures.

**Intercompany Elimination Impact**
- Formula: `Intercompany Revenue / Gross Revenue x 100`
- Why it matters: High intercompany activity suggests operational integration (synergy case) but complicates segment-level analysis and SOTP. Must be eliminated in consolidation.
- Ranges: <3% = minimal intercompany, segments are independent. 3-10% = moderate, some shared supply chain or services. >10% = high integration, complicates breakup analysis.

---

## Phase 2 — Additional Data to Collect

### Segment-Level Data (Critical)
- Revenue by segment (5-year trend, quarterly for recent 8 quarters)
- Operating income / EBITDA by segment (5-year trend)
- Operating margin by segment (identify margin leaders and laggards)
- Revenue growth by segment (organic vs acquired growth, if disclosed)
- Segment assets and segment capital expenditure (for segment ROIC calculation)
- Intercompany revenue eliminations by segment pair (if disclosed)
- Headcount or employee allocation by segment (for overhead analysis)

### Capital Allocation History
- Complete M&A list for past 10 years: target, price paid, segment, strategic rationale
- Divestiture/spinoff list for past 10 years: entity, proceeds, post-separation performance
- Goodwill by segment (for impairment risk assessment per segment)
- Goodwill impairment history: amount, year, segment, original acquisition
- Capital allocation split: organic capex vs M&A vs dividends vs buybacks vs debt paydown (5-year history, by year)
- Management stated capital allocation framework (from investor day, annual report, or earnings calls)

### Peer Group Data (Per Segment)
- For each segment, identify 3-5 pure-play comparable companies
- Collect peer EV/EBITDA, EV/Revenue, EBITDA margin, revenue growth for each peer set
- Derive segment-appropriate valuation multiples from peer medians

### Holding Company Specific (if applicable)
- List of subsidiary holdings with ownership percentage
- Publicly traded subsidiary market values (mark-to-market)
- Private subsidiary estimated values (last transaction, comparable, or management estimate)
- Holding company level debt vs subsidiary level debt (structural subordination)
- Cash and investments held at the holding company level

### Corporate Governance & Activist History
- Board composition and independence
- Management tenure and capital allocation track record
- Activist investor involvement (past or current): investor, thesis, outcome
- History of portfolio reviews, strategic alternatives, or breakup proposals

---

## Phase 5 — Additional Analysis

### SOTP Valuation Build
1. **Segment identification**: List all reporting segments from most recent 10-K. Confirm segment definitions have not changed (restatements complicate trend analysis).
2. **Peer group assignment**: For each segment, select 3-5 pure-play peers. Calculate median EV/EBITDA and EV/Revenue for each peer set.
3. **Segment valuation**: Apply peer median multiple to segment EBITDA (or revenue for high-growth/unprofitable segments). Result = estimated standalone enterprise value per segment.
4. **Gross asset value**: Sum all segment values.
5. **Corporate adjustments**: Subtract corporate overhead capitalized value (corporate costs / peer WACC, treated as perpetuity). Add: excess cash, equity investments at market value, tax assets. Subtract: net debt (total debt - operating cash), pension underfunding, environmental liabilities.
6. **Equity NAV**: Gross asset value + adjustments = estimated equity value.
7. **Discount/premium**: Compare Equity NAV to current market cap.

### Segment Value Creation Map
- For each segment, calculate: Segment ROIC, Segment ROIC vs WACC, Segment Growth Rate, Segment Capital Allocation (% of group capex + M&A spent on this segment)
- Classify segments: Star (high growth, high ROIC), Cash Cow (low growth, high ROIC), Question Mark (high growth, low ROIC), Dog (low growth, low ROIC)
- Capital misallocation flag: if the company is allocating disproportionate capital to Dog segments, it is destroying value.

### Capital Allocation Effectiveness
- Calculate ROIC on incremental capital per segment over 3-year periods
- Compare organic ROIC vs M&A ROIC: if organic >> M&A, the company should reduce acquisition activity
- Evaluate divestiture timing: did the company sell segments at peak valuations (good) or distressed prices (bad)?
- Track record on announced synergies: were projected synergies from acquisitions achieved within stated timeframe?

### Conglomerate Discount Trend
- Calculate SOTP NAV quarterly for past 2 years (if segment data permits) or annually for past 5 years
- Track discount/premium trend: narrowing discount = market increasingly valuing the portfolio; widening = market losing confidence
- Compare to peer conglomerates: is the discount wider or narrower than other diversified companies?

### Portfolio Simplification Potential
- Identify segments that are: (a) subscale in their industry, (b) ROIC < WACC, (c) strategically unrelated to core competency
- Estimate proceeds from divestiture of non-core segments
- Calculate pro-forma SOTP value and implied discount/premium post-divestiture: if a slimmer portfolio would trade at a narrower discount, simplification creates value

---

## Phase 6 — Assumption Overrides

### Revenue Growth Assumptions
- Build revenue at the segment level, not consolidated. Each segment has its own growth driver.
- Year 1-2: use segment-level organic growth rates anchored to recent trends and peer growth rates.
- Year 3-5: converge each segment toward its peer group median growth rate.
- Terminal: 2.0-3.0% nominal for each segment (mature segments may be lower, growth segments higher, but blended should be 2.0-3.0%).
- M&A contribution: model ONLY announced/closed acquisitions. Do not assume future M&A unless company has stated a specific cadence with quantified targets.
- Intercompany eliminations: model as stable % of gross revenue unless integration plans change.

### Margin Assumptions
- Model margins at the segment level, each converging toward peer median operating margins.
- Corporate overhead: hold flat as % of revenue or model modest efficiency (10-20 bps/year improvement). Do not assume dramatic overhead reduction unless restructuring is announced.
- Consolidated EBITDA margin = weighted average of segment margins minus corporate overhead.

### Capital Expenditure Assumptions
- Model capex at the segment level. Capital-intensive segments (manufacturing, energy) may be 6-12% of segment revenue. Asset-light segments (services, software) may be 2-5%.
- Corporate capex (headquarters, IT systems): model separately, typically 5-15% of total capex.

### M&A and Divestitures
- Do NOT model speculative future M&A unless management has provided specific financial guidance.
- For pending announced transactions: model with closing probability and expected close date.
- Model divestitures only if formally announced: remove segment revenue/EBITDA, add expected proceeds.

### Capital Structure
- Model debt at the consolidated level (unless subsidiary debt is non-recourse, then model separately).
- Dividend: model current DPS growing at historical rate (3-7% for mature conglomerates).
- Buybacks: model at trailing 3-year average spend.

---

## Phase 7 — Model Overrides

### Income Statement Structure
- **Segment-level P&L for each segment**: Segment Revenue, Segment COGS (or Gross Profit), Segment Operating Expenses, Segment EBITDA, Segment D&A, Segment EBIT
- **Consolidation section**: Sum of segment revenues, Intercompany eliminations, Consolidated Revenue, Sum of segment EBIT, Corporate overhead, Consolidated EBIT, Interest expense, Pre-tax income, Tax, Net Income, EPS
- **Revenue build**: each segment on its own row with organic growth assumptions
- **COGS and OpEx**: modeled as % of segment revenue, segment by segment
- **D&A**: per segment, based on segment PP&E and intangible amortization schedules
- **Interest**: from consolidated average debt balance x weighted average cost of debt
- **Tax**: consolidated effective tax rate

### Balance Sheet Structure
- Standard consolidated balance sheet
- Goodwill: broken out by segment if disclosed; model conservatively (no growth unless M&A modeled)
- Intangible amortization: schedule from acquisition accounting
- Debt: model maturity schedule, refinancing assumptions
- Equity: prior year + Net Income - Dividends - Buybacks + SBC

### Cash Flow Statement Structure
- Operating: Net Income + D&A + SBC + Working Capital changes + non-cash items
- Investing: Capex (segment-level sum) + Acquisitions (only announced) + Divestitures + Other
- Financing: Dividends + Buybacks + Debt issuance/repayment

### Comparable Companies Analysis
- **Primary multiples:**
  - SOTP-derived implied multiple: the blended EV/EBITDA that the SOTP valuation implies. Compare to where the stock actually trades.
  - Conglomerate peer EV/EBITDA: compare to other conglomerates (HON, MMM, GE, DHR). Range: 10-18x depending on portfolio quality.
  - P/E (NTM): 15-22x for quality conglomerates. Higher end for those with growth segments.
- **Secondary multiples:**
  - EV/Revenue: 1.5-4x depending on margin profile.
  - P/FCF: 15-25x.
- **Avoid:**
  - Single-multiple valuation applied to consolidated metrics. A single EV/EBITDA multiple for a conglomerate is reductive and inaccurate because segments have vastly different appropriate multiples.
  - EV/Revenue alone (margin profiles too varied across segments).

### DCF Model
- **Projection period:** 5 years explicit, terminal value.
- **UFCF calculation:** Consolidated UFCF from segment-level build-up.
- **WACC range:** 7.5-10.0% depending on portfolio mix (higher if segments include cyclicals or growth businesses).
- **Terminal growth rate:** 2.0-3.0%. Blended across segments.
- **Cross-check:** Compare DCF output to SOTP NAV. Large divergences indicate modeling inconsistency.
- **Sensitivity table:** WACC (7.0-10.0%) x Terminal Growth (1.5-3.5%). Also run sensitivity on conglomerate discount assumption (5-25%).

### Additional Model Rows (Below Net Income)
- Segment Revenue (each segment on separate row)
- Segment EBITDA (each segment)
- Segment EBIT Margin (each segment)
- Segment ROIC (each segment)
- Corporate Overhead as % of Revenue
- Consolidated ROIC
- ROIC - WACC Spread
- SOTP NAV (if dynamically calculated from modeled segment values)
- Implied Conglomerate Discount: `(SOTP NAV - Model Equity Value) / SOTP NAV`
- FCF Conversion: FCF / Net Income
- Net Debt / EBITDA
- Goodwill / Total Assets
- Dividend Payout Ratio (earnings and FCF)
- Shareholder Yield: Dividend Yield + Buyback Yield

---

## Phase 8 — Valuation Notes

### Primary Valuation: Sum-of-Parts (SOTP)
- Follow the 6-step SOTP methodology from Phase 5
- Assign segment-specific multiples from pure-play peer medians
- Apply a conglomerate discount to the raw SOTP NAV: start at 15% default, adjust based on capital allocation quality, governance, portfolio coherence
- Weight: 50-60% of blended valuation
- Confidence: moderate to high, depends on quality of segment disclosure and peer comparability

### Secondary Valuation: Blended Peer Multiples
- Apply conglomerate peer median EV/EBITDA and P/E to consolidated figures
- Less precise than SOTP because it treats the portfolio as a single entity
- Weight: 20-30% of blended valuation
- Useful as sanity check against SOTP

### Cross-Check: Holding Company NAV (if applicable)
- For holding companies (BRK-style): mark public subsidiaries to market, value private subsidiaries at peer multiples or last transaction value
- Add: float (insurance float for BRK), cash, investments
- Subtract: holding company debt, tax liabilities on unrealized gains
- Compare NAV to market cap

### Cross-Check: Breakup Value
- Estimate what each segment would be worth if sold individually (control premium + peer multiple)
- Control premium: 20-40% above market multiples for strategic acquisitions
- Sum breakup values minus transaction costs, taxes on gains, and separation dis-synergies (shared services that must be rebuilt)
- If breakup value exceeds market cap by >30%, activist/breakup catalyst is credible

### Avoid
- Single-multiple valuation on consolidated EBITDA (meaningless for truly diversified conglomerates)
- Applying growth multiples to the whole company because one segment is high-growth
- Ignoring corporate overhead in SOTP (must capitalize and subtract)

### Blended Target Price
- 50-60% SOTP + 20-30% Blended Peer Multiples + 10-20% Breakup Value cross-check
- Show range: bear case (wider discount assumption + lower segment multiples), base case (median discount + median multiples), bull case (narrow discount + premium multiples or breakup scenario)
- Key swing factor: conglomerate discount assumption (5-25%) moves target price significantly

### Rating Framework
- Strong Buy: >20% upside, catalyst for discount narrowing (activist, announced spinoff, portfolio simplification)
- Buy: 10-20% upside with stable or improving capital allocation
- Hold: -10% to +10% with no near-term catalyst for discount change
- Sell: >10% downside or widening discount with deteriorating capital allocation
- Strong Sell: >20% downside with empire-building M&A, rising goodwill impairments, ROIC < WACC

---

## Phase 9 — Report Sections

### Required Sections
1. **Investment Thesis** (1 paragraph): portfolio quality, capital allocation track record, conglomerate discount/premium assessment, key catalysts
2. **Company Overview**: segment descriptions, portfolio composition, holding vs operating structure, history of portfolio evolution
3. **Sum-of-Parts Valuation**: detailed SOTP table (segment, metric, peer multiple, implied value), NAV bridge, discount analysis
4. **Segment Deep Dive**: for each major segment — competitive position, growth outlook, margin trend, ROIC, peer comparison
5. **Capital Allocation Assessment**: M&A track record, organic vs inorganic growth, divestiture history, buyback/dividend effectiveness
6. **Financial Analysis**: consolidated trends, leverage, cash generation, working capital
7. **Valuation**: SOTP, blended multiples, breakup value, sensitivity analysis
8. **Risk Factors**: 3-5 key risks (empire-building M&A, segment deterioration, discount widening, execution risk on restructuring, management succession)
9. **Catalysts**: 2-3 upside (spinoff, activist, portfolio simplification, margin improvement in lagging segment) and 2-3 downside (value-destroying acquisition, goodwill impairment, loss of key segment competitive position)

### Required Charts
1. **SOTP Waterfall**: waterfall chart showing each segment's contribution to NAV, corporate adjustments, net debt, and final equity value vs market cap
2. **Segment Revenue Mix**: stacked bar chart of revenue by segment over 5 years (shows portfolio evolution)
3. **Segment Margin Comparison**: grouped bar chart of operating margin by segment vs peer median for each segment
4. **Segment ROIC Map**: scatter plot with segment ROIC (y-axis) vs segment revenue growth (x-axis), bubble size = segment revenue. Quadrants: Star, Cash Cow, Question Mark, Dog.
5. **Conglomerate Discount Trend**: line chart showing implied conglomerate discount over 5 years
6. **Capital Allocation Decomposition**: stacked bar chart showing annual capital allocation (M&A, organic capex, dividends, buybacks, debt paydown) as % of total deployment
7. **Peer Comparison**: horizontal bar chart comparing company EV/EBITDA, P/E, ROIC vs conglomerate peers

### Summary Line 3 (one-liner for report header)
Format: `SOTP Discount: [X]% | EV/EBITDA: [X]x | ROIC: [X]% | Segments: [N] | Corp OH: [X]%`

---

## Transition Signals

### conglomerate -> mature_value (Simplification / Focus)
- Company divests non-core segments, reducing to 1-2 related businesses
- Revenue HHI rises above 0.50 (single dominant segment)
- Conglomerate discount narrows to <5% or disappears
- Market begins valuing the company on single-industry peer multiples
- Action: reclassify to mature_value (or sector-specific type), shift to standard DCF + peer multiples

### conglomerate -> growth (Portfolio Pivot to Growth)
- Company divests mature/declining segments and concentrates on high-growth businesses
- Revenue growth accelerates above 15% organically from remaining portfolio
- Valuation shifts from SOTP to growth multiples (EV/Revenue)
- Action: reclassify to growth, apply growth valuation framework to dominant segment

### conglomerate -> distressed (Over-Leveraged Acquisition Spree)
- Debt/EBITDA exceeds 5x from debt-funded M&A
- Interest coverage falls below 2.0x
- Goodwill impairments exceed 10% of total goodwill in a single year
- Credit rating downgraded to below investment grade
- Forced asset sales at distressed valuations
- Action: reclassify to distressed, focus on recovery analysis and debt waterfall

### conglomerate -> conglomerate with activist catalyst
- Activist investor takes >3% stake and publicly advocates for breakup or portfolio simplification
- Board initiates strategic review
- Conglomerate discount widens beyond 25%, creating pressure
- Action: maintain conglomerate classification but model breakup scenario with probability weighting
