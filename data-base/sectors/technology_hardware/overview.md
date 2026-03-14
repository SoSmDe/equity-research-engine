# Sector: Technology — Hardware (Semiconductors & Equipment)

## Description

Companies designing, manufacturing, and enabling semiconductor chips and electronic devices. This sector spans
the entire semiconductor value chain: fabless designers (design only), integrated device manufacturers (design +
fabrication), foundries (fabrication only), and equipment/materials suppliers. Hardware is the physical substrate
on which all software runs — demand is derivative of compute, storage, and connectivity growth, with AI creating
a structural step-function increase in demand for advanced chips.

## Business Drivers

### 1. AI / Accelerated Computing Demand
AI training and inference require specialized chips (GPUs, TPUs, custom ASICs). Data center GPU revenue has grown
from ~$10B in 2022 to >$100B run-rate in 2025. Each new model generation (GPT-5, Gemini Ultra, etc.) requires
5-10x more compute than the prior generation. This is the single largest demand driver for leading-edge semiconductors.

### 2. Semiconductor Cycle (Inventory and Capacity)
Semiconductors are inherently cyclical: overbuilding leads to inventory corrections (typically 4-6 quarters),
followed by underbuilding and supply shortages. Key indicators: inventory days (normal = 80-100 days, elevated
= 110-130+, depleted = <70), fab utilization rates, and lead times. The AI supercycle may be dampening traditional
cyclicality for leading-edge nodes while amplifying it for legacy nodes.

### 3. Node Transitions (Moore's Law Continuation)
Each new process node (3nm → 2nm → 1.4nm) delivers better performance-per-watt, enabling new applications.
TSMC and Samsung are the only foundries capable of producing at leading-edge nodes. Node transitions drive equipment
upgrades (benefiting ASML, Applied Materials, Lam Research) and chip redesigns (benefiting fabless designers).

### 4. Data Center and Cloud Buildout
Hyperscalers (AWS, Azure, GCP) spending $150-200B+ annually on data center CapEx. Each data center requires
thousands of GPUs, CPUs, networking chips (custom and merchant), memory, and storage. Cloud CapEx growth of
30-50% YoY creates sustained demand across the semiconductor stack.

### 5. Automotive and Industrial Electrification
EV content per vehicle: $500-700 in semiconductors vs. $300-400 for ICE vehicles. ADAS/autonomous driving
requires multiple SoCs, sensors, and power management chips. Industrial automation driving demand for analog,
power, and microcontroller chips. Growth rate: 8-12% CAGR, more cyclical than data center.

## KPIs

### Gross Margin
- **Formula**: (Revenue - COGS) / Revenue. COGS includes wafer costs, packaging, testing, IP royalties
- **Why it matters**: Reflects pricing power, product mix, and manufacturing efficiency. Higher-margin products = more differentiated, harder to replicate
- **Ranges by business model**:
  - Fabless (design only): 55-70% = strong, 50-55% = acceptable, <50% = commodity/competitive pressure
  - IDM (design + fab): 45-55% = strong, 40-45% = acceptable, <40% = utilization or mix issue
  - Equipment: 45-55% = typical, >55% = premium positioning (ASML), <45% = services/commodity mix
  - Memory (DRAM/NAND): Highly cyclical — peak 50-60%, trough 20-35%, negative in severe downturns

### Book-to-Bill Ratio
- **Formula**: New Orders Received / Revenue Shipped (trailing 3 months)
- **Why it matters**: Leading indicator of revenue direction. Shows whether demand is growing or shrinking relative to current shipment rates
- **Ranges**: >1.1 = strong expansion (order book growing), 1.0-1.1 = stable/healthy, 0.9-1.0 = softening, <0.9 = demand decline (correction likely)

### Inventory Days
- **Formula**: Inventory / (COGS / 365)
- **Why it matters**: Semiconductor cycles are driven by inventory build/depletion. Elevated channel inventory precedes revenue declines; depleted inventory precedes shortages and pricing power
- **Ranges**: <70 days = supply-constrained (pricing power), 80-100 days = healthy, 100-120 days = building (watch closely), >120 days = overstocked (correction likely)

