# Company Type: subscription_media

## Description

Companies that generate revenue primarily from recurring subscriber payments for content access — video streaming, music streaming, digital news, podcasting, and gaming subscription services. Valued on subscriber economics (ARPU, churn, LTV) and content investment efficiency. The core analytical tension is between subscriber growth (requiring heavy content investment) and profitability (requiring content cost discipline). Content is both the primary cost and the primary competitive moat.

**Archetypes:** Netflix (NFLX), Spotify (SPOT), Disney+ (DIS streaming), Warner Bros Discovery Max (WBD), YouTube Premium (GOOG), New York Times Digital (NYT), Paramount+ (PARA), Peacock (CMCSA), Roblox (RBLX subscription), Apple TV+ (AAPL).

**Key characteristics:**
- Revenue driven by subscriber count x ARPU
- High content costs (40-70% of revenue for video, 65-75% for music licensing)
- Content is both capex (original production) and opex (licensing), creating FCF-to-NI disconnects
- High fixed cost structure: content investment is largely fixed regardless of subscriber count, creating massive operating leverage once subscriber base reaches critical mass
- Churn is the existential metric: every subscriber lost must be replaced through marketing spend
- Multi-tier pricing (ad-supported, standard, premium) is becoming industry standard
- Winner-take-most does NOT apply: consumers subscribe to multiple services (average US household has 4+ streaming subscriptions)
- Geographic expansion at dramatically different economics (US ARPU >> International ARPU)
- Content library is a depreciating asset: older content loses relevance, requiring continuous reinvestment

**Sub-types:**
- **Video streaming** (NFLX, DIS+, Max): high content spend, original + licensed, ad-tier growing. Content amortized over 1-4 years.
- **Music streaming** (SPOT): licensing-cost driven (65-75% of revenue to labels), lower gross margin, growing through podcasts and audiobooks.
- **Digital news/publishing** (NYT, WSJ): editorial content, lower production cost per subscriber, higher gross margin, strong retention.
- **Gaming subscription** (Xbox Game Pass, PlayStation Plus): game library access, developer revenue share.

---

## Key Metrics — Formulas, Ranges, and Interpretation

### Subscriber Metrics

**Total Subscribers (Paying + Trial + Ad-Supported)**
- Formula: Count of unique subscriptions at period end, broken out by tier.
- Why it matters: The primary growth metric. Subscriber growth drives revenue growth and signals market demand for the content offering. Distinguish: paying subscribers (full ARPU), trial subscribers (converting or churning), and ad-supported tier (lower ARPU but incremental).
- Note: Some services count by household/membership (NFLX) while others count by individual user. Clarify the definition. NFLX's password-sharing crackdown shifted the metric significantly.

**Paid Subscriber Net Adds**
- Formula: `Ending Paid Subscribers - Beginning Paid Subscribers`
- Why it matters: The single most closely watched growth metric for streaming companies. Positive net adds = growing. Negative net adds = subscriber base shrinking, triggering sharp valuation re-rating.
- Ranges: Context-dependent by scale. For NFLX at ~280M subs, +5M quarterly = solid. For a newer service at ~50M, +3M = healthy. Any quarter of negative net adds for a scaled platform is a significant negative signal.
- Seasonality: Q4 (holiday content releases) and Q1 (New Year sign-ups) typically strongest. Q2/Q3 weaker unless blockbuster content launches drive sign-ups.

**ARPU (Average Revenue Per User)**
- Formula: `Subscription Revenue / Average Subscribers in Period`
- Where: Average Subscribers = (Beginning + Ending) / 2
- Why it matters: Revenue per subscriber reflects pricing power, tier mix, and geographic mix. ARPU growth can drive revenue even when subscriber growth slows.
- Ranges by vertical:
  - Video streaming: US $10-17/month (NFLX standard ~$15.49, DIS+ ~$8-14, Max ~$10-16). International: $5-10/month (lower purchasing power, competitive pricing).
  - Music streaming: $5-7/month blended (SPOT ~$5.60 including family plans. Individual plan $11/month but family/duo/student plans dilute).
  - Digital news: $10-25/month (NYT ~$12-17/month, WSJ ~$10-40/month depending on plan).
- Trend: Rising ARPU from price increases (NFLX raises prices every 1-2 years), tier up-selling (ad-free to premium), and shrinking free/discounted bundles is positive. Declining ARPU from geographic mix shift (more lower-ARPU international subs) or promotional pricing is a caution.

