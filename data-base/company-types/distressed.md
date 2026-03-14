# Company Type: distressed

## Description

Companies facing severe financial stress, potential bankruptcy, or active restructuring. Traditional valuation frameworks (DCF, peer multiples on normalized earnings) break down because the going-concern assumption is uncertain. Valuation shifts to recovery analysis, liquidation value, and restructuring scenarios. The fundamental question is binary: does the business survive as a going concern, and if so, what is the equity worth after creditors are satisfied?

**Archetypes:** Companies in or near Chapter 11 (historical: Hertz 2020, J.Crew 2020, Lehman 2008), turnaround situations (GE 2018-2022), highly leveraged companies with covenant violations, companies with going concern audit opinions.

**Key characteristics:**
- Debt/EBITDA >6x or rising rapidly toward that level
- Interest coverage ratio (EBIT/Interest) <1.5x, often <1.0x (cannot service debt from operations)
- CDS spread >500 bps (market pricing significant default probability)
- Liquidity crisis: cash + revolver availability insufficient to cover near-term obligations
- Covenant violations or waiver requests on credit facilities
- Going concern opinion from auditors (ASC 205-40 / ISA 570)
- Negative shareholders' equity on the balance sheet
- Credit rating below investment grade (BB+ or lower), often CCC or below
- Management turnover, restructuring advisors engaged, strategic alternatives announced
- Trading at distressed levels: bonds below 70 cents on the dollar, equity down >80% from peak

**Classification triggers — any 2 of the following:**
- Debt/EBITDA >6x
- Interest Coverage <1.0x
- CDS spread >500 bps
- Liquidity runway <12 months
- Covenant breach (actual or anticipated)
- Going concern audit opinion
- Negative equity on balance sheet
- Announced restructuring, forbearance agreement, or retention of restructuring advisors

---

## Key Metrics — Formulas, Ranges, and Interpretation

### Credit Distress Indicators