### Revenue per Wafer / ASP Trends
- **Formula**: Revenue / Total Wafer Equivalents Shipped (for foundries/IDMs). ASP = Revenue / Units Shipped (for fabless)
- **Why it matters**: Rising ASPs indicate product mix improvement (more advanced nodes, more complex chips) or pricing power. Declining ASPs indicate commoditization or inventory-driven discounting
- **Ranges**: ASP growth >5% YoY = positive mix shift, flat = stable, declining = competitive/cyclical pressure

### Fab Utilization Rate
- **Formula**: Actual Wafer Output / Maximum Wafer Capacity
- **Why it matters**: Foundries and IDMs have high fixed costs — utilization directly impacts profitability. Low utilization means fixed costs are spread over fewer units
- **Ranges**: >90% = fully loaded (may need expansion), 80-90% = healthy, 70-80% = acceptable but margin pressure, <70% = significant margin headwind

### R&D Intensity
- **Formula**: R&D Expense / Revenue
- **Why it matters**: Semiconductors require continuous innovation — falling behind in R&D means falling behind in product competitiveness. But R&D must translate into design wins to be productive
- **Ranges**: 15-25% = typical for fabless, 10-20% for IDMs (lower due to manufacturing R&D in CapEx), <10% = underinvesting (risk of product obsolescence)

### Design Win Pipeline
- **Formula**: Qualitative — number of design wins, estimated TAM of design wins, time-to-revenue
- **Why it matters**: Design wins are the leading indicator of future revenue (12-36 month lag). A chip "designed in" to a device is very hard to replace — creates sticky revenue for 3-7 years
- **Ranges**: Expanding pipeline = growth ahead, stable = maintenance, shrinking = competitive losses

### CapEx Intensity (Equipment/Foundry)
- **Formula**: CapEx / Revenue
- **Why it matters**: Foundries and equipment companies must invest heavily to stay at the leading edge. CapEx intensity shows the investment burden and capacity expansion trajectory
- **Ranges**: Foundries 30-50% of revenue (TSMC), Equipment companies 5-10%, Fabless <5%

## Revenue Model

### Fabless Companies
- Product revenue from chip sales (90-95% of revenue)
- Licensing/royalty income from IP (e.g., ARM licensing core designs)
- Revenue concentration risk: top 5 customers often = 40-60% of revenue (especially if selling to Apple, hyperscalers)
- Revenue can be lumpy — driven by product launch cycles and design win timing

### Foundries
- Wafer fabrication services priced per wafer, varying by node (advanced nodes 3-5x the price of legacy)
- Long-term agreements (LTAs) provide visibility — customers commit to volume in exchange for capacity guarantees
- Revenue mix by node matters: leading-edge (higher margin) vs. legacy (lower margin, higher volume)

### Equipment Companies
- Systems revenue: large capital equipment for wafer fabrication (lithography, deposition, etch, inspection)
- Services revenue: maintenance, upgrades, spare parts — typically 25-35% of total revenue, higher margin, recurring
- Installed base: larger installed base = more predictable services revenue. ASML has 5,000+ systems globally

### Memory Companies
- Commodity-like pricing driven by supply/demand balance
- Revenue = bits shipped × ASP per bit
- Revenue extremely volatile — can swing 30-50% YoY based on memory pricing cycles
- Shift toward specialty memory (HBM for AI) commands 3-5x ASP premium over commodity DRAM

## Cost Structure

### COGS — Fabless
- Wafer costs paid to foundries (TSMC, Samsung): 60-70% of COGS
- Packaging and testing: 15-25% of COGS (advanced packaging like CoWoS increasingly expensive)
- IP royalties: 5-10% of COGS

### COGS — Foundries/IDMs
- Raw materials (silicon wafers, chemicals, gases): 15-25%
- Depreciation of fab equipment: 30-40% (massive CapEx amortized over 5-7 years)
- Labor: 10-15%
- Utilities (power, water): 5-10% — growing concern with advanced nodes requiring more power

### COGS — Equipment
- Materials and components: 40-50%
- Assembly and testing: 15-20%
- Warranty and installation: 5-10%

### Operating Expenses
- R&D: largest OpEx item (15-30% of revenue for fabless, 10-20% for IDMs, 10-15% for equipment)
- S&M: relatively low (5-12%) — semiconductor sales are relationship-driven, not volume marketing
- G&A: 3-7% of revenue