**ARM (Average Revenue per Membership)**
- Formula: `Total Revenue / Average Memberships` (for household-based services)
- Why it matters: For services like NFLX that count memberships (not individual users), ARM is the correct per-unit revenue metric. ARM > ARPU because each membership may include multiple profiles/users.

### Churn and Retention Metrics

**Monthly Churn Rate**
- Formula: `Cancellations in Month / Subscribers at Start of Month x 100`
- Why it matters: Churn is the most important efficiency metric. Low churn = content is retaining subscribers. High churn = subscribers are signing up for specific content and then cancelling ("churn and return" behavior).
- Ranges: <3% monthly = strong retention (NFLX in mature markets, NYT). 3-5% monthly = average (most video streamers). 5-7% = elevated, content not retaining. >7% = red flag, product-market fit issue.
- Annual equivalent: 3% monthly churn = ~31% annual churn. 5% monthly = ~46% annual.

**Annual Churn Rate**
- Formula: `1 - (1 - Monthly Churn Rate)^12` or directly `Annual Cancellations / Average Annual Subscribers`
- Ranges: <25% = strong (NYT, NFLX mature markets). 25-40% = average for streaming. 40-50% = elevated. >50% = most subscribers leave within a year, heavy acquisition spend required to maintain base.

**Subscriber Lifetime**
- Formula: `1 / Monthly Churn Rate` (in months) or `1 / Annual Churn Rate` (in years)
- Why it matters: Expected duration of a subscription. Directly multiplied by ARPU and margin to compute LTV.
- Ranges: 33 months (3% monthly churn) = strong. 20 months (5% churn) = average. 14 months (7% churn) = short, questions content stickiness.

**Churn-and-Return Rate**
- Formula: `Subscribers who cancelled and re-subscribed within 12 months / Total Cancellations x 100`
- Why it matters: Streaming exhibits significant churn-and-return behavior: subscribers cancel after watching desired content, then return for new releases. This reduces effective churn but increases SAC and makes subscriber metrics volatile.
- Ranges: 20-40% of churned subscribers return within 12 months for video streaming. Lower for music and news (more habitual, less event-driven).

### LTV and Acquisition Economics

**Subscriber Lifetime Value (LTV)**
- Formula: `ARPU x Gross Margin x Subscriber Lifetime`
- Or: `ARPU x Gross Margin / Monthly Churn Rate`
- Why it matters: Total gross profit generated by a subscriber over their lifetime. Core input to LTV/SAC analysis.
- Ranges: Video streaming: $150-500 (varies by region and churn). Music: $50-150 (lower ARPU, higher churn). News: $300-1000+ (high ARPU, low churn, very long lifetimes).

**Subscriber Acquisition Cost (SAC)**
- Formula: `(Marketing Expense + Free Trial Costs + Bundle Subsidies) / Gross New Subscribers Added`
- Why it matters: Cost of each new subscriber. Includes marketing spend, promotional pricing (first month free or discounted), and implicit cost of bundling (DIS+ in Disney bundle, AAPL TV+ free with device purchase).
- Ranges: Video streaming: $50-150 per new subscriber (includes marketing amortized). Music: $5-30 per new subscriber (lower due to freemium conversion). News: $30-80 per new subscriber.
- Note: SAC for "winback" subscribers (churn-and-return) is typically 30-50% of new subscriber SAC.

**LTV/SAC Ratio**
- Formula: `LTV / SAC`
- Why it matters: Determines if subscriber acquisition is economically rational. Must be >1x to avoid destroying value.
- Ranges: >5x = very efficient acquisition. 3-5x = healthy. 2-3x = acceptable for growing platforms. 1-2x = tight, unit economics barely work. <1x = losing money on every subscriber, unsustainable.

### Content Economics

**Content Spend as % of Revenue**
- Formula: `Total Content Spending (cash basis) / Revenue x 100`
- Why it matters: The defining cost structure metric for subscription media. Content is both the product and the primary cost. This ratio determines long-term margin potential.
- Ranges: Video streaming: 45-65% (NFLX ~50% at maturity, DIS+ ~60-70% while building library). Music streaming: 65-75% (fixed by label licensing agreements). Digital news: 25-40% (editorial staff costs). Gaming subscription: 40-60% (developer revenue share + original game investment).
- Trend: Should decline modestly as subscriber scale grows faster than content spend. If content spend as % of revenue is rising, the company is in an investment/content arms race.

