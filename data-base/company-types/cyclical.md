# Company Type: cyclical

## Description

Companies with earnings highly correlated to economic or commodity cycles. Includes E&P
(Schlumberger, EOG Resources), mining (Freeport-McMoRan, BHP), chemicals (Dow, LyondellBasell),
industrials (Caterpillar, Deere), steel (Nucor, Cleveland-Cliffs), and autos. Valuation requires
normalization to mid-cycle conditions because trailing metrics are systematically misleading —
low P/E at peaks (earnings temporarily inflated) and high P/E at troughs (earnings temporarily
depressed). The core analytical challenge is separating the cycle from the secular trend.

---

## Phase 2 — Additional Data to Collect

### Commodity Exposure
- Which commodities drive revenue and what % each represents
- Revenue sensitivity: estimate Δ Revenue per unit commodity price change
  - E&P: Δ Revenue per $1/bbl oil or $0.50/mcf gas
  - Copper mining: Δ Revenue per $0.10/lb copper
  - Steel: Δ Revenue per $10/ton HRC
- Pricing mechanism: spot vs contract vs index-linked, lag periods
- Vertical integration: upstream/midstream/downstream exposure splits

### Hedging Book
- % of next 12 months production hedged
- Hedge prices vs current spot (above/below market)
- Hedge tenor: 1yr hedges = short-term protection, 3yr+ = aggressive locking
- Hedge instruments: swaps (fixed price) vs collars (floor + ceiling) vs puts (downside only)
- Mark-to-market value of hedge book (asset or liability)

### Reserve / Resource Base (E&P, Mining)
- Proven Reserves (1P): >90% probability of recovery
- Proven + Probable (2P): >50% probability
- Reserve Life Index (RLI): Proven Reserves / Annual Production
  - >15yr = very long life, 10-15yr = long, 5-10yr = medium, <5yr = depleting fast
- Replacement Ratio: Reserve Additions / Annual Production
  - >150% = strong growth, 100-150% = maintaining, <100% = depleting
- F&D Cost (Finding & Development): Capital Spent on Exploration / Reserves Added
  - Compare to current commodity price — if F&D > price, growth destroys value

### Cost Structure
- Breakeven price: corporate-level (includes G&A, interest, capex) vs asset-level (cash cost only)
- All-In Sustaining Cost (AISC) for miners:
  - Formula: Cash Cost + Sustaining Capex + G&A + Exploration + Reclamation = AISC per unit
  - Gold AISC: <$1,000/oz = Q1 low cost, $1,000-1,200 = Q2, $1,200-1,400 = Q3, >$1,400 = Q4 high cost
- Cost Curve Position: what quartile vs global peers
  - Q1 (bottom 25%) = low cost advantage, survives downturns, generates FCF even at trough prices
  - Q2 (25-50%) = average cost, profitable at mid-cycle prices
  - Q3-Q4 (top 50%) = high cost, first to shut in during downturns, high operating leverage

### Production Data
- Current production volumes (boe/d, tons/yr, oz/yr)
- Production growth trajectory: guided vs historical CAGR
- Unit operating costs: $/boe, $/ton, $/oz
- Capacity utilization: current vs nameplate capacity

### Cycle Data
- Historical EBITDA margins for at least 7-10 years (full cycle)
- Historical ROIC for at least 7-10 years
- Industry capacity utilization data (Fed H.17 for US industrials)
- Order backlog levels and book-to-bill ratio
- Inventory levels: absolute and days-of-supply

---

## Phase 5 — Additional Analysis

### Cycle Position Assessment

Determine where the company and industry sit in the cycle using these indicators:

**Early Cycle** (BUY zone — best risk/reward)
- Inventory destocking complete, demand inflecting upward
- Capex still low from prior downturn, supply constrained
- Margins expanding from trough but well below mid-cycle
- Indicators: ISM Manufacturing >50 and rising, destocking turning to restocking
- Order backlogs increasing, book-to-bill >1.0
- Capacity utilization: 65-75%, rising from lows
- Commodity prices above marginal cost, below incentive price for new supply
- Typical duration: 1-2 years