## Competitive Dynamics

### Oligopolistic Structure
- **EUV Lithography**: ASML is a monopoly — no alternative supplier for the most critical manufacturing equipment
- **Leading-Edge Foundry**: TSMC has ~55% market share, Samsung ~15% at advanced nodes. Intel re-entering
- **GPUs for AI**: Nvidia has ~80%+ market share for data center AI accelerators. AMD is the primary challenger
- **Analog/Power**: Texas Instruments and Analog Devices dominate — 300mm fab transition creates cost advantage

### Barriers to Entry
- **Capital requirements**: A new leading-edge fab costs $20-30B. EUV lithography machine costs $350M+
- **IP and know-how**: Decades of accumulated process knowledge, design IP, and customer relationships
- **Ecosystem lock-in**: EDA tools (Synopsys, Cadence), IP cores, design flows — entire ecosystem must work together
- **Time to market**: New chip designs take 2-4 years from concept to production

### Geopolitical Competition
- US-China semiconductor rivalry: export controls on advanced chips/equipment to China
- CHIPS Act ($52B US subsidies), EU Chips Act, Japan/Korea subsidies — reshoring semiconductor manufacturing
- Creates demand for new fabs but also fragments the global supply chain

## Regulatory Environment

### Export Controls
- US Bureau of Industry and Security (BIS) restricts sale of advanced chips (A100/H100+), EDA tools, and manufacturing equipment to China
- Impact: revenue lost from Chinese customers (10-25% of revenue for some companies), but creates captive markets for allowed products
- Controls expanding to cover more equipment categories and lower-performance thresholds

### Subsidies and Industrial Policy
- CHIPS Act (US): $52B in subsidies for domestic fab construction. Beneficiaries: Intel, TSMC, Samsung building US fabs
- EU Chips Act: similar subsidies for European semiconductor capacity
- Creates construction boom but comes with strings (profit-sharing, expansion restrictions)

### Environmental Regulation
- Semiconductor manufacturing uses significant water, energy, and chemicals
- PFAS ("forever chemicals") restrictions: impact on etch and cleaning processes
- Carbon emission targets driving investment in renewable energy for fabs
- Water scarcity in key fab locations (Taiwan, Arizona) creating operational risk

## Valuation Norms

### P/E Ratio (Primary for Cyclical Semis)
- **Counter-cyclical valuation**: Buy when P/E is HIGH (trough earnings), sell when P/E is LOW (peak earnings)
- Semiconductors (normalized earnings): 18-25x = fair, <15x = cheap (usually trough), >30x = expensive (peak or AI premium)
- Equipment: 22-30x = fair value, benefiting from structural growth in fab spending
- Memory: essentially unvalable on P/E — use P/B and EV/EBITDA instead

### EV/EBITDA
- Fabless: 15-22x = fair, <12x = cheap, >25x = expensive
- IDMs: 10-16x = fair, <8x = cheap (trough), >18x = expensive
- Equipment: 18-25x = fair (premium for oligopoly positioning)
- Memory: 5-10x at mid-cycle, but swings from 3x (trough) to 15x (peak)

### Price/Book (for Asset-Heavy / Memory)
- Memory (MU, SK Hynix): P/B 1.0-1.5x = trough buying opportunity, 2.0-3.0x = mid-cycle, >3.0x = peak
- Foundries: 3-6x P/B reflecting return on assets
- Equipment: 5-10x P/B reflecting IP and intangible value

### EV/Revenue
- Used primarily for high-growth fabless (Nvidia, AMD): 10-20x at growth premiums
- Not useful for commodity/cyclical segments — earnings-based metrics preferred

### Key Valuation Signals
- **Inventory cycle**: rising inventory days + declining utilization = upcoming correction (reduce positions)
- **CapEx cycle**: rising equipment orders = upcoming revenue growth for equipment companies (increase positions)
- **Memory pricing**: spot DRAM/NAND pricing trends lead memory company earnings by 1-2 quarters

## Cyclicality

