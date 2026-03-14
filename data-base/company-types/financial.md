# Company Type: financial

## Description

Banks, insurance companies, asset managers, and specialty finance. Capital structure IS the
business — debt is not financing, it is raw material (deposits for banks, float for insurers).
You cannot separate operating from financing activities, which makes EV/EBITDA meaningless
and standard DCF inapplicable. Valued on book value, ROE, and net interest metrics.

Examples: JPMorgan Chase (money center bank), US Bancorp (regional bank), Goldman Sachs
(investment bank), Chubb (P&C insurance), MetLife (life insurance), Blackstone (asset manager).

**Important classification note:** Payments companies (Visa, Mastercard, PayPal) and data/analytics
providers (S&P Global, MSCI) are NOT financial company type despite being in the "financials"
sector. They are asset-light, fee-based businesses — classify as `growth` or `mature_value`.
Similarly, fintech lenders that securitize everything and retain no credit risk may be better
classified as `growth`.

---

## Phase 2 — Additional Data to Collect

### Net Interest Income (Banks)
- Interest Income: total interest earned on loans, securities, and other earning assets
- Interest Expense: total interest paid on deposits, borrowings, and other liabilities
- Net Interest Income (NII): Interest Income − Interest Expense
- Net Interest Margin (NIM): NII / Average Earning Assets
  - Money center banks: 1.8-2.5% typical (large trading books dilute)
  - Regional banks: 3.0-3.8% typical (loan-heavy, deposit-funded)
  - Community banks: 3.2-4.0% typical (highest NIM, smallest scale)
- Earning Asset Composition: % loans vs % securities vs % other
- Deposit Composition: % non-interest bearing (free funding) vs interest-bearing
  - Non-interest bearing deposits / Total Deposits: >30% = excellent, 20-30% = good, <20% = rate-sensitive
- Cost of Deposits: interest on deposits / average interest-bearing deposits
  - <1.5% = low cost franchise, 1.5-2.5% = average, >2.5% = rate-sensitive or wholesale-funded
- Loan-to-Deposit Ratio: Total Loans / Total Deposits
  - 70-85% = conservative, 85-95% = normal, >95% = reliant on wholesale funding

### Non-Interest Income (Banks)
- Trading Revenue: fixed income, equities, commodities. Volatile, mark-to-market
- Investment Banking Fees: advisory (M&A), underwriting (ECM, DCM)
- Wealth Management / Asset Management fees: recurring, AUM-based
- Service Charges & Fees: account fees, card interchange, ATM, overdraft
- Mortgage Banking: origination fees, servicing income, MSR valuation changes
- Non-Interest Income / Total Revenue:
  - Money center banks: 40-55% (diversified income)
  - Regional banks: 20-35% (loan-centric)
  - Investment banks: 70-85% (fee and trading driven)

### Credit Quality (Banks)
- Non-Performing Loans (NPL) = loans 90+ days past due or on nonaccrual
- NPL Ratio: NPLs / Total Loans
  - Healthy: <0.5% (pristine credit)
  - Normal: 0.5-1.0%
  - Concern: 1.0-2.0%
  - Distressed: >2.0%
- Net Charge-Offs (NCO): loans written off minus recoveries
- NCO Ratio: Annualized NCOs / Average Loans
  - Normal: 0.2-0.5%
  - Elevated: 0.5-1.0%
  - Stressed: 1.0-2.0%
  - Crisis: >2.0%
- Provision for Credit Losses (PCL): expense taken to build loan loss reserves
- PCL / Average Loans: provision rate
  - Normal: 0.3-0.5%
  - Building reserves: 0.5-1.0%
  - Stressed: 1.0-3.0%
  - Crisis: 3.0%+
- Loan Loss Reserve (Allowance for Credit Losses / Total Loans):
  - Normal: 1.0-1.5%
  - Well-reserved: 1.5-2.5%
  - Under-reserved if Reserve / NPL < 100%
- Reserve Coverage Ratio: Loan Loss Reserve / Non-Performing Loans
  - Adequate: >100% (reserves cover all NPLs)
  - Strong: >150% (conservative provisioning)
  - Weak: <80% (under-reserved, potential future charges)

### Capital Adequacy (Banks)
- CET1 Ratio: Common Equity Tier 1 Capital / Risk-Weighted Assets
  - Regulatory minimum: ~4.5% (Basel III)
  - Well-capitalized: >10%
  - G-SIB surcharge: additional 1-3.5% for systemically important banks
  - Target for large US banks: typically 11-13%