**Mid Cycle** (HOLD — fair value zone)
- Capacity utilization 75-85%, balanced supply/demand
- Margins near long-term average (mid-cycle normal)
- Capex normalized — maintenance + modest growth
- Indicators: steady GDP growth, stable pricing power
- Order backlogs stable, book-to-bill ~1.0
- Typical duration: 2-4 years

**Late Cycle** (SELL zone — peak earnings, deteriorating returns)
- Capacity utilization >85%, record or near-record margins
- Capex boom — new supply under construction, long lead times
- Cost inflation: labor tightness, raw material spikes, contractor premiums
- Indicators: ISM peak and starting to roll, cost inflation accelerating
- Order backlogs may start declining despite high revenue
- Companies making large acquisitions at cycle highs (classic mistake)
- Typical duration: 1-2 years

**Trough** (ACCUMULATE — contrarian opportunity)
- Demand contracting, margins below mid-cycle average
- Capex cuts underway, supply rationalization (shutdowns, deferrals)
- Inventory buildup, channel destocking
- Indicators: ISM <45, inventory builds, production cuts announced
- Weaker players face balance sheet stress (debt covenants, liquidity)
- Typical duration: 6-18 months

### Mid-Cycle Normalization (Critical Adjustment)

**Why normalize:** Trailing metrics are systematically misleading for cyclicals.
At peaks: low P/E is a value trap (earnings will decline). At troughs: high P/E is an
opportunity (earnings will recover). Normalization strips out the cycle to reveal true earning power.

**Method 1 — Normalized EBITDA:**
```
Normalized EBITDA = Average EBITDA Margin (full cycle, 7-10yr) × Current Revenue
```
- Use at least one full cycle (peak-to-peak or trough-to-trough)
- Weight recent cycles more if secular cost improvements or mix shifts occurred
- Exclude one-time charges and impairments from historical margins

**Method 2 — Normalized EPS via ROE:**
```
Normalized EPS = Average ROE (full cycle) × Current Book Value Per Share
```
- Useful when book value is more stable than revenue
- Adjusts automatically for share count changes if using per-share metrics

**Method 3 — Through-Cycle ROIC:**
```
Normalized NOPAT = Average ROIC (full cycle) × Current Invested Capital
```
- Best for capital-intensive businesses where invested capital is the key driver
- Average ROIC across cycle should exceed WACC for value creation

**Identifying mid-cycle margins:**
- Calculate 7-10yr average EBITDA margin (or longer if data available)
- Cross-check with capacity utilization: mid-cycle margin typically occurs at 75-80% utilization
- Sanity check: normalized margin should be achievable in 2-3 years in a normal recovery

### Commodity Sensitivity Analysis

**Revenue sensitivity modeling:**
```
Revenue Impact = Production Volume × Δ Commodity Price × (1 − % Hedged)
```
- Build sensitivity table: ±10%, ±20%, ±30% from current commodity price
- For multi-commodity companies, model each commodity separately

**EBITDA sensitivity (operating leverage amplification):**
```
EBITDA Impact = Revenue Impact × Incremental Margin
```
- Incremental margin for commodity producers is typically 70-90% (mostly fixed costs)
- This means a 10% revenue change can produce 20-40% EBITDA change
- Operating Leverage Ratio: % Δ EBITDA / % Δ Revenue. Cyclicals typically 2-4x

**Breakeven analysis:**
- Corporate breakeven: commodity price where EBITDA = Maintenance Capex + Interest + Cash Taxes
- Asset-level breakeven: commodity price where operating cash margin = 0
- FCF breakeven: commodity price where FCF = 0 (includes all capex)
- Order of magnitude: FCF breakeven > corporate breakeven > asset-level breakeven

### Key Metrics — Ranges by Sub-Sector

**EBITDA Margin (highly variable by cycle position):**
- Industrials: Mid-cycle 15-25%, peak 25-35%, trough 5-15%
- Mining: Mid-cycle 25-40%, peak 40-55%, trough 10-25%
- E&P: Mid-cycle 20-35%, peak 35-55%, trough 0-20%
- Chemicals: Mid-cycle 15-22%, peak 22-30%, trough 8-15%