### Macro Sensitivity: HIGH
- Semiconductors are among the most cyclical sectors in technology
- Revenue can decline 20-40% peak-to-trough in severe downturns (2008-2009, memory troughs)
- Equipment revenue even more volatile — can decline 40-50% when fabs cut CapEx

### Cycle Characteristics
- Typical cycle length: 3-5 years (trough to trough)
- Inventory correction duration: 4-6 quarters typically
- Leading indicators: book-to-bill, inventory days, fab utilization, memory spot pricing
- AI may be creating a "super-cycle" that extends the expansion phase for leading-edge segments

### Cycle Positioning (2025-2026)
- AI-driven segments (data center GPU, HBM): mid-cycle expansion, demand exceeding supply
- Traditional segments (automotive, industrial, PC/mobile): recovering from 2023 correction
- Memory: entering upcycle driven by HBM demand and server DRAM content growth
- Equipment: structural growth due to new fab construction globally (CHIPS Act, TSMC Arizona, Intel Ohio)

## Key Risks

### 1. Cyclical Overcapacity
- Current AI demand frenzy may lead to overinvestment in capacity
- If AI adoption slows or hyperscaler CapEx rationalizes, severe inventory correction possible
- Historical precedent: every prior semiconductor "super-cycle" ended with a correction
- Mitigation: monitor hyperscaler CapEx guidance, inventory days, and utilization rates

### 2. Geopolitical Supply Chain Disruption
- Taiwan produces ~65% of global semiconductor output, ~90% of leading-edge chips
- A Taiwan Strait crisis would be catastrophic for global technology supply chains
- China developing domestic alternatives (SMIC at 7nm without EUV) — long-term competitive threat
- Mitigation: diversification premium for companies with non-Taiwan manufacturing (Intel, Samsung)

### 3. Customer Concentration
- Nvidia: top 5 customers = significant portion of data center revenue (hyperscalers)
- Apple is 25%+ of TSMC revenue. Loss or shift would be material
- Equipment companies: top 3 customers (TSMC, Samsung, Intel) = 60-70% of revenue
- Mitigation: prefer companies with diversified customer bases and end-market exposure

### 4. Technology Execution Risk
- Node transitions increasingly difficult and expensive (2nm requires gate-all-around transistors)
- Intel's foundry recovery (18A process) is high-risk — failure would consolidate TSMC's dominance further
- ASML's High-NA EUV rollout faces yield and cost challenges
- Mitigation: track technology roadmap execution, yield improvement curves, customer adoption timelines

### 5. China Revenue Exposure
- Many semiconductor companies derive 20-40% of revenue from China
- Expanding export controls could eliminate additional revenue streams
- Chinese companies developing domestic alternatives — long-term market share risk
- Mitigation: monitor regulatory developments, check company-specific China revenue exposure in 10-K

## Sub-sectors

### Fabless Designers
- Companies: NVDA, AMD, QCOM, AVGO, MRVL
- Characteristics: highest gross margins (55-70%), capital-light, IP-driven
- Key risk: foundry allocation and pricing power shifts

### Foundry / Contract Manufacturing
- Companies: TSM, Samsung Foundry, GlobalFoundries, Intel Foundry Services
- Characteristics: massive CapEx (30-50% of revenue), oligopoly, long-term contracts
- Key metric: leading-edge node market share, utilization rates

### Integrated Device Manufacturers (IDM)
- Companies: INTC, TXN, ADI, ON, STMicro
- Characteristics: own design and manufacturing. Lower gross margins but more vertical integration
- Key advantage: control over supply chain, process-design co-optimization

### Semiconductor Equipment
- Companies: ASML, AMAT, KLAC, LRCX, Tokyo Electron
- Characteristics: cyclical but with structural growth tailwind from new fab construction
- Key metric: orders/backlog, installed base growth, services revenue mix

### Memory (DRAM and NAND Flash)
- Companies: MU, SK Hynix, Samsung Memory
- Characteristics: most cyclical sub-sector, commodity pricing, high fixed costs
- Key metric: bit growth vs. supply growth, ASP trends, HBM adoption rate

### Analog and Mixed-Signal
- Companies: TXN, ADI, MCHP, ON
- Characteristics: longer product lifecycles (10+ years), less cyclical, broad customer base
- Key advantage: 300mm fab migration lowering costs, proprietary processes, catalog products