- Tier 1 Capital Ratio: Tier 1 Capital / RWA. Minimum 6%
- Total Capital Ratio: Total Capital / RWA. Minimum 8%
- Leverage Ratio: Tier 1 Capital / Total Assets (unweighted). Minimum 4% for large banks
- Supplementary Leverage Ratio (SLR): Tier 1 / (Total Assets + Off-Balance Sheet). Minimum 3%, 5% for G-SIBs
- Liquidity Coverage Ratio (LCR): HQLA / 30-day Net Cash Outflows. Minimum 100%
- Tangible Common Equity (TCE) Ratio: TCE / Tangible Assets
  - >8% = well-capitalized
  - 6-8% = adequate
  - <6% = thin capital cushion

### Efficiency Metrics (Banks)
- Efficiency Ratio: Non-Interest Expense / (NII + Non-Interest Income)
  - Best-in-class: <50% (rare — JPM, USB historically)
  - Good: 50-55%
  - Average: 55-65%
  - Poor: >65% (high cost structure, restructuring needed)
- Revenue per Employee: measure of productivity
- Assets per Employee: scale efficiency indicator
- Cost-to-Income trend: improving = positive signal, stable = neutral, rising = negative

### Insurance-Specific Data
- Gross Written Premiums (GWP): total premiums before reinsurance
- Net Written Premiums (NWP): premiums retained after ceding to reinsurers
- Net Earned Premiums (NEP): premiums recognized as revenue over the policy period
- Loss Ratio: Incurred Losses / Earned Premiums
  - P&C typical: 58-68% (normal year), 65-80% (cat-heavy year)
  - Life: measured differently, focus on benefit ratio
- Expense Ratio: Underwriting Expenses / Written Premiums
  - Typical: 25-35%
  - Direct writers (GEICO model): 20-27% (no broker commissions)
  - Broker-distributed: 30-38%
- Combined Ratio: Loss Ratio + Expense Ratio
  - <92% = excellent underwriting, strong profit
  - 92-96% = good, solid underwriting profit
  - 96-100% = break-even underwriting, relies on investment income for profit
  - >100% = underwriting loss (acceptable short-term if reserving is conservative and investment income covers)
- Calendar Year vs Accident Year Combined Ratio:
  - Calendar year includes prior-year reserve development
  - Accident year is current-period losses only (purer measure of underwriting quality)
- Reserve Development: change in prior-year loss estimates
  - Favorable: prior reserves were over-estimated, releases profit = quality reserving
  - Adverse: prior reserves were under-estimated, charges current earnings = red flag
- Investment Portfolio: asset allocation, duration, yield
  - Investment Yield on Float: P&C 2-4%, Life 3-5%
  - Duration mismatch: assets vs liabilities (especially critical for life insurers)

### Asset Manager Data (if applicable)
- Assets Under Management (AUM): total and by asset class
- AUM Flows: organic net inflows/(outflows) as % of beginning AUM
  - >5% organic growth = strong, 0-5% = stable, negative = losing assets
- Fee Rate: management fees / average AUM (in basis points)
  - Active equity: 40-80 bps
  - Fixed income: 15-40 bps
  - Passive/ETF: 3-20 bps
  - Alternative/PE: 100-200 bps (plus carry)
- Performance Fees / Carried Interest: % of AUM, vesting schedule
- Fee-Related Earnings (FRE): management fees − operating expenses (recurring, high quality)

---

## Phase 5 — Additional Analysis

### Why EV/EBITDA Does Not Work for Financials
- Enterprise Value = Equity Value + Net Debt − Cash. For banks, "debt" includes customer
  deposits, which are the raw material of the business, not financing
- A bank with more deposits is BETTER, not more levered in the traditional sense
- Interest expense is an operating cost (cost of funding), not a financing cost
- EBITDA strips out interest, but interest is the primary cost of a bank's core business
- Operating vs financing activities are inseparable: a loan is simultaneously an operating
  asset and funded by a financing liability
- Result: EV and EBITDA are meaningless for banks, insurers, and most financial companies

### NIM Trend and Rate Sensitivity
- NIM sensitivity to interest rates: estimate change in NII per ±100bps parallel rate shift
  - Asset-sensitive banks (more floating-rate loans): NII increases when rates rise
  - Liability-sensitive banks (more floating-rate deposits): NII decreases when rates rise
  - Duration gap: effective duration of assets minus effective duration of liabilities