**ROIC (mid-cycle, through-cycle average):**
- >15% = excellent capital allocator, earns well above cost of capital
- 10-15% = good, creates value through the cycle
- 8-10% = marginal, barely covers WACC
- <8% = capital destroyer, does not earn cost of capital over full cycle

**Net Debt / EBITDA (use mid-cycle EBITDA, not peak):**
- <1.0x = very conservative, fortress balance sheet
- 1.0-2.0x = conservative, appropriate for cyclicals
- 2.0-3.0x = moderate, manageable but watch covenants in downturn
- >3.0x = risky for cyclicals, covenant breach risk at trough
- Critical test: Net Debt / Trough EBITDA — must be <4-5x to survive downturn

**Interest Coverage (EBITDA / Interest Expense):**
- >8x at mid-cycle = strong
- 4-8x at mid-cycle = adequate
- <4x at mid-cycle = tight, likely breaches covenants at trough
- Test at trough: must remain >2x to avoid distress

**Reserve Life Index (resource companies):**
- >15yr = very long life, less urgency to replace
- 10-15yr = comfortable, normal replacement program
- 5-10yr = medium life, need active exploration/acquisition
- <5yr = depleting, must spend heavily or face decline

**Replacement Ratio (Reserve Additions / Production):**
- >150% = actively growing reserve base
- 100-150% = maintaining, replacing what is produced
- <100% = depleting, reserve base shrinking

**Cost Curve Position:**
- Q1 (lowest 25%) = survives any cycle, generates FCF at trough pricing
- Q2 (25-50%) = profitable at mid-cycle, may need to curtail at trough
- Q3 (50-75%) = marginal at mid-cycle, unprofitable at trough
- Q4 (highest 25%) = first to shut in, high risk of impairment or closure

**Capex Intensity (Capex / Revenue):**
- Mining: 15-30% (highly variable by cycle phase)
- E&P: 25-50% (exploration + development)
- Industrials: 4-8% (maintenance-heavy)
- Chemicals: 6-12%

**FCF Yield (at mid-cycle):**
- >8% = attractive, but verify sustainability
- 5-8% = fair for quality cyclical
- <5% = rich unless strong growth thesis

---

## Phase 6 — Assumption Overrides

### Base Case Assumptions
- Use normalized / mid-cycle assumptions, NEVER current peak or trough conditions
- Revenue: grow from current to mid-cycle levels over 2-3 years, then GDP+ growth
- Margins: converge to mid-cycle average by Year 2-3 of projection
- Commodity prices: use forward curve for Year 1-2, then revert to consensus long-term price
- Production: use guided volumes for Year 1-2, then moderate growth or maintenance

### Conservative / Bear Case
- Commodity price decline to corporate breakeven level
- Margins compress to trough levels (bottom quartile of historical range)
- Working capital: model inventory build (cash outflow) as demand slows
- Capex: maintenance only, no growth investment
- Test: does the company survive? Check Net Debt / Trough EBITDA < 5x

### Bull Case
- Commodity price remains above mid-cycle (supply discipline holds)
- Margins expand to 75th percentile of historical range
- Volume growth from debottlenecking or new capacity
- But: NEVER model peak margins as sustainable. Peak = temporary by definition.

### Terminal Value
- MUST use normalized mid-cycle earnings, NEVER peak margins
- Terminal growth rate: GDP (2-3%) for industrials, 0-2% for depleting resources
- Terminal ROIC should approximate mid-cycle ROIC (not current year)
- Cross-check: implied terminal EV/EBITDA should be reasonable (6-10x for most cyclicals)

### Working Capital Modeling
- Cyclicals have large working capital swings — model explicitly
- At cycle tops: inventory builds (companies over-produce), receivables extend = cash outflow
- At troughs: inventory draws down, receivables tighten = cash inflow
- Net Working Capital / Revenue: estimate cycle-average ratio and model mean-reversion
- Days Inventory Outstanding: track vs historical range, high DIO at peak = warning sign

### Tax Considerations
- Model tax loss carryforwards from trough years
- Effective tax rate may be below statutory during recovery (using NOLs)
- Deferred tax assets: significant for companies with large trough-year losses
- Mining: model depletion allowances, royalty regimes, jurisdictional tax differences

