import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np
import os

out = os.path.join(os.path.dirname(__file__), 'charts')
os.makedirs(out, exist_ok=True)

# Color palette
COLORS = ['#1f4e79', '#2e75b6', '#4bacc6', '#70ad47', '#ed7d31']
ACCENT = '#c00000'
BG = '#fafafa'

plt.rcParams.update({
    'font.family': 'sans-serif',
    'font.size': 11,
    'axes.facecolor': BG,
    'figure.facecolor': 'white',
    'axes.grid': True,
    'grid.alpha': 0.3,
    'grid.linestyle': '--',
})

# ---- Chart 1: Market Cap Comparison ----
fig, ax = plt.subplots(figsize=(10, 5))
companies = ['EPRT', 'ADC', 'NNN', 'WPC', 'O']
mcaps = [5.8, 6.6, 8.0, 15.0, 53.0]
bars = ax.barh(companies, mcaps, color=COLORS[:5], edgecolor='white', height=0.6)
ax.bar_label(bars, fmt='$%.1fB', padding=5, fontsize=11, fontweight='bold')
ax.set_xlabel('Market Capitalization (USD Billions)', fontsize=12)
ax.set_title('Net Lease REIT Universe - Market Capitalization (2025)', fontsize=14, fontweight='bold', pad=15)
ax.set_xlim(0, 65)
ax.xaxis.set_major_formatter(mticker.FormatStrFormatter('$%.0fB'))
plt.tight_layout()
plt.savefig(os.path.join(out, 'chart_01_market_cap.png'), dpi=300, bbox_inches='tight')
plt.close()

# ---- Chart 2: Property Count ----
fig, ax = plt.subplots(figsize=(10, 5))
companies2 = ['WPC', 'EPRT', 'ADC', 'NNN', 'O']
props = [1682, 2300, 2674, 3692, 15500]
bars = ax.barh(companies2, props, color=COLORS[:5], edgecolor='white', height=0.6)
ax.bar_label(bars, fmt='%,.0f', padding=5, fontsize=11, fontweight='bold')
ax.set_xlabel('Number of Properties', fontsize=12)
ax.set_title('Net Lease REIT Universe - Portfolio Size (2025)', fontsize=14, fontweight='bold', pad=15)
ax.set_xlim(0, 18000)
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, p: f'{x:,.0f}'))
plt.tight_layout()
plt.savefig(os.path.join(out, 'chart_02_property_count.png'), dpi=300, bbox_inches='tight')
plt.close()

# ---- Chart 3: Cap Rate Trends ----
fig, ax = plt.subplots(figsize=(10, 5.5))
quarters = ['Q1 24', 'Q2 24', 'Q3 24', 'Q4 24', 'Q1 25', 'Q2 25', 'Q3 25', 'Q4 25']
retail_caps =     [6.40, 6.45, 6.50, 6.55, 6.55, 6.57, 6.57, 6.57]
industrial_caps = [6.80, 6.90, 7.00, 7.10, 7.15, 7.20, 7.20, 7.23]
office_caps =     [7.20, 7.40, 7.55, 7.70, 7.80, 7.85, 7.90, 7.85]
overall_caps =    [6.55, 6.60, 6.65, 6.70, 6.73, 6.76, 6.78, 6.79]

ax.plot(quarters, retail_caps, 'o-', color=COLORS[0], linewidth=2.5, markersize=6, label='Retail')
ax.plot(quarters, industrial_caps, 's-', color=COLORS[1], linewidth=2.5, markersize=6, label='Industrial')
ax.plot(quarters, office_caps, '^-', color=COLORS[3], linewidth=2.5, markersize=6, label='Office')
ax.plot(quarters, overall_caps, 'D--', color=ACCENT, linewidth=2, markersize=5, label='Overall', alpha=0.8)

ax.set_ylabel('Cap Rate (%)', fontsize=12)
ax.set_title('Net Lease Cap Rates by Property Type (2024-2025)', fontsize=14, fontweight='bold', pad=15)
ax.yaxis.set_major_formatter(mticker.FormatStrFormatter('%.1f%%'))
ax.set_ylim(6.0, 8.2)
ax.legend(loc='upper left', framealpha=0.9)
plt.tight_layout()
plt.savefig(os.path.join(out, 'chart_03_cap_rates.png'), dpi=300, bbox_inches='tight')
plt.close()

# ---- Chart 4: Porter Five Forces Radar ----
fig, ax = plt.subplots(figsize=(7, 7), subplot_kw=dict(polar=True))
categories = ['Competitive\nRivalry', 'Threat of\nNew Entrants', 'Threat of\nSubstitutes', 'Buyer\nPower', 'Supplier\nPower']
values = [3.5, 2.0, 2.5, 3.0, 2.0]
values_closed = values + [values[0]]

N = len(categories)
angles = [n / float(N) * 2 * np.pi for n in range(N)]
angles_closed = angles + [angles[0]]

