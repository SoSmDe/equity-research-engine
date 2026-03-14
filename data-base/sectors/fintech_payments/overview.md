# Sector: Fintech & Payments

## Description

The fintech and payments sector encompasses companies that facilitate the movement, storage, and
management of money using technology. This ranges from global payment networks (Visa, Mastercard) and
merchant acquirers/processors (Fiserv, Global Payments) to payment service providers (Adyen, Square),
buy-now-pay-later platforms (Affirm), neobanks (SoFi, Nubank), and embedded finance providers. The
sector benefits from the secular shift from cash to digital payments, e-commerce growth, and the
digitization of financial services globally.

## Business Drivers

- **Cashless Economy Transition**: Global non-cash transaction volumes growing 10-15% annually. Cash
  still represents ~20% of US POS transactions and much higher in emerging markets (50-80%). Each
  percentage point of cash displacement grows the addressable market.
- **E-commerce Growth**: Online transactions carry higher interchange and processing fees than
  card-present. E-commerce penetration is ~22% of US retail (higher in UK, China, Korea) and
  growing. Cross-border e-commerce is particularly high-margin.
- **Cross-Border Payments**: International transactions generate 2-3x the revenue per transaction
  vs domestic. FX conversion, cross-border fees, and multi-currency processing create margin
  uplift. Cross-border volumes are growing faster than domestic.
- **Embedded Finance**: Financial services (payments, lending, insurance) embedded at the point of
  commerce via APIs. Stripe, Adyen, and Marqeta enable platforms to offer financial services
  without becoming regulated entities.
- **Real-Time Payments**: FedNow (US), PIX (Brazil), UPI (India) enable instant bank-to-bank
  transfers. Potential disintermediation of card networks, but networks are adapting with
  push-to-card and real-time settlement solutions.
- **Revenue Stacking**: Modern payment companies layer multiple revenue streams: payments +
  software + lending + data analytics. Square (Block) model: payments to merchants + Cash App
  consumer ecosystem + BNPL (Afterpay).
- **BNPL / Consumer Credit**: Buy-now-pay-later expands the credit envelope for younger consumers
  and drives conversion uplift for merchants (20-30% higher AOV reported). Business model
  sustainability depends on credit performance.

## KPIs

### Total Payment Volume (TPV) / Gross Dollar Volume (GDV)
- **Formula**: TPV = Sum of all payment transaction dollar amounts processed through the platform
- **Why It Matters**: The fundamental scale metric. Revenue is primarily a function of TPV times
  take rate. TPV growth drives revenue growth at the portfolio level.
- **Ranges**:
  - Visa: ~$15T annually (global network)
  - Mastercard: ~$9T annually
  - PayPal: ~$1.5T
  - Adyen: ~$1T
  - Square (Block): ~$200B
  - Growth rate: >15% = strong, 8-15% = good, <8% = maturing

### Take Rate (Net Revenue Yield)
- **Formula**: Take Rate = Net Revenue / Total Payment Volume
- **Why It Matters**: Measures monetization efficiency per dollar processed. Varies dramatically
  by position in the value chain. Compression in take rate is a key bear thesis for processors.
- **Ranges**:
  - Networks (Visa, Mastercard): 0.05-0.15% (lowest touch, highest margin)
  - Processors / Acquirers (Fiserv, GPN): 0.5-1.5%
  - PSPs / Gateways (Adyen, Stripe): 2.0-3.5%
  - Integrated software + payments (Toast, Lightspeed): 1.5-2.5%
  - BNPL (Affirm): 5-8% (includes merchant discount + interest income)
  - Note: Take rate can decline as volume grows (mix shift to enterprise/large merchants)

### Net Revenue Retention (NRR) / Dollar-Based Net Retention
- **Formula**: NRR = (Revenue from existing customers in current period) / (Revenue from same
  customers in prior period)
- **Why It Matters**: Measures ability to grow revenue from existing customer base through
  upselling, cross-selling, and organic volume growth. Critical for B2B payment platforms.
- **Ranges**:
  - Excellent: >120% (Adyen historically, strong land-and-expand)
  - Strong: 110-120%
  - Good: 105-110%
  - Concerning: <105% (churn or pricing pressure offsetting volume growth)

### Gross Margin
- **Formula**: Gross Margin = (Net Revenue - Cost of Revenue) / Net Revenue
  - Note: Many payment companies report "Net Revenue" (after interchange pass-through) as topline.
    Always clarify whether revenue is gross or net of interchange.
- **Why It Matters**: Reflects the value-add above pure payment processing. Higher gross margins
  indicate more proprietary technology, software, or value-added services.