- NIM trajectory: expanding (positive for earnings), stable (neutral), compressing (negative)
- Deposit beta: how much of a rate change gets passed through to deposit costs
  - Low beta (<30%): sticky deposits, NIM benefits from rate increases
  - Medium beta (30-50%): moderate pass-through
  - High beta (>50%): competitive deposit market, NIM pressure in rising rates

### Credit Quality Analysis
- Vintage analysis: loan quality by origination year (identifies loose underwriting periods)
- Migration analysis: movement of loans between risk grades over time
- Concentration risk: largest exposures by industry, geography, borrower type
  - CRE (commercial real estate) concentration / Total Capital: >300% = high risk
  - Single borrower limit: typically 15-25% of capital
- Early warning indicators:
  - 30-59 day delinquencies rising (precedes NPL increase by 2-3 quarters)
  - Criticized/classified loans increasing
  - Reserve build without current losses (management sees trouble ahead)

### ROE Decomposition (Banks)

**DuPont Decomposition for Banks:**
```
ROE = ROA × Equity Multiplier
ROE = (NII/Assets + Non-Int Inc/Assets − Non-Int Exp/Assets − Provision/Assets − Tax/Assets) × (Assets/Equity)
```

**Simplified decomposition:**
```
ROE = Net Income / Average Equity
    = (NIM × Earning Assets/Total Assets) × (Total Assets/Equity) × (1 − Efficiency Ratio adj) × (1 − Provision Rate) × (1 − Tax Rate)
```

**ROE benchmarks:**
- Banks: >15% = excellent (JPM-caliber), 12-15% = good, 10-12% = adequate, 8-10% = below cost of equity, <8% = destroying value
- Insurance P&C: >15% = excellent, 12-15% = good, 10-12% = adequate
- Insurance Life: >12% = good, 10-12% = adequate, <10% = below cost of equity
- Asset managers: >20% = excellent (asset-light model), 15-20% = good

**ROA benchmarks (banks):**
- >1.3% = excellent
- 1.0-1.3% = good
- 0.8-1.0% = average
- <0.8% = poor returns on asset base

### Capital Return Capacity
```
Excess Capital = (Current CET1 − Target CET1) × Risk-Weighted Assets
```
- Target CET1: regulatory minimum + management buffer (typically 10-11% for large US banks)
- Deployable capital: excess capital available for buybacks, dividends, or growth
- Payout ratio: (Dividends + Buybacks) / Net Income. Sustainable if <100%, healthy at 60-80%
- Capital generation: retained earnings / beginning CET1 capital (organic capital growth rate)

### Insurance Underwriting Cycle
- Hard market: rising premiums, tighter terms, higher profitability. Combined ratios improving
- Soft market: falling premiums, loose terms, lower profitability. Combined ratios deteriorating
- Cycle length: typically 5-10 years peak-to-peak
- Catastrophe impact: large cat losses accelerate transition from soft to hard market
- Reserve adequacy: track reserve development trends (consistently favorable = conservative reserving)

### Specialty Finance / Non-Bank Classification
- Payments (Visa, Mastercard): reclassify as `growth` or `mature_value`. Use standard EV/EBITDA, P/E
- Exchanges (CME, ICE, Nasdaq): reclassify as `mature_value`. Asset-light, recurring revenue
- Data/analytics (S&P Global, MSCI): reclassify as `growth`. Subscription model
- Asset managers (Blackstone, KKR): partial financial — use P/FRE, P/DE for GP economics
- Mortgage REITs (Annaly, AGNC): financial type — levered spread business, book value driven
- BDCs (Ares Capital, Main Street): financial type — valued on P/NAV and dividend yield

---

## Phase 6 — Assumption Overrides

### Bank Assumptions
- Model NII and Non-Interest Income as separate revenue lines, never combine
- NII projection:
  - Earning asset growth: typically GDP+ for quality banks (3-6%)
  - NIM assumption: use management guidance for Year 1, then mean-revert to 5yr average
  - NII = Average Earning Assets × NIM
- Non-Interest Income:
  - Fee income: grow with AUM, transaction volumes, or GDP
  - Trading revenue: use 3-5yr average (inherently volatile)
  - Investment banking: use 3-5yr average, adjust for cycle
- Provision for Credit Losses:
  - Base case: 0.3-0.5% of average loans (through-cycle normal)
  - Stress case: 1.0-2.0% of average loans
  - Severe stress: 2.5-4.0% of average loans
  - Day-1 CECL reserve build for new loan originations
- Efficiency Ratio: model non-interest expense growth vs revenue growth
  - Positive operating leverage: expense growth < revenue growth
  - Negative operating leverage: expense growth > revenue growth (red flag if sustained)