**Content Amortization vs Cash Content Spend**
- Formula: Compare `Content Amortization Expense (P&L)` to `Cash Spend on Content (Cash Flow Statement)`
- Why it matters: Streaming companies capitalize content production costs and amortize them over the useful life (typically 1-4 years). If cash spend >> amortization, the company is investing heavily and GAAP Net Income overstates true profitability. If cash spend << amortization (rare, mature library), NI understates profitability.
- Key insight: FCF is often LOWER than Net Income because content cash spend exceeds amortization during the investment phase. This reverses at maturity when the library is established and content spend stabilizes.
- Red flag: Cash content spend growing faster than revenue = content arms race with no end in sight.

**Content Library Value (On-Balance Sheet)**
- Formula: `Capitalized Content Assets (net of amortization)` from balance sheet
- Why it matters: Represents the company's content investment that has not yet been amortized. Large and growing content asset = ongoing investment. Declining content asset = company is harvesting the library (may indicate underinvestment).

**Content Obligations (Off-Balance Sheet)**
- Formula: Minimum guarantee payments on licensed content + committed production spend, disclosed in notes to financial statements
- Why it matters: These are contractual cash commitments not on the balance sheet. Can be very large ($10B+ for major streamers). Must be considered in enterprise value and liquidity analysis.
- Add content obligations to net debt for adjusted EV calculations, or at minimum flag as a significant commitment.

**Content Efficiency (Hours per Dollar)**
- Formula: `Total Subscriber Viewing Hours / Content Spend`
- Why it matters: Proxy for content ROI. More hours per dollar spent = content is resonating. Declining efficiency = content quality or relevance is falling, or the company is overpaying for content.
- Alternative: `Subscriber Hours Viewed per Title` for per-title efficiency.

### Profitability Metrics

**Gross Margin (After Content Cost)**
- Formula: `(Revenue - Content Amortization - Streaming Delivery Costs) / Revenue x 100`
- Why it matters: Shows margin after the primary cost (content). The ceiling for operating margin.
- Ranges: Video streaming: 38-55% (NFLX ~45%, improving). Music streaming: 25-30% (SPOT ~28%, constrained by label deals). Digital news: 55-70% (lower content cost intensity).

**EBITDA Margin**
- Formula: `EBITDA / Revenue x 100`
- Why it matters: Operating profitability before content amortization nuances. For subscription media, EBITDA captures the business economics after content spending but before capital structure.
- Ranges: Mature video streaming: 20-30% (NFLX target ~28-30%). Music streaming: 10-15% (SPOT ~12% target). Digital news: 20-35% (NYT ~28-30%). Early-stage streamers: -10% to +10%.

**FCF Margin vs Net Income Margin**
- Formula: Compare `FCF / Revenue` to `Net Income / Revenue`
- Why it matters: The FCF-to-NI gap is the defining financial characteristic of subscription media. During content investment phases, FCF < NI because cash content spend exceeds amortization. FCF is the more accurate measure of real profitability.
- Typical gap: 5-15 pp (NI margin exceeds FCF margin during investment phase). As content library matures and cash spend stabilizes, the gap narrows and eventually reverses.
- Red flag: NI positive but FCF negative = content capitalization is masking true cash burn.

**Regional Contribution Margin**
- Formula: `(Regional Revenue - Regional Content Cost - Regional Marketing) / Regional Revenue x 100`
- Why it matters: US/Canada economics are dramatically different from international. US ARPU may be $15+ while APAC ARPU may be $4-5. Content cost is often global (same show streams everywhere), so international margins are thinner.
- Ranges: US/Canada: 30-50% contribution margin. Europe: 15-30%. APAC/LatAm: 5-20%.

### Ad-Supported Tier Metrics

**Ad-Tier ARPU (Blended: Subscription + Advertising)**
- Formula: `(Ad-Tier Subscription Revenue + Advertising Revenue from Ad-Tier) / Average Ad-Tier Subscribers`
- Why it matters: Ad-supported tiers often generate HIGHER total ARPU than the equivalent ad-free tier because ad revenue supplements the lower subscription fee. This is the key economic insight of the ad-tier model.
- Ranges: Video streaming ad-tier blended ARPU: $10-15/month (subscription $5-8 + ads $4-8). Ad-free equivalent: $12-17/month. If blended ad-tier ARPU > ad-free ARPU, the ad tier is accretive.