- **Ranges**:
  - Networks (V, MA): >80% (asset-light, pure technology)
  - Processors: 50-65%
  - PSPs / Integrated payments: 40-55%
  - BNPL: 30-50% (credit losses reduce gross margin)
  - Neobanks: 50-70% (depends on lending mix)

### EBITDA Margin (Adjusted)
- **Formula**: Adj. EBITDA Margin = Adjusted EBITDA / Net Revenue
- **Why It Matters**: Profitability metric that captures operating leverage. Mature payment
  companies should show expanding margins as fixed costs are leveraged across growing volumes.
- **Ranges**:
  - Networks: >60% (Visa ~67%, Mastercard ~58%)
  - Mature Processors: 35-50% (Fiserv ~47%, GPN ~40%)
  - Scaled PSPs: 25-40% (Adyen ~50% is exceptional)
  - Growth Fintech: 10-25% (investing in growth)
  - Pre-profit: <10% or negative (early-stage, burning cash for market share)

### Transaction Count Growth
- **Formula**: Transaction Count Growth = (Current Period Transactions / Prior Period) - 1
- **Why It Matters**: Volume-driven metric that is more fundamental than TPV (which can be
  inflated by inflation or ticket size changes). Transaction growth indicates adoption breadth.
- **Ranges**:
  - Strong: >15% (market share gains + secular shift)
  - Good: 8-15% (in-line with industry)
  - Mature: 3-8% (established networks)

### Cross-Border Transaction Percentage
- **Formula**: Cross-Border % = Cross-Border Transaction Volume / Total Transaction Volume
- **Why It Matters**: Cross-border transactions carry 2-3x higher revenue per transaction due
  to FX conversion fees and cross-border surcharges. Higher cross-border mix = higher blended
  take rate and margins.
- **Ranges**:
  - Visa: ~25-30% of transactions (but ~40% of revenue due to premium pricing)
  - Mastercard: ~25-30%
  - Adyen: ~50%+ (strong in cross-border e-commerce)
  - Domestic-focused processors: <10%

### Revenue per Transaction
- **Formula**: Revenue per Transaction = Net Revenue / Total Transactions
- **Why It Matters**: Blended measure of monetization. Tracks pricing trends, mix shifts
  (enterprise vs SMB, domestic vs cross-border), and value-added service attach rates.
- **Ranges**: Varies widely. Networks: $0.03-0.10. PSPs: $0.10-0.50. Integrated: $0.15-0.40.

### Merchant Count / Active Accounts
- **Formula**: Active Merchants = Merchants processing at least one transaction in the period
- **Why It Matters**: Customer base breadth. Growth in active merchants drives volume. Retention
  of merchants validates product-market fit.
- **Ranges**: Platform-specific. Growth >20% = strong land-and-expand motion.

## Revenue Model

- **Transaction Fees (Ad Valorem)**: Percentage of transaction value. Networks charge ~0.05-0.15%
  of volume. Acquirers/PSPs charge 1.5-3.5% to merchants (inclusive of interchange and network
  fees). The merchant discount rate includes: interchange (goes to issuing bank, ~1.5-2.0%),
  network fees (goes to V/MA, ~0.05-0.15%), and acquirer markup (goes to processor, ~0.3-0.8%).
- **Per-Transaction Fees**: Fixed cent-per-transaction charges ($0.05-0.30 per transaction).
  Favors high-ticket transactions. Networks and processors both charge per-transaction fees.
- **Subscription / SaaS Revenue**: Monthly/annual platform fees. Increasingly important for
  integrated payment companies (Toast, Shopify Payments, Square). Provides revenue stability.
- **Float / Net Interest Income**: Income earned on funds held in transit. Significant for PayPal
  and neobanks. Higher interest rates benefit float income materially.
- **Lending Revenue**: Interest income from BNPL, merchant cash advances, consumer loans.
  Higher revenue per user but introduces credit risk. Affirm, Klarna, Square Capital.
- **FX / Cross-Border Fees**: Currency conversion charges (typically 1-3% markup). Premium
  revenue stream. Drives outsize profitability for cross-border specialists.
- **Data & Analytics**: Monetization of transaction data for insights, marketing, fraud
  prevention. Visa and Mastercard sell data analytics products. Growing revenue stream.
- **Value-Added Services**: Fraud prevention, risk management, tokenization, identity
  verification, reporting tools. Increasing share of network revenue (V/MA ~30%+ from VAS).

## Cost Structure

- **Interchange & Network Fees (for Acquirers/PSPs)**: 60-75% of gross merchant discount revenue.
  Pass-through to issuing banks and networks. This is why analysts focus on net revenue.
- **Technology & Development**: 15-25% of net revenue. Platform development, infrastructure,
  security, R&D. Critical for maintaining competitive advantage.