- Tax Rate: use effective rate from filings (banks often have lower effective rates due to municipal bond income, tax-advantaged leasing, etc.)

### Capital Ratio Constraints
- CET1 must stay above regulatory minimum + management buffer in ALL scenarios
  - G-SIBs: CET1 floor typically 10.0-11.0%
  - Regional banks: CET1 floor typically 9.0-10.0%
- Stress test: calculate CET1 under severe scenario (large credit losses, trading losses, NIM compression)
- Capital return modeling: dividends + buybacks limited by excess capital above floor
- RWA growth: track separately from total asset growth (mix shift to riskier assets increases RWA faster)

### Insurance Assumptions
- Premium growth: model separately for each line of business
  - Rate change: annual price increases/decreases by line
  - Exposure growth: policy count × average premium
- Loss Ratio: use accident year loss ratio, not calendar year (removes reserve development noise)
  - Base case: 5-year average accident year loss ratio
  - Cat load: historical average cat losses + current exposure assessment
- Expense Ratio: relatively stable, model as % of NWP
- Investment Income: portfolio yield × average invested assets
  - Reinvestment yield: current new money rate vs portfolio roll-off rate
  - Duration: match to liability duration (ALM)
- Reserve Development: model zero reserve development in base case (conservative)

### Dividend Discount Model Inputs
- Payout ratio: dividends / net income (target 30-50% for banks, 25-40% for insurers)
- Buyback yield: (shares repurchased × price) / market cap (target 2-4% for well-capitalized banks)
- Total shareholder return = Dividend Yield + Buyback Yield + Earnings Growth
- Retained earnings accrete to book value and support RWA growth

---

## Phase 7 — Model Overrides

### Income Statement Structure (Banks)
Replace standard IS with bank-specific format:
```
Interest Income
− Interest Expense
= Net Interest Income (NII)
+ Non-Interest Income
  Trading Revenue
  Investment Banking Fees
  Wealth Management Fees
  Service Charges & Other
= Total Revenue (NII + Non-Int Income)
− Provision for Credit Losses
= Net Revenue After Provisions
− Non-Interest Expense (Compensation, Technology, Occupancy, Other)
= Pre-Tax Income
− Income Tax Expense
= Net Income
```

### Income Statement Structure (Insurance)
Replace standard IS with insurance-specific format:
```
Net Earned Premiums
+ Net Investment Income
+ Realized Gains/Losses
= Total Revenue
− Losses & Loss Adjustment Expenses
− Policy Acquisition Costs
− Other Underwriting Expenses
= Underwriting Income
+ Investment Income (on surplus)
− Corporate Expenses
= Pre-Tax Income
− Income Tax
= Net Income
```

### Balance Sheet Focus (Banks)
- Assets: Cash & Equivalents, Securities (AFS + HTM), Loans (by type), Goodwill & Intangibles, Other
- Liabilities: Deposits (non-interest bearing, interest-bearing), Borrowings (FHLB, repo, senior notes), Other
- Equity: Common Equity, Preferred, AOCI (mark-to-market on AFS securities — important for unrealized losses)
- Key derived: Tangible Book Value = Total Equity − Goodwill − Intangibles
- Track: TBV per share growth (most important long-term value driver)
  - >8% annual TBV/share growth = excellent
  - 5-8% = good
  - <5% = mediocre, may trade below book

### Comps Table
- **P/B (Price / Book Value):** Banks 0.8-1.8x, Insurance 1.0-2.0x, Asset Mgrs 2-5x
- **P/TBV (Price / Tangible Book Value):** Banks 1.0-2.5x (premium for franchises with goodwill from acquisitions)
- **ROE:** See benchmarks above. Critical: P/B is justified by ROE relative to cost of equity
- **ROA:** Banks only. Normalizes for leverage differences
- **NIM:** Banks only. Franchise quality indicator
- **Efficiency Ratio:** Banks only. Operating efficiency measure
- **Combined Ratio:** Insurance only. Underwriting profitability
- **CET1 Ratio:** Banks only. Capital strength
- **Dividend Yield:** Banks 2-4%, Insurance 1.5-3.5%

### DCF Replacement: Dividend Discount Model (DDM)
- Standard DCF does not work — cannot calculate unlevered free cash flow
- Use DDM: value of equity = PV of future dividends + PV of terminal value
- **Gordon Growth Model (single stage):**
  ```
  P₀ = D₁ / (CoE − g)
  ```
  Where: D₁ = next year dividend, CoE = cost of equity (typically 9-12%), g = sustainable growth rate