**CPM (Cost per Mille / Cost per 1000 Ad Impressions)**
- Formula: `Advertising Revenue / (Total Ad Impressions / 1000)`
- Why it matters: Measures the value of each ad impression. Premium video streaming commands premium CPMs because of brand-safe environment, engaged audience, and limited ad load.
- Ranges: Premium video streaming: $25-45 CPM. Music streaming: $10-20 CPM. YouTube: $8-15 CPM. Linear TV: $15-30 CPM (for comparison).

**Ad Load (Minutes per Hour)**
- Formula: `Total Ad Minutes / Total Content Hours Viewed`
- Why it matters: Balance between monetization and user experience. Too many ads = subscriber frustration and churn to ad-free tier (good for revenue) or to competitors (bad). Too few ads = under-monetized.
- Ranges: Streaming ad tier: 4-5 minutes per hour (NFLX, DIS+, Max). Linear TV: 15-18 minutes per hour. Lower ad load is a competitive advantage for streaming.

---

## Phase 2 — Additional Data to Collect

### Subscriber Data
- Total subscribers by tier (ad-supported, standard, premium) and by region — quarterly, trailing 8 quarters
- Paid subscriber net adds — quarterly, trailing 8 quarters
- ARPU by region — quarterly, trailing 8 quarters
- Churn rate (if disclosed, often not disclosed by public companies — estimate from net adds and gross adds if available)
- Trial-to-paid conversion rate (if disclosed)
- Bundled subscribers as % of total (e.g., DIS+ in Disney bundle, AAPL TV+ with devices): these have lower effective ARPU and higher churn when bundle ends

### Content Data
- Content spend (cash basis) — annual, trailing 5 years
- Content amortization expense — annual, trailing 5 years
- Capitalized content assets (balance sheet) — quarterly, trailing 8 quarters
- Content obligations (off-balance sheet) — annual, from 10-K notes
- Original vs licensed content split (if disclosed): production spend vs licensing spend
- Number of original titles released (annual, trailing 5 years)
- Content library size: total hours/titles available by region

### Engagement Data
- Total streaming hours / viewing hours (quarterly, if disclosed)
- Average viewing hours per subscriber per day/month
- Content completion rates (if disclosed)
- Most-watched titles metrics (viewership rankings)
- Share of viewing time vs competitors (Nielsen or third-party data for video)

### Advertising Data (if ad-supported tier exists)
- Advertising revenue — quarterly, trailing 8 quarters
- Ad-tier subscriber count — quarterly
- Ad-tier ARPU (subscription + ad revenue blended)
- CPM rates (if disclosed)
- Ad load (minutes per hour of content)
- Ad tier as % of total subscribers and % of total revenue

### Competitive and Market Data
- Total addressable households/users by region
- Streaming market penetration: % of addressable market already subscribing
- Average subscriptions per household (bundling behavior)
- Competitor subscriber counts, ARPU, content spend (for relative positioning)
- Content spend league table: rank company vs competitors

---

## Phase 5 — Additional Analysis

### Subscriber Cohort Analysis
- Track each quarterly subscriber cohort: retention at 3, 6, 12, 24 months post-acquisition
- Are newer cohorts retaining as well as older cohorts? Declining retention in newer cohorts = content quality not sustaining or market is reaching less engaged segments.
- Segment cohort retention by acquisition channel: organic (strong retention) vs promotional (weaker retention) vs bundle (churn risk at bundle renewal)

### Content ROI Analysis
- Compare content spend growth to subscriber growth: if content spend growing faster than subscribers, content efficiency is declining.
- Estimate content cost per net new subscriber: `Incremental Content Spend / Net New Subscribers`. Rising cost per sub = diminishing returns on content investment.
- Original content hit rate: % of original titles that become top-viewed. Low hit rate with high spend = poor content selection.
- Licensed vs original efficiency: calculate cost per viewing hour for original vs licensed content. Licensed content often delivers more hours per dollar but is not exclusive.

### ARPU Growth Drivers
- Decompose ARPU growth: price increases vs tier mix shift (more premium, fewer basic) vs advertising contribution vs geographic mix
- Price elasticity assessment: when price was last raised, what was the churn impact? If churn spike was <1% above normal and normalized within 2 months, pricing power is strong.
- Regional ARPU trajectory: model US ARPU growing 3-5% annually (price increases), international ARPU growing 5-10% (maturation + price increases from low base).