- **Sales & Marketing**: 15-25% of net revenue. Customer acquisition, channel partnerships,
  merchant onboarding. Higher for growth-stage companies.
- **Fraud & Credit Losses**: 0.5-2% of TPV for acquirers (chargebacks, fraud losses). 3-10% of
  loan balances for lending-focused fintechs. BNPL credit losses are a key profitability swing.
- **Compliance & Regulatory**: 3-8% of operating costs. PCI compliance, AML/KYC, licensing,
  money transmission licenses (state-by-state in US).
- **General & Administrative**: 8-15% of net revenue. Corporate overhead, legal, finance.
- **Client Incentives (Networks)**: Visa and Mastercard pay significant incentives to issuers and
  merchants. These reduce net revenue by 20-30% from gross. Incentive growth vs gross revenue
  growth is a key metric.

## Competitive Dynamics

- **Network Duopoly (V/MA)**: Visa and Mastercard control ~90%+ of global card network volume
  outside China (UnionPay) and domestic debit networks. Extraordinary competitive moat through
  network effects (every additional cardholder makes the network more valuable to merchants and
  vice versa). Near-impossible to replicate.
- **Processing Fragmentation**: Thousands of processors, acquirers, and ISOs. Consolidation
  ongoing (Fiserv + First Data, FIS + Worldpay, GPN + TSYS). Scale provides cost advantages.
- **Big Tech Incursion**: Apple Pay (NFC), Google Pay, Amazon Pay leveraging existing user bases
  and device ecosystems. Apple's BNPL (Apple Pay Later), Apple savings account. Threat to
  disintermediate incumbents or become the interface layer.
- **Regional Alternatives**: PIX in Brazil, UPI in India, iDEAL in Netherlands, Alipay/WeChat
  Pay in China. Government-sponsored real-time payment systems (FedNow) could bypass card networks
  for certain use cases.
- **Vertical Software + Payments**: Toast (restaurants), Shopify (e-commerce), Mindbody (fitness)
  embed payments into vertical SaaS. Monetization shifts from pure software to payments + software.
  Creates stickier relationships but lower take rates vs standalone payments.

## Regulatory Environment

- **Interchange Regulation**: Durbin Amendment (US) caps debit interchange for banks >$10B assets
  at ~$0.22 + 0.05% (vs ~$0.44 + 0.05% pre-Durbin). EU Interchange Fee Regulation caps debit
  at 0.20% and credit at 0.30%. Further interchange regulation is a perennial risk.
- **Open Banking (PSD2/PSD3 in EU)**: Mandates banks to share customer data with licensed
  third-party providers via APIs. Enables account-to-account payments that bypass card networks.
  PSD3 proposal would strengthen merchant rights and expand instant payment requirements.
- **CFPB (US)**: Oversight of consumer financial products. BNPL regulatory scrutiny increasing.
  Potential for BNPL to be regulated like credit cards (Reg Z).
- **AML/KYC**: Anti-money laundering and know-your-customer requirements for money transmitters.
  FinCEN in US, FCA in UK. Compliance costs are significant for neobanks and remittance companies.
- **Money Transmission Licensing**: US requires state-by-state licensing for money transmitters.
  Barrier to entry for fintech startups. Some operate under bank charters or partnerships.
- **Data Privacy**: GDPR (EU), CCPA (California) affect how payment data can be used for
  analytics and marketing. Increasing regulatory focus globally.

## Valuation Norms

### Price-to-Earnings (P/E)
- Primary metric for profitable payment companies.
- **Networks (V, MA)**:
  - Cheap: <25x (rare — only during severe market stress)
  - Fair: 28-33x
  - Expensive: >35x
- **Mature Processors (FI, GPN)**:
  - Cheap: <12x
  - Fair: 14-20x
  - Expensive: >22x
- **Growth Fintech**: P/E less relevant when unprofitable. Use EV/Revenue or EV/Gross Profit.

### EV/EBITDA
- **Networks**: 20-30x (premium for asset-light, high margin, high growth visibility)
  - Cheap: <20x, Fair: 22-28x, Expensive: >30x
- **Processors**: 12-20x
  - Cheap: <12x, Fair: 14-18x, Expensive: >20x
- **Growth Fintech**: 15-40x depending on growth rate and margin trajectory

### EV/Revenue (for Growth-Stage)
- Used for unprofitable or early-stage fintechs.
- High-growth (>30% revenue growth): 8-15x
- Moderate-growth (15-30%): 4-8x
- Decelerating growth (<15%): 2-5x
- **Cheap**: <2x revenue (likely profitable or approaching profitability)
- **Expensive**: >15x revenue (requires exceptional growth + large TAM)