- **Two-Stage DDM:**
  ```
  P₀ = Σ(Dₜ / (1+CoE)^t) + Terminal Value / (1+CoE)^n
  Terminal Value = Dₙ₊₁ / (CoE − g_terminal)
  ```
  - Stage 1 (5-10 years): explicit dividend projections based on earnings and payout ratio
  - Stage 2 (terminal): sustainable payout at long-term growth rate
- **Excess Return Model (alternative):**
  ```
  P₀ = BV₀ + Σ((ROE − CoE) × BVₜ₋₁) / (1+CoE)^t + Terminal Excess Return
  ```
  - Values bank based on book value + present value of excess returns above cost of equity
  - If ROE = CoE, stock should trade at 1.0x book. If ROE > CoE, premium to book is justified

### Additional Model Rows
- **NIM:** Track quarterly and annual
- **Earning Asset Yield:** Interest Income / Average Earning Assets
- **Cost of Funds:** Interest Expense / Average Interest-Bearing Liabilities
- **Provision Rate:** PCL / Average Loans
- **Efficiency Ratio:** Non-Interest Expense / Total Revenue
- **CET1 Ratio:** CET1 Capital / RWA (track quarterly)
- **TBV Per Share:** Tangible Book Value / Diluted Shares
- **ROE and ROA:** Rolling 4-quarter and annual
- **Payout Ratio:** (Dividends + Buybacks) / Net Income
- **Combined Ratio** (insurance): Loss Ratio + Expense Ratio

### Stress Testing Tab
- Model NII sensitivity to ±100bps and ±200bps parallel rate shift
- Credit loss scenarios:
  - Base: 0.4% NCO ratio, 0.3% provision rate
  - Stress: 1.5% NCO ratio, 1.2% provision rate
  - Severe: 3.0%+ NCO ratio, 2.5%+ provision rate
- Capital adequacy under stress: CET1 must remain above regulatory minimum
- Revenue stress: model NIM compression + trading loss + fee income decline simultaneously
- Output: net income, ROE, CET1, TBV per share under each scenario

---

## Phase 8 — Valuation Notes

### Primary Valuation Methods

**1. P/TBV with ROE Justification (most important for banks)**
```
Justified P/TBV = (ROE − g) / (CoE − g)
```
- If ROE = 15%, CoE = 10%, g = 4%: Justified P/TBV = (15% − 4%) / (10% − 4%) = 1.83x
- If ROE = CoE: Justified P/TBV = 1.0x (earns exactly cost of equity, no premium)
- If ROE < CoE: Justified P/TBV < 1.0x (destroys value, deserves discount)
- Typical ranges:
  - High-ROE banks (JPM, USB): 1.5-2.5x TBV
  - Average banks: 1.0-1.5x TBV
  - Low-ROE banks: 0.6-1.0x TBV
  - Distressed / value traps: <0.6x TBV

**P/B ranges by sub-sector:**
- Money center banks: 1.0-2.0x (franchise value, diversification)
- Regional banks: 0.8-1.5x (credit quality dependent)
- Insurance P&C: 1.2-2.5x (underwriting quality dependent)
- Insurance Life: 0.7-1.3x (rate-sensitive, complex liabilities)
- Asset managers: 2.0-5.0x (asset-light, high ROE)

**2. Dividend Discount Model (DDM)**
- Gordon Growth: P₀ = D₁ / (CoE − g)
  - D₁: next year expected dividend per share
  - CoE: cost of equity, typically 9-12% for banks (beta 0.8-1.3)
  - g: sustainable growth = ROE × (1 − Payout Ratio)
- Two-Stage DDM: explicit dividends for 5-10 years, then terminal value
- Include buybacks: Total Return Model = (Dividends + Buybacks) / (CoE − g)
- Useful as primary valuation for stable, mature banks with predictable dividends

**3. P/E (secondary for banks, useful for insurance)**
- Banks: 8-14x (mature, well-capitalized), 6-8x (distressed or low-ROE)
- Insurance P&C: 10-16x (quality underwriters), 8-10x (commodity underwriters)
- Insurance Life: 8-12x (complex, rate-sensitive)
- Investment banks: 8-14x (volatile earnings, discount for trading risk)
- Asset managers: 12-20x (recurring fee income, asset-light)

### Secondary Valuation Methods