### FCF vs NI Reconciliation
- Build explicit bridge: Net Income + Amortization of Content - Cash Content Spend + Working Capital + D&A of Other Assets - CapEx = FCF
- Track the gap: Cash Content Spend minus Content Amortization. If this gap is positive and widening, FCF significantly lags NI.
- Forecast when gap closes: as content library matures and cash spend stabilizes, the gap narrows. This inflection point is a major positive catalyst.

### Ad-Tier Economics Assessment (if applicable)
- Is the ad tier ARPU-accretive? Compare blended ad-tier ARPU (subscription + ads) to standard ad-free ARPU.
- Cannibalization: are ad-tier subscribers net new, or are they downgrading from ad-free? If >30% are downgrades, the ad tier is dilutive to ARPU in aggregate.
- Ad revenue growth trajectory: model CPM improvement (5-10% annually as targeting improves and ad inventory sells out) and ad-tier subscriber growth.

### Competitive Positioning
- Content library comparison: total hours/titles, original content slate, exclusive content
- Pricing comparison: price per hour of content consumed vs competitors
- Bundling strategy: is the company part of a compelling bundle (Disney: DIS+ / Hulu / ESPN+)? Bundles reduce churn but lower effective ARPU.
- International competitiveness: local content investment, local partnerships, local pricing

---

## Phase 6 — Assumption Overrides

### Subscriber Growth Assumptions
- Model separately by region: US/Canada (large, mature, slowing), Europe (growing, moderate ARPU), APAC (fast growth, low ARPU), LatAm (moderate growth, low ARPU), Rest of World.
- US/Canada: subscriber growth 2-5% annually for scaled platforms. Price-driven ARPU growth 3-5% per year. Net adds may be flat or modest.
- International: subscriber growth 8-15% for expanding platforms. ARPU growth 5-10% from maturation and price increases.
- Churn assumptions: hold monthly churn flat at trailing average unless specific catalyst (price increase → temporary churn spike, hit content → temporary churn reduction). Model churn improving 10-30 bps per year if content library depth increases.
- Ad-tier growth: model ad-tier as growing faster than ad-free (consumer preference for lower price). Ad-tier may reach 30-50% of total subscribers within 3-5 years of launch.

### Revenue Growth
- Revenue = Subscribers x ARPU
- Additional: Advertising revenue (for ad-tier) modeled separately as ad-tier subs x (ad ARPU - subscription component) or ad impressions x CPM
- Other revenue: licensing (selling content to third parties), merchandise, live events — model as small % growing slowly
- Year 1-2: use recent trajectory adjusted for announced price changes
- Year 3-5: decelerate subscriber growth, rely more on ARPU growth
- Terminal: 5-8% revenue growth (secular cord-cutting tailwind supports above-GDP growth for streaming)

### Content Spend Assumptions
- Model content spend as % of revenue, declining over time as scale improves leverage
- Video streaming: from 55-65% (investment phase) declining to 45-55% (mature). NFLX at ~50% and stable.
- Music streaming: 65-75%, largely fixed by label licensing agreements. Limited room for improvement without renegotiation.
- Digital news: 25-35%, relatively stable.
- Distinguish cash content spend from content amortization. Cash spend matters for FCF; amortization matters for NI.
- Original vs licensed mix: model original content increasing as % of total (more control, exclusivity) but at higher upfront cost.

### Margin Assumptions
- Gross margin: improving 100-200 bps per year as content spend as % of revenue declines
- S&M: declining 100-200 bps per year as brand awareness reduces acquisition cost and organic growth increases
- R&D/Technology: stable at 7-12% of revenue (product development, streaming infrastructure, recommendation algorithms)
- G&A: declining 50-100 bps per year (operating leverage)
- EBITDA margin: trajectory from 15% early maturity to 25-32% at full maturity
- FCF margin: lower than EBITDA margin during investment phase (content capitalization), converging at maturity

### Capital Expenditure
- Traditional CapEx (non-content): 2-5% of revenue (data centers, offices, technology infrastructure)
- Content CapEx (capitalized content production): this is the dominant "investment" line. Model separately from operating content costs.
- Total investment (traditional CapEx + content cash spend): 50-70% of revenue during investment phase, declining to 45-55% at maturity.