### Capex Normalization
- Maintenance Capex: relatively stable, typically 40-60% of D&A for miners, 60-80% for industrials
- Growth Capex: highly cyclical, often cut to zero at troughs
- Normalized Capex: estimate maintenance + sustainable growth investment level
- Rule of thumb: if Capex / D&A > 2.0x sustained, company is in growth capex boom (late cycle signal)

---

## Phase 7 — Model Overrides

### Income Statement Adjustments
- Add row: **Normalized EBITDA** = Mid-cycle margin × Current Revenue
- Add row: **Normalized EPS** = Average ROE (cycle) × Book Value Per Share
- Add row: **Commodity Price Assumption** (per unit, per period)
- Add row: **Production Volume** (units per period)
- Add row: **Realized Price** = Revenue / Volume (track premium/discount to benchmark)
- Add row: **Unit Cash Cost** = (COGS − D&A) / Volume
- Add row: **Unit EBITDA Margin** = Realized Price − Unit Cash Cost

### Balance Sheet Adjustments
- Track Net Debt prominently: Total Debt − Cash − Short-term Investments
- Add row: **Net Debt / Mid-Cycle EBITDA** (not trailing)
- Add row: **Net Debt / Trough EBITDA** (stress test)
- Track inventory levels: Days Inventory Outstanding and absolute $
- For resource companies: track PP&E / Reserves (implied per-unit asset value)

### Cash Flow Adjustments
- Separate Maintenance Capex from Growth Capex explicitly
- Add row: **Maintenance FCF** = CFO − Maintenance Capex (measures sustainability)
- Add row: **All-in FCF** = CFO − Total Capex (measures cash generation after growth)
- Track working capital changes as separate line items (inventory, receivables, payables)

### Comps Table Adjustments
- **EV/EBITDA (Normalized):** Primary multiple. Use mid-cycle EBITDA, not trailing
- **P/E (Normalized):** Use normalized EPS (mid-cycle margin or ROE method)
- **EV/EBITDA (Trailing):** Show for reference but flag as misleading
- **P/NAV:** For resource companies (NPV of reserves at strip prices)
- **FCF Yield (Normalized):** Normalized FCF / Market Cap
- **Cost Curve Position:** Quartile ranking vs global peers
- **Dividend Yield:** Note: cyclical dividends may be cut at trough

### DCF Adjustments
- Base year for terminal value: use Year 3-5 (mid-cycle), NEVER Year 1 if at peak/trough
- Terminal margin: mid-cycle average, not current year
- Terminal growth: 2-3% for industrials, 0-2% for depleting resources, 0% for declining commodities
- WACC: may need to adjust for cyclical beta (use 5-10yr beta, not 2yr)
- Sensitivity: show DCF value at ±1x terminal multiple and ±1% WACC

### Additional Model Tabs
- **Cycle Position Dashboard:** ISM data, capacity utilization, inventory levels, commodity prices
- **Commodity Sensitivity Table:** Revenue/EBITDA/FCF/EPS at various commodity price scenarios
- **Breakeven Analysis:** Corporate, asset-level, and FCF breakeven prices
- **Reserve/Resource Summary:** Reserves, RLI, replacement ratio, F&D costs (if applicable)

---

## Phase 8 — Valuation Notes

### Primary Valuation Methods

**1. Normalized EV/EBITDA (most reliable for cyclicals)**
- Use mid-cycle normalized EBITDA, not trailing
- Typical ranges:
  - Diversified Industrials: 8-12x (Caterpillar, Deere at mid-cycle quality)
  - Mining: 4-7x (lower due to commodity exposure and depletion)
  - E&P: 4-6x (reserves deplete, high reinvestment need)
  - Chemicals: 6-9x (varies by specialty vs commodity)
  - Steel: 4-7x (highly cyclical, commodity-like)
  - OFS (oilfield services): 6-10x (asset-light higher, asset-heavy lower)