**4. Excess Capital Return**
```
Deployable Capital = (Current CET1 − Target CET1) × Risk-Weighted Assets
```
- Adds to valuation: current market cap + PV of excess capital deployment (buybacks at discount to book)
- If stock trades at 0.8x TBV and bank buys back stock, each $1 of buyback creates $0.25 of value

**5. Sum-of-Parts (diversified financial institutions)**
- Value each business line separately using appropriate methodology:
  - Consumer banking: P/E or DDM
  - Investment banking: P/E with volatility discount
  - Wealth management: % of AUM or P/E
  - Insurance subsidiary: P/B with combined ratio adjustment
- Apply conglomerate discount (typically 5-15%) or premium (rare, for best-in-class operators)

### Valuation Cross-Checks
- **Implied ROE:** Back-solve for ROE implied by current P/B. Compare to actual ROE — if implied ROE < actual, stock may be cheap
- **TBV per share growth:** If stock consistently compounds TBV/share at 8-10%, long-term return ≈ TBV growth + dividend yield regardless of P/B multiple
- **Earnings yield vs bond yield:** Bank earnings yield (E/P) should exceed risk-free rate by 400-600bps
- **Peer P/B vs ROE scatter plot:** identify outliers trading cheap or rich relative to ROE justification

### Methods to AVOID for Financial Companies
| Method | Why It Fails |
|--------|-------------|
| EV/EBITDA | Cannot define enterprise value; debt is raw material, not financing |
| Standard DCF (UFCF) | Cannot separate operating from financing cash flows |
| EV/Revenue | Same EV problem; revenue definition differs (NII vs gross interest) |
| EV/EBIT | Interest expense is an operating cost for banks |
| FCF Yield (traditional) | Capex is minimal; value is driven by balance sheet, not cash flow from operations |

---

## Phase 9 — Report Sections

### Required Sections for Financial Companies

1. **NIM Analysis and Rate Sensitivity** (banks) — Current NIM, trend, sensitivity to ±100bps. Deposit beta analysis. Earning asset mix and repricing schedule
2. **Credit Quality Deep-Dive** (banks) — NPL ratio, NCO ratio, reserve coverage, provision trajectory. Vintage analysis of recent originations. Concentration risk by sector and geography
3. **Capital Adequacy** (banks) — CET1 vs regulatory minimum and management target. Stress test results. Excess capital and deployment strategy (dividends, buybacks, growth)
4. **Underwriting Profitability** (insurance) — Combined ratio by line of business. Accident year vs calendar year results. Reserve development history (favorable/adverse trend)
5. **ROE Decomposition** — Break down ROE into NIM contribution, fee income contribution, expense efficiency, credit cost, and leverage. Identify which drivers are improving/deteriorating
6. **Book Value Analysis** — TBV per share growth history (5-10 years). Justified P/TBV based on current ROE vs cost of equity. AOCI impact on TBV (unrealized securities gains/losses)

### Summary Line 3 Format
```
P/B [X.Xx] | P/TBV [X.Xx] | ROE [XX.X%] | NIM [X.XX%] | CET1 [XX.X%] | Efficiency [XX%]
```

### Key Charts
- P/TBV vs ROE scatter plot (company vs peers — identifies relative value)
- NIM trend chart (quarterly, 5-year history)
- Credit quality dashboard: NPL ratio, NCO ratio, reserve coverage (3 panels)
- CET1 ratio vs regulatory minimum and management target (waterfall or bar chart)
- Combined ratio trend with loss/expense ratio decomposition (insurance)
- TBV per share growth chart (most important long-term value chart)
- ROE decomposition waterfall (what drives ROE up or down year-over-year)
- NII sensitivity analysis: NII impact under ±100bps and ±200bps rate scenarios

### Red Flags to Highlight
- ROE consistently below cost of equity (8-10%) — value destroyer, should trade below book
- NPL ratio rising while provision rate is flat or declining — under-reserving
- Reserve coverage (Reserves/NPLs) declining below 100% — insufficient buffer
- CET1 declining toward regulatory minimum — capital constraint, buyback/dividend risk
- Efficiency ratio >65% and not improving — structural cost problem
- Adverse reserve development for 3+ consecutive years (insurance) — under-reserving pattern
- Deposit outflows or rapidly rising cost of deposits — franchise weakness
- AOCI losses >20% of CET1 — unrealized securities losses threaten capital ratios
- Large CRE concentration (>300% of capital) — concentration risk
- Rapid loan growth (>15% YoY) without corresponding reserve build — likely loosening standards
- TBV per share declining — company is destroying book value (dilutive acquisitions, losses, AOCI)