### Tax Rate
- May have NOLs from early loss years. Model 0% ETR until exhausted.
- International structure: content companies often have favorable IP structures. Long-term ETR: 15-22%.

---

## Phase 7 — Model Overrides

### Income Statement Structure
- **Revenue**: Subscription revenue (subs x ARPU, by region and tier) + Advertising revenue (ad-tier subs x ad ARPU or impressions x CPM) + Other revenue (licensing, merchandise)
- **Cost of revenue / Content cost**: Content amortization (from capitalized content) + Licensed content expense + Streaming delivery costs (CDN, bandwidth). Model as % of revenue, declining.
- **Gross profit**: Revenue - Cost of revenue. Track gross margin by segment if disclosed.
- **S&M**: Subscriber acquisition, brand marketing, promotional spend. Model as % of revenue, declining.
- **Technology & Development / R&D**: Product, platform, recommendation engine. Model as % of revenue, stable.
- **G&A**: Corporate overhead. Model as % of revenue, declining.
- **D&A (non-content)**: From PP&E and non-content intangibles.
- **SBC**: Explicit line item. Streaming companies typically 3-8% of revenue.
- **Interest**: From any debt. Many streamers took on debt to fund content investment (NFLX historically).
- **Tax**: Per ETR assumptions.

### Balance Sheet Structure
- **Content assets (net)**: The dominant asset. Beginning balance + cash content spend - content amortization = ending balance. Break into original production and licensed content if disclosed.
- **PP&E**: data centers, production facilities, offices.
- **Goodwill & intangibles**: from acquisitions (studios, production companies, IP catalogs).
- **Debt**: may be significant (NFLX historically funded content with debt before reaching FCF positive).
- **Content obligations**: disclosed in notes, not on balance sheet. Add to adjusted EV or flag separately.
- **Deferred revenue**: from prepaid annual subscriptions.
- **Equity**: may have accumulated deficit from years of investment.

### Cash Flow Statement Structure
- **Operating**: Net Income + Content amortization (large non-cash add-back) + SBC + D&A (other) + Working capital changes - Additions to content assets (large cash use, sometimes classified under investing)
- **Critical note**: The classification of content spend varies. Some companies include content cash spend in operating activities (as COGS cash), others capitalize and include in investing. STANDARDIZE the treatment for comparability. Always calculate FCF as: Operating CF + Investing CF excluding acquisitions, or Operating CF - CapEx - Content Cash Spend (if not already in operating).
- **Investing**: CapEx (non-content) + Content cash spend (if capitalized) + Acquisitions
- **Financing**: Debt issuance/repayment + Equity proceeds + Dividends/buybacks (rare for sub media)

### Comparable Companies Analysis
- **Primary multiples:**
  - EV/Subscriber: `Enterprise Value / Total Paying Subscribers`. Video streaming: $400-1200 per sub (NFLX ~$800-1000). Music: $50-200 per sub. News: $800-2500 per sub (lower volume, higher value).
  - EV/Revenue (NTM): Video streaming: 4-10x (NFLX ~7-9x). Music: 2-5x (lower margins). News: 5-10x (higher margins, lower churn).
  - P/E (NTM): For profitable subscription media: 20-40x. Only applicable once consistently profitable.
- **Secondary multiples:**
  - EV/EBITDA (NTM): 15-30x for profitable streamers. Only meaningful once EBITDA is stable.
  - EV/Gross Profit (NTM): 8-20x. Adjusts for content cost differences.
  - EV/FCF: 25-50x in early profitability. Use cautiously due to content capitalization distortions.
- **Avoid:**
  - P/E on negative or distorted earnings (content amortization timing)
  - EV/EBITDA when EBITDA is negative or in early positive territory
  - Comparing EV/Subscriber across sub-types without adjusting for ARPU and margin differences (a news subscriber at $15/month ARPU is worth more than a music subscriber at $5/month)
  - Ignoring content obligations in EV calculation

### DCF Model — Subscription Media Adjustments
- **Projection period:** 7-10 years (content investment requires long payoff period)
- **UFCF calculation:** Use FCF including content cash spend (not just traditional CapEx). FCF = Operating CF - CapEx - Net Content Cash Spend.
- **Revenue build:** Subscribers x ARPU + Advertising Revenue + Other
- **Key input:** Content spend trajectory (% of revenue declining from 55-65% to 45-55%)
- **WACC:** 8-12% depending on leverage and profitability
  - Beta: 1.0-1.5 (subscription businesses have moderate beta due to recurring revenue)
  - Cost of equity: 9-13%
  - Cost of debt: 4-7% (varies by leverage)