**2. NAV — Net Asset Value (resource companies)**
- NPV of proven reserves at strip or consensus long-term prices
- Discount rate: 8-12% depending on jurisdiction, commodity, and operational risk
- Add: net cash, non-core assets. Subtract: corporate G&A (capitalize at 6-8x), reclamation liabilities
- P/NAV ranges: <0.8x = deep value / distressed, 0.8-1.0x = undervalued, 1.0-1.3x = fair, >1.3x = premium for growth/quality

**3. Normalized P/E**
- Use normalized EPS (mid-cycle margin method or ROE method)
- Typical ranges: 10-16x for quality cyclicals, 7-10x for commodity-heavy, 14-20x for asset-light industrials
- Counter-intuitive rule: BUY when trailing P/E is high (trough earnings depressed), SELL when trailing P/E is low (peak earnings inflated)

### Secondary Valuation Methods

**4. DCF on Normalized Cash Flows**
- Project 5 years, revert to mid-cycle by Year 3
- Terminal value at normalized FCF and mid-cycle growth rate
- Useful as sanity check on multiples-based valuation

**5. Dividend Yield (for steady dividend payers)**
- Many cyclicals pay variable dividends (base + variable component tied to commodity price)
- Use base dividend only for yield comparison
- Typical: 2-4% base yield for quality cyclicals

### Valuation Cross-Checks
- **Implied commodity price:** Back-solve for commodity price implied by current valuation. If market implies $50 oil but consensus is $70, stock is cheap (or market sees something consensus doesn't)
- **Replacement cost:** EV / Replacement Cost of Assets. <1.0x = cheaper to buy than build (floor valuation)
- **EV/Resource:** EV per unit of reserves ($/boe, $/oz). Compare to peers and F&D cost

### Counter-Cyclical Valuation Rules
| Indicator | Looks Like | Actually Means |
|-----------|-----------|---------------|
| Low trailing P/E | Cheap | Peak earnings — SELL signal |
| High trailing P/E | Expensive | Trough earnings — BUY signal |
| Record FCF yield | Great value | Peak cash flow, unsustainable |
| Negative FCF | Distress | Trough spending, may be investing for recovery |
| High dividend yield | Income play | Dividend may be cut if earnings fall |
| Low EV/EBITDA (trailing) | Bargain | EBITDA at peak, will compress |

---

## Phase 9 — Report Sections

### Required Sections for Cyclical Companies
1. **Cycle Position Assessment** — Current position (early/mid/late/trough) with supporting evidence: capacity utilization, ISM, order backlogs, inventory levels, commodity price vs cost curve
2. **Commodity Price Sensitivity** — Table showing Revenue, EBITDA, FCF, and EPS at base / bull / bear commodity price assumptions. Include breakeven price
3. **Cost Curve / Breakeven Chart** — Company position vs global peers on cost curve. Show corporate breakeven, asset-level breakeven, and FCF breakeven prices
4. **Mid-Cycle Normalization Bridge** — Walk from trailing EBITDA to normalized EBITDA: trailing → adjust for commodity price → adjust for margin normalization → adjust for volume → normalized
5. **Reserve / Resource Summary** (if applicable) — Reserves, RLI, replacement ratio, F&D cost, cost curve position

### Summary Line 3 Format
```
EV/EBITDA (norm) [X.Xx] | P/E (norm) [X.Xx] | Dividend Yield [X.X%] | Cycle Position [early/mid/late/trough]
```

### Key Charts
- Commodity price vs company EBITDA margin (overlay, 10yr history)
- Cost curve position chart (industry global cost curve with company marked)
- Normalized vs trailing valuation multiples (show divergence)
- Capex vs D&A history (identify capex cycle phase)
- Net Debt / EBITDA at trailing vs mid-cycle vs trough EBITDA
- Reserve life and replacement ratio trend (resource companies)

### Red Flags to Highlight
- Trailing P/E <8x at record earnings (classic peak signal)
- Net Debt / Trough EBITDA >4x (balance sheet risk in downturn)
- Replacement ratio <100% for 3+ consecutive years (depleting without replacing)
- Capex / D&A >2.5x sustained (late cycle spending boom)
- Management guiding "this time is different" or "structural deficit" at cycle high
- Large acquisitions at peak commodity prices
- Cost curve position deteriorating (Q1 → Q2, or Q2 → Q3 over time)