### EV/Gross Profit
- Increasingly used to normalize for different business models (net vs gross revenue reporting).
- Growth fintech: 10-25x gross profit
- Scaled fintech: 8-15x gross profit

### Rule of 40 (for Growth Fintech)
- **Formula**: Revenue Growth % + EBITDA Margin %
- **Why It Matters**: Balances growth and profitability. Companies above 40 are considered
  high-quality growth companies.
- **Ranges**: >50 = exceptional, 40-50 = good, 30-40 = acceptable, <30 = concerning

## Cyclicality

- **Low Overall Cyclicality**: Payments are a proxy for consumer spending, which is relatively
  stable. Even in recessions, consumers shift spending from discretionary to staples rather than
  stopping spending entirely. Transaction volumes may slow but rarely decline.
- **Cross-Border More Cyclical**: International travel and trade volumes are more sensitive to
  economic cycles. COVID demonstrated this: cross-border volumes dropped 40%+ before recovering.
- **Lending-Focused Fintechs Are Cyclical**: Credit losses increase in downturns. BNPL default
  rates are sensitive to unemployment. Neobank loan portfolios face typical credit cycle dynamics.
- **E-commerce Growth Moderately Cyclical**: Online spending can pull back in severe downturns
  but has shown secular growth through multiple cycles.
- **Enterprise vs SMB**: Enterprise payment volumes are more stable. SMB volumes are more
  cyclical (small business failure rates increase in recessions).

## Key Risks

- **Interchange Regulation**: Further caps on interchange fees (Durbin expansion to credit cards,
  or routing mandates) would reduce revenue for issuers and potentially networks. The Credit Card
  Competition Act (US) could require dual routing for credit cards.
- **Disintermediation by Real-Time Rails**: FedNow, PIX, UPI enable instant bank-to-bank payments
  that bypass card networks. If merchants adopt A2A payments widely, card network volumes could
  be displaced. India's UPI has shown this can happen at scale.
- **Stablecoin / Crypto Competition**: USDC, USDT, and potential bank-issued stablecoins could
  enable low-cost payments outside traditional rails. Regulatory clarity could accelerate adoption.
- **Big Tech**: Apple Pay, Google Pay, Amazon's payment ecosystem. If Big Tech captures the
  customer interface, traditional processors become commoditized infrastructure.
- **Credit Risk (Lenders)**: BNPL and neobank lending portfolios face credit deterioration risk.
  Affirm, Klarna, and SoFi must manage underwriting through cycles. Late-cycle originations
  historically perform poorly.
- **Regulatory Burden**: Increasing compliance costs for AML/KYC, licensing, data privacy.
  Multiple jurisdictions create operational complexity for global players.
- **Take Rate Compression**: Competition and merchant leverage drive down pricing over time.
  Mix shift to larger merchants reduces blended take rate. Must offset with volume growth and
  value-added services.

## Sub-sectors

- **Payment Networks**: Visa (V), Mastercard (MA). Global card networks connecting issuers and
  acquirers. Asset-light, high-margin, strong moats. Beneficiaries of cash-to-digital transition.
  American Express (AXP) operates a closed-loop network (issuer + network + acquirer).
- **Processors / Acquirers**: Fiserv (FI), Global Payments (GPN), FIS. Provide the technology
  infrastructure for processing transactions. Consolidation-driven, moderate growth, cost synergies.
- **PSPs / Gateways**: Adyen (ADYEN.AS), Stripe (private), PayPal/Braintree (PYPL), Block/Square
  (XYZ). Provide integrated payment acceptance for merchants. Higher take rates, technology-driven
  differentiation, strong in e-commerce.
- **BNPL**: Affirm (AFRM), Klarna (private), Afterpay (owned by Block). Point-of-sale consumer
  credit. Revenue from merchant discounts and consumer interest. Credit risk is the key variable.
- **Neobanks**: SoFi (SOFI), Nubank (NU), Revolut (private), Chime (private). Digital-first
  banking with lower cost structures. Revenue from interchange, lending, and subscriptions.
  Challenge is building sustainable profitability and deposit franchises.
- **Integrated Software + Payments**: Toast (TOST), Shopify (SHOP), Lightspeed (LSPD). Vertical
  SaaS platforms that monetize embedded payments. Higher customer switching costs, lower take rates.
- **Remittance / Cross-Border**: Wise (WISE.L), Remitly (RELY). International money transfer.
  Disrupting traditional players (Western Union, MoneyGram) with lower fees and better FX rates.
- **Crypto Infrastructure**: Coinbase (COIN). Cryptocurrency exchange and custody. Revenue
  highly dependent on crypto trading volumes and prices. Regulatory uncertainty is significant.