- **Terminal growth:** 3-5% (secular shift from linear to streaming supports above-GDP growth)
- **Terminal margin:** EBITDA 25-32%, FCF margin 15-25% (content spend never goes to zero)
- **Terminal value:** 65-80% of total DCF (back-loaded cash flows during content investment phase)
- **Sensitivity:** WACC x Terminal Content Spend % of Revenue (the most impactful swing factor)

### Additional Model Rows (Below Net Income)
- Total Subscribers (by region, by tier)
- Net Subscriber Adds (quarterly/annual)
- ARPU (by region, by tier)
- ARPU Growth Rate
- Churn Rate (monthly/annual, modeled or estimated)
- Subscriber Lifetime (implied)
- LTV per Subscriber
- SAC per Subscriber (estimated from marketing / gross adds)
- LTV/SAC
- Content Spend (cash basis)
- Content Amortization
- Cash-Amortization Gap: Content Cash Spend - Content Amortization (positive = NI overstates FCF)
- Content Spend as % of Revenue
- Gross Margin (after content amortization)
- EBITDA Margin
- FCF Margin
- FCF per Subscriber: FCF / Average Subscribers
- Ad-Tier Subscribers (if applicable)
- Advertising Revenue (if applicable)
- Blended Ad-Tier ARPU (subscription + ad)
- Content Obligations (off-balance sheet)
- Net Debt / EBITDA

---

## Phase 8 — Valuation Notes

### Primary Valuation: EV/Subscriber + DCF Blend
- **EV/Subscriber:** Apply peer median EV/Subscriber to projected subscriber base.
- Adjust for: ARPU differential (higher ARPU = higher EV/sub warranted), churn differential (lower churn = higher EV/sub), content cost efficiency, ad-tier revenue uplift.
- Premium/discount framework:
  - +20-30% premium: lowest churn, highest ARPU, ad-tier accretive, content efficiency improving
  - Peer median: average churn, average ARPU, standard content investment
  - -10-20% discount: above-average churn, below-average ARPU, heavy content spend with unclear ROI
- Weight: 30-40% of blended valuation

### Secondary Valuation: DCF
- DCF as described in Phase 7
- Weight: 30-40% of blended valuation
- Key sanity checks: implied terminal subscriber count vs addressable market, implied terminal ARPU vs willingness to pay, implied terminal content spend vs competitive necessity

### Cross-Check: EV/Revenue and P/E (for mature services)
- EV/Revenue: 4-10x for video, 2-5x for music, 5-10x for news
- P/E: 20-40x for mature, profitable subscription media
- Weight: 10-20% (cross-check, not primary)

### Cross-Check: Sum-of-Parts (for diversified media companies)
- For companies where streaming is one segment (DIS, CMCSA, WBD): value streaming separately from legacy media, parks, etc.
- Streaming segment valued on EV/Subscriber or EV/Revenue. Legacy segments valued on EV/EBITDA.
- Important for DIS (DIS+ / Hulu / ESPN+ valued separately from Parks, Linear, Studios)

### Avoid
- P/E on earnings distorted by content amortization timing
- EV/EBITDA when EBITDA is negative or early-stage
- Ignoring content obligations in enterprise value
- Valuing all subscribers equally regardless of ARPU and margin differences by region
- Using FCF multiples without understanding the content cash spend vs amortization gap

### Blended Target Price
- EV/Subscriber (30-40%) + DCF (30-40%) + Revenue/Earnings cross-check (10-20%)
- Show range: bear case (subscriber growth stalls, churn rises, content spend escalates) to bull case (sustained net adds, ARPU growth from pricing + ads, content leverage)
- Key swing factors: subscriber growth trajectory, content spend discipline, ad-tier economics, price increase cadence

### Rating Framework
- Strong Buy: >25% upside with accelerating net adds, improving content efficiency, ad-tier inflection
- Buy: 10-25% upside with stable subscriber trends and margin expansion
- Hold: -10% to +10% with balanced risk/reward
- Sell: >10% downside or negative net adds, rising churn, content spend escalation without subscriber response
- Strong Sell: >25% downside with structural subscriber decline and no path to content cost rationalization

---

## Phase 9 — Report Sections