ax.plot(angles_closed, values_closed, 'o-', linewidth=2.5, color=COLORS[0], markersize=8)
ax.fill(angles_closed, values_closed, alpha=0.15, color=COLORS[0])
ax.set_xticks(angles)
ax.set_xticklabels(categories, fontsize=11, fontweight='bold')
ax.set_ylim(0, 5)
ax.set_yticks([1, 2, 3, 4, 5])
ax.set_yticklabels(['Low', 'Med-Low', 'Medium', 'Med-High', 'High'], fontsize=8, alpha=0.6)
ax.set_title("Porter's Five Forces - Net Lease REIT Sector", fontsize=14, fontweight='bold', pad=25)

for i, (angle, val) in enumerate(zip(angles, values)):
    label_map = {2.0: 'LOW', 2.5: 'MED-LOW', 3.0: 'MEDIUM', 3.5: 'MED-HIGH', 4.0: 'HIGH'}
    lbl = label_map.get(val, f'{val}')
    ax.annotate(lbl, xy=(angle, val), xytext=(angle, val + 0.4),
                fontsize=8, fontweight='bold', color=ACCENT, ha='center')

plt.tight_layout()
plt.savefig(os.path.join(out, 'chart_04_porter_five_forces.png'), dpi=300, bbox_inches='tight')
plt.close()

# ---- Chart 5: Interest Rate vs REIT Performance ----
fig, ax1 = plt.subplots(figsize=(10, 5.5))
years = ['2019', '2020', '2021', '2022', '2023', '2024', '2025']
fed_funds = [1.75, 0.25, 0.25, 4.50, 5.50, 4.50, 3.64]
reit_total_return = [25.8, -5.5, 40.2, -25.1, 8.2, -4.3, 12.5]

color1 = COLORS[0]
color2 = COLORS[3]

ax1.bar(years, reit_total_return,
        color=[color2 if r >= 0 else ACCENT for r in reit_total_return],
        alpha=0.7, edgecolor='white', width=0.6, label='Net Lease REIT Total Return')
ax1.set_ylabel('Net Lease REIT Total Return (%)', fontsize=11, color=color2)
ax1.axhline(y=0, color='gray', linewidth=0.8)
ax1.set_ylim(-35, 50)

ax2 = ax1.twinx()
ax2.plot(years, fed_funds, 's-', color=color1, linewidth=2.5, markersize=8, label='Fed Funds Rate')
ax2.set_ylabel('Fed Funds Rate (%)', fontsize=11, color=color1)
ax2.set_ylim(0, 7)

lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines1 + lines2, labels1 + labels2, loc='upper left', framealpha=0.9)

ax1.set_title('Net Lease REITs vs. Federal Funds Rate (2019-2025)', fontsize=14, fontweight='bold', pad=15)
plt.tight_layout()
plt.savefig(os.path.join(out, 'chart_05_rates_vs_returns.png'), dpi=300, bbox_inches='tight')
plt.close()

# ---- Chart 6: Yield vs Growth Scatter ----
fig, ax = plt.subplots(figsize=(10, 7))
tickers = ['O', 'NNN', 'WPC', 'ADC', 'EPRT']
div_yields = [5.6, 5.0, 6.2, 4.1, 3.8]
affo_growth = [3.5, 2.8, 4.0, 7.5, 9.2]
sizes = [530, 80, 150, 66, 58]

for i, (t, dy, ag, s) in enumerate(zip(tickers, div_yields, affo_growth, sizes)):
    ax.scatter(dy, ag, s=s*3, color=COLORS[i], alpha=0.7, edgecolors='black', linewidth=1, zorder=5)
    offset_x = 0.15 if t not in ('O',) else -0.4
    offset_y = 0.3
    props = dict(arrowstyle='->', color='gray', lw=0.8) if t == 'O' else None
    ax.annotate(t, (dy, ag), xytext=(dy + offset_x, ag + offset_y),
                fontsize=13, fontweight='bold', color=COLORS[i],
                arrowprops=props)

ax.set_xlabel('Dividend Yield (%)', fontsize=12)
ax.set_ylabel('AFFO/Share Growth (%)', fontsize=12)
ax.set_title('Net Lease REITs - Yield vs. Growth Positioning', fontsize=14, fontweight='bold', pad=15)
ax.axhline(y=5, color='gray', linewidth=0.5, linestyle=':', alpha=0.5)
ax.axvline(x=5, color='gray', linewidth=0.5, linestyle=':', alpha=0.5)

ax.text(3.5, 9.5, 'Growth', fontsize=9, alpha=0.4, fontstyle='italic')
ax.text(5.5, 9.5, 'Growth + Yield', fontsize=9, alpha=0.4, fontstyle='italic')
ax.text(3.5, 1.5, 'Low Return', fontsize=9, alpha=0.4, fontstyle='italic')
ax.text(5.5, 1.5, 'Yield', fontsize=9, alpha=0.4, fontstyle='italic')

ax.set_xlim(3.0, 7.0)
ax.set_ylim(1.0, 11.0)
ax.text(0.98, 0.02, 'Bubble size = Market Cap', transform=ax.transAxes,
        fontsize=8, alpha=0.5, ha='right', va='bottom')
plt.tight_layout()
plt.savefig(os.path.join(out, 'chart_06_yield_vs_growth.png'), dpi=300, bbox_inches='tight')
plt.close()

print("All 6 charts generated successfully.")
for f in sorted(os.listdir(out)):
    print(f"  {f}")