**Altman Z-Score**
- Formula: `Z = 1.2A + 1.4B + 3.3C + 0.6D + 1.0E`
- Where: A = Working Capital / Total Assets, B = Retained Earnings / Total Assets, C = EBIT / Total Assets, D = Market Value of Equity / Total Liabilities, E = Revenue / Total Assets
- Why it matters: Composite bankruptcy prediction model. Developed for manufacturing companies but broadly applied. Provides a single-number distress indicator combining liquidity, profitability, leverage, solvency, and efficiency.
- Ranges: >3.0 = safe zone, low bankruptcy probability. 1.8-3.0 = gray zone, moderate risk, warrants close monitoring. <1.8 = distress zone, high bankruptcy probability within 2 years. <1.0 = severe distress, imminent risk.
- Limitation: less reliable for financial companies, service companies, and non-US firms. Use modified Z-scores (Z'-Score for private firms, Z''-Score for non-manufacturers) where appropriate.

**Interest Coverage Ratio**
- Formula: `EBIT / Interest Expense`
- Why it matters: Measures the company's ability to service debt from operating earnings. Below 1.0x means the company cannot cover interest payments from operations — it is burning cash or relying on asset sales, refinancing, or new borrowing.
- Ranges: >3.0x = comfortable (not distressed). 1.5-3.0x = stressed, watch closely. 1.0-1.5x = severely stressed, debt service consuming nearly all operating income. <1.0x = distressed, cannot service debt from operations. Negative = EBIT is negative, deep distress.

**Fixed Charge Coverage Ratio**
- Formula: `(EBITDA - CapEx) / (Interest Expense + Scheduled Debt Maturities + Lease Payments)`
- Why it matters: Broader than interest coverage. Includes all mandatory cash outflows (principal repayment, leases), not just interest. More accurately reflects true debt service burden.
- Ranges: >1.5x = manageable. 1.0-1.5x = tight, requires careful cash management. <1.0x = cannot cover fixed charges, must use cash reserves or seek relief.

**CDS Spread**
- Formula: Annual premium (in basis points) to insure against default on the company's debt, traded in credit default swap market.
- Why it matters: Market-implied default probability. CDS spreads react faster than credit ratings. Widening CDS spread is an early warning signal.
- Ranges: <100 bps = investment grade, low risk. 100-300 bps = elevated risk. 300-500 bps = high risk, approaching distress. 500-1000 bps = distressed. >1000 bps = market pricing high probability of default.
- Implied default probability: rough approximation = CDS Spread / (1 - Recovery Rate). At 500 bps spread and 40% assumed recovery, implied annual default probability is approximately 8.3%.

### Liquidity Metrics

**Liquidity Ratio (Cash + Available Revolver / Near-Term Obligations)**
- Formula: `(Cash + Short-term Investments + Undrawn Revolver Capacity) / (Debt Maturities within 12 months + Interest Payments + Minimum Operating Cash Needs)`
- Why it matters: The most critical metric for distressed companies. When liquidity runs out, the company files for bankruptcy regardless of long-term viability. This is a survival metric.
- Ranges: >2.0x = adequate liquidity buffer. 1.5-2.0x = manageable but monitor weekly. 1.0-1.5x = tight, contingency planning required. <1.0x = liquidity crisis, imminent need for financing, asset sales, or restructuring.

**Cash Runway (Months)**
- Formula: `(Cash + Undrawn Revolver) / Monthly Cash Burn Rate`
- Where: Monthly Cash Burn = negative monthly operating cash flow + mandatory debt service
- Why it matters: Counts the months until the company runs out of cash at current burn rate. The clock ticking toward zero is the primary catalyst for restructuring.
- Ranges: >24 months = time to execute turnaround. 12-24 months = urgency but room to maneuver. 6-12 months = critical, restructuring or capital raise likely imminent. <6 months = emergency, bankruptcy filing probable unless immediate action.

**Weekly Cash Flow Forecast Variance**
- Formula: `(Actual Weekly Cash Flow - Forecasted Weekly Cash Flow) / |Forecasted Weekly Cash Flow| x 100`
- Why it matters: In deep distress, companies shift to weekly (or even daily) cash forecasting. Variance from forecast indicates management's ability to control cash. Consistently negative variance = faster deterioration than expected.
- Ranges: <5% variance = good forecast accuracy. 5-15% = acceptable. >15% = poor visibility into cash, increases bankruptcy risk.

### Leverage and Debt Structure

**Net Debt / EBITDA**
- Formula: `(Total Debt - Cash) / EBITDA`
- Why it matters: Standard leverage ratio. At distressed levels (>6x), small changes in EBITDA have massive impact on the ratio. Also, EBITDA may not be representative of sustainable earnings.
- Ranges: <3.0x = not distressed (different company type). 3.0-5.0x = highly leveraged but potentially manageable. 5.0-7.0x = severely leveraged, distress risk high. >7.0x = deeply distressed, restructuring likely required. >10x or negative EBITDA = extreme distress.
- Deleveraging check: when Debt/EBITDA improves, ALWAYS verify whether debt actually decreased (through repayment or restructuring — durable) or EBITDA grew (potentially fragile and reversible). Show absolute debt figures alongside the ratio.

**Secured Debt / Total Debt**
- Formula: `Senior Secured Debt / Total Debt x 100`
- Why it matters: Higher proportion of secured debt means less room for additional borrowing (fewer unencumbered assets) and lower recovery for unsecured creditors in bankruptcy.
- Ranges: <30% = mostly unsecured, more financial flexibility. 30-60% = mixed structure. >60% = heavily secured, unsecured creditors face significant haircuts in restructuring.

**Debt Maturity Wall**
- Formula: Chart annual debt maturities for next 5 years as $ amounts
- Why it matters: Near-term maturity clusters are the proximate cause of many bankruptcies. Even a solvent company can be forced into restructuring if it cannot refinance a maturing tranche.
- Red flags: >20% of total debt maturing within 12 months without clear refinancing path. Multiple tranches maturing in same year. Maturity wall coinciding with covenant test dates.

### Recovery Metrics

**Enterprise Value at Emergence (Reorganization Value)**
- Formula: Estimated enterprise value of the reorganized business upon exit from Chapter 11 or restructuring completion. Typically = projected EBITDA at emergence x appropriate multiple for reorganized peer group.
- Why it matters: Determines how much value is available to distribute to creditors. If reorganization value < total claims, junior creditors and equity are impaired.
- Estimation: Use 4-6x EBITDA for industrial companies, 5-8x for services, 8-12x for asset-light businesses. Apply to normalized/sustainable EBITDA post-restructuring.

**Recovery Rate by Tranche**
- Formula: `Recovery = (Value Allocated to Tranche) / (Face Value of Tranche Claims) x 100`
- Why it matters: The core output of distressed analysis. Determines what each class of creditors receives.
- Typical ranges: Senior Secured (1st Lien): 60-90% recovery. Senior Secured (2nd Lien): 30-60%. Senior Unsecured: 20-50%. Subordinated: 5-25%. Equity: 0-5% (often zero — common equity is typically wiped out in bankruptcy).
- Absolute priority rule: senior claims must be satisfied in full before junior claims receive anything, unless a plan of reorganization provides otherwise (cramdown).

**Liquidation Value**
- Formula: Sum of estimated realizable values of all assets if sold individually (orderly or forced liquidation)
- Why it matters: Floor value. If liquidation value > going-concern value, the company should be liquidated rather than reorganized. Liquidation value also sets the minimum recovery for secured creditors.
- Asset recovery assumptions (orderly liquidation): Cash = 100%. Accounts Receivable = 70-90%. Inventory = 40-70% (depends on perishability and specificity). PP&E = 30-60%. Intangibles/Goodwill = 0-10%. Real estate = 50-80%.
- Forced liquidation: apply additional 20-40% haircut to orderly values.

---

## Phase 2 — Additional Data to Collect

### Debt Structure Detail
- Complete debt schedule: tranche, type (revolver, term loan, bonds), secured/unsecured, principal amount, interest rate (fixed/floating), maturity date, key covenants
- Covenant compliance: current levels vs covenant thresholds for each financial covenant (leverage ratio, interest coverage, minimum EBITDA, minimum liquidity)
- Covenant waiver or amendment history: dates, terms, fees paid, concessions made
- Accrued and unpaid interest (if any payments have been missed)
- Cross-default provisions: identify if a default on one tranche triggers default on others
- Change of control provisions in debt agreements

### Liquidity Sources and Uses
- Cash and cash equivalents (most recent, ideally monthly)
- Revolver: committed size, drawn amount, available amount, any borrowing base limitations
- Accounts receivable factoring or securitization facilities
- Near-term cash obligations: debt maturities (12 months), interest payments, lease payments, pension contributions, tax obligations, capital commitments
- DIP financing terms (if in Chapter 11): size, rate, fees, milestones, budget constraints

### Asset Valuation Data
- Book value of all major asset categories (for liquidation analysis)
- Appraised values of real estate, equipment, and other hard assets (if available from filings)
- Intellectual property: patents, trademarks, licenses — any independent valuation or comparable transactions
- Subsidiary values: if the company has saleable business units, estimate standalone value
- Liens and encumbrances: which assets are pledged as collateral for which debt

### Legal and Restructuring Process
- Restructuring advisor engaged (yes/no, which firm — Lazard, Houlihan Lokey, PJT, Evercore)
- Legal counsel (Weil, Kirkland, Davis Polk — engagement signals seriousness)
- Pre-petition negotiations: support agreements, lock-up agreements with creditors
- Key creditor groups: ad hoc group composition, their advisors, their stated positions
- Timeline: petition date (if filed), exclusivity period, plan proposal deadline, confirmation hearing
- DIP budget and milestones

### Operational Data for Turnaround Assessment
- Revenue trend (monthly if available, quarterly at minimum)
- EBITDA trend (last 8 quarters, to assess deterioration or stabilization)
- Customer retention: are key customers leaving due to distress uncertainty?
- Supplier terms: are suppliers demanding cash-on-delivery or tightening credit?
- Employee retention: key management departures, workforce reductions
- Operational restructuring actions taken: cost cuts, facility closures, product line exits

---

## Phase 5 — Additional Analysis

### Liquidity Analysis (Priority 1)
- Build 13-week cash flow forecast: starting cash + operating inflows - operating outflows - debt service - capex = ending cash, weekly for 13 weeks.
- Identify the "liquidity trough" — the lowest cash point in the forecast. If trough is below minimum operating cash needs, the company will need additional financing or restructuring.
- Stress scenarios: What if revenue falls 10% / 20% / 30% from forecast? When does cash hit zero in each scenario?
- Revolver availability: is the borrowing base shrinking as collateral values decline?

### Debt Waterfall and Recovery Analysis
- Build the priority-of-claims waterfall: Senior Secured (1st Lien) > Senior Secured (2nd Lien) > Senior Unsecured > Subordinated > Mezzanine > Preferred Equity > Common Equity
- Estimate enterprise value under three scenarios: (a) going-concern reorganization, (b) orderly liquidation, (c) forced liquidation
- Allocate value top-down through the waterfall. The "fulcrum security" is the tranche where the value runs out — the most senior claim that is impaired. The fulcrum security often converts to equity in restructuring.
- Calculate recovery rate for each tranche under each scenario.

### Going-Concern Viability Assessment
- Core question: Is the business operationally viable if the capital structure is fixed? If yes, restructure the debt. If no, liquidate.
- Operational viability indicators: positive EBITDA (even if margins are thin), defensible market position, customer retention above 80%, product relevance
- Capital structure viability: can the company service a right-sized debt load? Model target Debt/EBITDA of 3-4x post-restructuring. If sustainable EBITDA x 4 < current total debt, equitization of debt is required.
- Right-sizing analysis: what is the maximum sustainable debt level? `Max Debt = Sustainable EBITDA x Target Leverage (3-4x)`. Debt above this amount must be converted to equity or forgiven.

### Restructuring Scenario Modeling
- **Scenario 1: Out-of-Court Restructuring** — Debt exchange (new notes at lower principal and/or extended maturity for existing notes), liability management exercise, amend-and-extend. Fastest, cheapest, least disruptive. Requires >90% creditor consent typically.
- **Scenario 2: Pre-Packaged Chapter 11** — Pre-negotiated plan with key creditor groups before filing. In and out of bankruptcy in 2-4 months. Requires >67% in amount and >50% in number of each impaired class.
- **Scenario 3: Free-Fall Chapter 11** — Filing without a pre-negotiated plan. 12-24+ months in bankruptcy. Most expensive (professional fees 5-10% of estate value). Highest uncertainty.
- **Scenario 4: Liquidation (Chapter 7)** — Orderly wind-down of assets. Only if going-concern value < liquidation value or no viable reorganization plan.
- For each scenario: estimate timeline, costs, recovery rates, and probability.

### DIP Financing Analysis (if in Chapter 11)
- DIP facility terms: size, rate (typically SOFR + 600-1000 bps), fees (3-5% commitment fee), collateral, budget milestones
- Roll-up provisions: does DIP lender "roll up" pre-petition claims into DIP (effectively improving their priority)?
- Budget compliance: is the debtor meeting DIP budget milestones? Variance triggers can accelerate DIP maturity.
- Priming: does DIP facility prime existing liens? Impact on pre-petition secured creditor recovery.

### Fresh Start Accounting Impact
- Companies emerging from Chapter 11 may apply fresh-start accounting (ASC 852) if: (a) reorganization value < total pre-petition liabilities + post-petition claims, and (b) existing shareholders lose control.
- Impact: assets and liabilities revalued to fair value, accumulated deficit eliminated, goodwill may be created or eliminated. Post-emergence financial statements are not comparable to pre-petition.
- Analyst adjustment: when comparing post-emergence company to pre-petition, normalize for fresh-start adjustments.

---

## Phase 6 — Assumption Overrides

### Revenue Assumptions
- Do NOT use historical growth rates. Distressed companies have broken revenue trajectories.
- Year 1: model based on current run-rate with adjustment for customer attrition from distress (assume 5-20% revenue loss from customer departures during bankruptcy or restructuring).
- Year 2-3: model recovery/stabilization. Revenue growth 0-5% as new management executes turnaround.
- Year 4-5: normalize to industry growth rate if turnaround succeeds.
- Downside scenario: continued revenue decline 5-15% per year if turnaround fails.

### Margin Assumptions
- EBITDA margins in Year 1: use current depressed margins, not historical.
- Restructuring charges: model as separate line item (do not bury in COGS or SG&A). Include severance, facility closure costs, professional fees, contract termination.
- Professional fees (in bankruptcy): 5-10% of estate value over the case duration. Model as one-time cost.
- Year 2-3: gradual margin recovery as restructuring benefits take hold. Target turnaround EBITDA margin = historical average minus 200-400 bps (permanent impairment from lost customers, scale, or market position).
- Year 4-5: stabilize margins at new normalized level.

### Capital Structure Assumptions (Post-Restructuring)
- Model the post-restructuring capital structure: reduced debt level (target 3-4x Debt/EBITDA), new equity (from debt-for-equity conversion), new debt terms (lower interest rate, extended maturities)
- Exit financing: new revolving credit facility and term loans at market rates for the company's post-emergence credit profile
- New equity: model diluted share count reflecting new shares issued to creditors who converted debt to equity. Pre-petition equity typically receives 0-5% of new equity (if anything).
- Warrants: often issued to pre-petition equity as "tip" to avoid litigation. Model dilution from warrant exercise.

### CapEx Assumptions
- Maintenance CapEx only during distress: 70-100% of depreciation. No growth CapEx.
- Post-emergence Year 1-2: continued maintenance CapEx only.
- Year 3+: gradually reintroduce growth CapEx if turnaround succeeds.

### Working Capital Assumptions
- Working capital may deteriorate during distress: suppliers demand faster payment (payables shrink), customers delay payment (receivables lengthen), inventory may build up (slower sales)
- Model NWC/Revenue ratio increasing 200-500 bps during distress period
- Post-emergence: gradual normalization over 2-3 years as trade relationships are rebuilt

### Tax Rate
- Post-restructuring: significant NOL carryforwards from years of losses and potentially cancellation of debt income (CODI) offset
- Model 0% effective tax rate for 3-5 years post-emergence (NOL utilization)
- Section 382 limitation: if ownership change occurs (common in restructuring), annual NOL usage is limited to `Long-Term Tax-Exempt Rate x Fair Market Value of Equity Before Change`. This cap can severely limit NOL usage.

---

## Phase 7 — Model Overrides

### Income Statement Structure
- Revenue: build from current run-rate adjusted for customer attrition
- COGS: model as % of revenue, may increase during distress (loss of scale, supplier terms)
- SG&A: model reductions from restructuring (headcount cuts, facility closures)
- Restructuring charges: separate explicit line item (one-time)
- Professional fees: separate line item during restructuring period
- D&A: from asset base (may change significantly with fresh-start accounting)
- Interest expense: model pre-restructuring debt service, then post-restructuring reduced debt
- Debt forgiveness/CODI: when debt is cancelled, the forgiven amount is taxable income (unless in Title 11 bankruptcy). Model as extraordinary item.
- Tax: per NOL and Section 382 assumptions

### Balance Sheet Structure
- Assets: may be revalued under fresh-start accounting
- Goodwill: likely written off entirely in restructuring; may reappear under fresh-start at different amount
- Debt: model pre-restructuring vs post-restructuring capital structure
- Equity: likely negative pre-restructuring; resets to positive post-emergence (new shares issued to creditors)
- DIP facility: model as super-priority debt during Chapter 11 period, repaid at emergence

### Cash Flow Statement Structure
- Operating: Net Income (negative) + D&A + Working Capital (deteriorating) + Restructuring charges (non-cash portion) + SBC
- Investing: Maintenance CapEx only. Asset sales (proceeds from divesting non-core assets)
- Financing: DIP borrowing, DIP repayment, exit facility borrowing, pre-petition debt service (frozen in Ch.11), post-emergence debt service
- Key: track cash balance weekly/monthly to verify liquidity assumptions

### Comparable Companies Analysis
- **Primary multiples:** Avoid applying standard multiples to distressed earnings. Current EBITDA is not representative of normalized earnings.
- **If company is expected to survive (going-concern):**
  - Apply turnaround peer multiples to normalized/projected post-restructuring EBITDA: 4-7x EV/EBITDA (discount to healthy peers due to execution risk)
  - Comparable restructuring transactions: what multiples did similar companies emerge at?
- **If liquidation is likely:**
  - Multiples are irrelevant. Use asset-based valuation (liquidation analysis).
- **Avoid:**
  - P/E on current negative earnings
  - EV/Revenue without reference to margin trajectory
  - Applying healthy-company multiples to depressed metrics
  - Historical averages of the company's own multiples (the business has fundamentally changed)

### DCF Model — Distressed Adjustments
- **Only use DCF if going-concern viability is established** (EBITDA positive and recoverable). If viability is uncertain, use scenario-weighted approach (see below).
- **Projection period:** 5-7 years from emergence (need time for turnaround execution)
- **UFCF:** model restructured operations with margin recovery trajectory
- **WACC:** 12-18% (reflecting high risk, elevated beta, and distressed cost of debt)
  - Beta: 2.0-3.0 (extreme volatility)
  - Cost of equity: 15-25% (distress premium)
  - Cost of debt: 10-15% (distressed debt market rates)
- **Terminal value:** use conservative terminal growth (1.5-2.5%) and higher terminal multiple discount
- **Terminal value as % of total:** typically 50-65% (lower than mature because near-term years are volatile)
- **Key adjustment:** apply a "going-concern probability" to DCF value. If there is a 30% chance of liquidation, `Expected Value = 70% x DCF Value + 30% x Liquidation Value`

### Additional Model Rows (Below Net Income)
- Liquidity: ending cash + undrawn revolver = total liquidity
- Cash Runway (months)
- Debt/EBITDA (pre- and post-restructuring)
- Interest Coverage (EBIT / Interest)
- Fixed Charge Coverage
- Altman Z-Score
- Recovery Rate by tranche (linked to enterprise value allocation)
- Restructuring charges (cumulative)
- Professional fees (cumulative)
- DIP facility: drawn, available, milestones met
- NOL balance remaining
- Post-emergence diluted share count

---

## Phase 8 — Valuation Notes

### Primary Valuation: Recovery Analysis
- Build the debt waterfall and allocate enterprise value (going-concern and liquidation) to each tranche
- The fulcrum security (most senior impaired tranche) is the key analytical output
- Recovery analysis weight: 40-50% of valuation framework
- Outputs: recovery rate by tranche (%), implied equity value (often zero or near-zero for common shares in deep distress)

### Secondary Valuation: Scenario-Weighted Enterprise Value
- Assign probabilities to each scenario:
  - Out-of-court restructuring: P = [X]%, EV = [Y]
  - Pre-packaged Chapter 11: P = [X]%, EV = [Y]
  - Free-fall Chapter 11: P = [X]%, EV = [Y]
  - Liquidation: P = [X]%, EV = [Y]
- Expected EV = probability-weighted average of scenario EVs
- Weight: 30-40% of valuation framework

### Cross-Check: Liquidation Analysis
- Asset-by-asset liquidation value (orderly and forced)
- Compare to going-concern value: if liquidation > going-concern, the company should not be reorganized
- Weight: 10-20% (floor value cross-check)

### Cross-Check: Comparable Restructuring Transactions
- What multiples did similar companies trade at upon emergence from bankruptcy?
- What recovery rates did similar capital structures achieve?
- Useful for calibrating emergence multiple and recovery assumptions

### Avoid
- Traditional peer multiples on depressed/negative earnings (meaningless)
- DCF as primary method without addressing going-concern risk (overstates value)
- Historical valuation averages for the company itself (business has structurally changed)
- Ignoring liquidation scenario entirely (always model as downside)

### Blended Target Price (if equity has value)
- Recovery analysis (40-50%) + Scenario-weighted EV (30-40%) + Liquidation floor (10-20%)
- For equity: only meaningful if recovery analysis shows equity recovery >0%
- Show range: liquidation (floor) to successful turnaround (ceiling)
- Warning: equity in distressed situations is highly speculative. Binary outcomes are common.

### Rating Framework (Distressed Context)
- Buy (Speculative): equity has meaningful option value; recovery analysis suggests >$0 equity value with >50% probability
- Hold: uncertain outcome; hold for existing positions, do not add
- Sell: recovery analysis implies zero equity; no catalyst for turnaround; better to realize tax loss
- Not Rated: pre-petition equity in Chapter 11 where outcome is highly uncertain

---

## Phase 9 — Report Sections

### Required Sections
1. **Situation Overview** (1-2 paragraphs): what caused the distress, current status (pre-petition, in Chapter 11, post-emergence), key parties involved
2. **Liquidity Analysis**: cash position, burn rate, runway, revolver availability, DIP financing (if applicable)
3. **Debt Waterfall**: complete capital structure table with tranche, priority, principal, interest rate, maturity, collateral, covenants
4. **Recovery Analysis**: going-concern value allocation through waterfall, liquidation analysis, recovery rate by tranche
5. **Restructuring Scenario Analysis**: out-of-court, pre-pack, free-fall, liquidation — probability, timeline, cost, recovery by scenario
6. **Operational Assessment**: is the business operationally viable? Revenue trajectory, margin outlook, competitive position, management capability
7. **Valuation**: scenario-weighted EV, implied equity value (if any), sensitivity analysis
8. **Risk Factors**: 3-5 key risks — liquidation risk, DIP covenant breach, customer/supplier attrition, management execution, legal/litigation risk
9. **Timeline and Catalysts**: key milestones (plan filing, creditor vote, confirmation hearing, emergence date), upside catalysts (better-than-expected EBITDA, asset sale proceeds), downside catalysts (missed DIP milestones, customer losses, litigation)

### Required Charts
1. **Debt Waterfall Visualization**: horizontal stacked bar showing each tranche's principal amount with color coding by priority (secured vs unsecured vs equity), and a vertical line at estimated enterprise value showing where value runs out (fulcrum)
2. **Liquidity Runway**: line chart of projected cash balance over next 12-18 months under base, stress, and severe stress scenarios, with a horizontal line at minimum cash needs
3. **Recovery Rate Sensitivity**: heatmap showing recovery rate by tranche across EBITDA scenarios (rows) and exit multiples (columns)
4. **Scenario Probability Tree**: decision tree or flow chart showing restructuring scenarios, probabilities, and outcomes
5. **EBITDA Bridge**: waterfall from current EBITDA to projected post-restructuring EBITDA (cost cuts + revenue stabilization - permanent impairment = restructured EBITDA)
6. **Debt Maturity Profile**: bar chart showing debt maturities by year for next 5 years, color-coded by tranche
7. **Historical Deterioration**: dual-axis line chart showing Debt/EBITDA (rising) and Interest Coverage (falling) over trailing 3-5 years to visualize the path into distress

### Summary Line 3 (one-liner for report header)
Format: `Debt/EBITDA: [X]x | Int Coverage: [X]x | Cash Runway: [X]mo | Z-Score: [X] | Recovery: [Secured X% / Unsecured X%]`

---

## Transition Signals

### distressed -> mature_value (Successful Turnaround)
- Debt/EBITDA reduced to <3.5x (through repayment, equity conversion, or EBITDA recovery)
- Interest coverage improves to >3.0x
- Positive FCF for 4+ consecutive quarters
- Credit rating upgraded to investment grade (BBB- or higher)
- CDS spread narrows below 200 bps
- Resumed dividend or buyback program
- Action: reclassify to mature_value, transition to standard DCF + peer multiples, remove restructuring scenarios

### distressed -> growth (Turnaround with Acceleration)
- Post-restructuring company exits bankruptcy with right-sized balance sheet and high-growth business
- Revenue growth accelerates >20% with new capital structure enabling investment
- Debt/EBITDA <3.0x, ample liquidity, management focused on growth
- Action: reclassify to growth, apply growth valuation framework

### distressed -> liquidation (Failed Restructuring)
- Going-concern value determined to be below liquidation value
- Chapter 11 case converts to Chapter 7 (liquidation)
- Or: company completes orderly wind-down outside bankruptcy
- No viable reorganization plan achieves creditor support
- Action: switch entirely to liquidation analysis, equity value = 0 in most cases

### distressed -> cyclical (Cycle-Driven Recovery)
- Distress was caused by cyclical downturn (not structural decline)
- Industry fundamentals recover, EBITDA normalizes
- Leverage returns to manageable levels (Debt/EBITDA <4.0x) purely from EBITDA recovery
- Action: reclassify to cyclical, apply mid-cycle valuation. Caution: deleveraging from EBITDA growth alone is fragile — always check absolute debt levels.