### Required Sections
1. **Investment Thesis** (1 paragraph): subscriber growth outlook, content strategy assessment, ARPU trajectory, competitive positioning, path to FCF
2. **Company Overview**: service description, content strategy (original vs licensed), pricing tiers, geographic footprint, competitive landscape
3. **Subscriber Dashboard**: total subs by region/tier, net adds trend, ARPU trend, churn analysis, LTV/SAC assessment
4. **Content Economics**: content spend analysis, original vs licensed, content efficiency metrics, content obligation schedule, comparison to peers
5. **Profitability Analysis**: gross margin (after content), EBITDA margin, FCF margin, FCF vs NI gap analysis, regional profitability
6. **Ad-Tier Assessment** (if applicable): ad-tier subscriber growth, CPM trends, ad-tier ARPU vs ad-free, cannibalization analysis
7. **Valuation**: EV/Subscriber, DCF, revenue multiples, SOTP (for diversified), sensitivity analysis
8. **Risk Factors**: 3-5 key risks — content cost escalation, churn acceleration, competitive intensity, ARPU pressure from regional mix, regulatory (content regulation, data privacy)
9. **Catalysts**: 2-3 upside (hit content driving net adds, price increase with low churn impact, ad-tier monetization inflection, international ARPU improvement) and 2-3 downside (subscriber saturation, content miss, competitor aggressive pricing/bundling)

### Required Charts
1. **Subscriber Growth & ARPU Trend**: dual-axis chart with total subscribers (bar, left axis) and ARPU (line, right axis) over 8 quarters + 5 years projected
2. **Content Spend vs Subscriber Growth**: dual-axis with content spend (bar, left) and net subscriber adds (line, right). Efficiency = net adds per content dollar.
3. **FCF vs Net Income Bridge**: waterfall from Net Income → Content Amortization → Content Cash Spend → Working Capital → Other → FCF. Highlights the gap.
4. **Churn Analysis**: line chart of monthly or quarterly churn rate over 8+ quarters, annotated with price increases and major content releases
5. **Regional Profitability**: grouped bar chart of ARPU, gross margin, and contribution margin by region
6. **Content Spend as % of Revenue Trend**: line chart over 5 years with peer comparisons (shows investment phase → maturity trajectory)
7. **Peer Comparison**: horizontal bar chart showing EV/Subscriber, EV/Revenue, gross margin, subscriber growth for company vs peers

### Summary Line 3 (one-liner for report header)
Format: `Subs: [X]M | ARPU: $[X]/mo | Churn: [X]%/mo | Content/Rev: [X]% | EV/Sub: $[X] | FCF Margin: [X]%`

---

## Transition Signals

### subscription_media -> mature_value (Subscriber Saturation)
- Subscriber growth decelerates below 5% for 4+ consecutive quarters
- Net subscriber adds approach zero in core markets (US, Europe)
- EBITDA margin stabilizes at 25-32%
- FCF is sustainably positive and growing (content spend as % of revenue stabilizing)
- Company initiates meaningful dividend or buyback program
- Content spend shifts from "growth investment" to "maintenance" mode
- Action: reclassify to mature_value, transition to P/E, EV/EBITDA, FCF yield frameworks. Blend subscription media and mature_value multiples during 2-3 year transition.

### subscription_media -> growth (Platform Pivot)
- Company adds significant non-subscription revenue streams (advertising >30% of revenue, e-commerce, live events, gaming)
- Total revenue growth re-accelerates above 20%
- Business model diversifies beyond pure subscription
- Action: reclassify to growth or platform depending on new model characteristics

### subscription_media -> distressed (Content Cost Spiral)
- Subscriber growth turns negative for 2+ quarters
- Content spend rising as % of revenue with no subscriber response
- FCF deeply negative with deteriorating cash runway
- Debt/EBITDA >5x (common for streamers that debt-funded content investment)
- Competitive position weakening: content not compelling, churn rising
- Action: reclassify to distressed, focus on liquidity analysis and restructuring scenarios. Streaming assets (library, subscriber base) have value for acquirers.

### subscription_media -> conglomerate (Media Diversification)
- Company acquires or develops multiple distinct media/entertainment segments (streaming, linear TV, film studio, theme parks, sports)
- No single segment dominates revenue (HHI < 0.35)
- Action: reclassify to conglomerate, apply SOTP valuation with streaming segment valued on EV/Subscriber
