"""
Phase 9 Chart Generation — MSFT
Generates all charts for the equity research report.
Special: chart_02_price_and_pe.png — price history + P/E chart side by side (user request)
"""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.ticker as mticker
import numpy as np
from pathlib import Path
import json, textwrap

# ── Paths ──────────────────────────────────────────────────────────────────
ROOT       = Path(__file__).resolve().parents[4]
COMPANY    = ROOT / "data-base/companies/MSFT"
CHARTS_DIR = COMPANY / "outputs/charts"
CHARTS_DIR.mkdir(parents=True, exist_ok=True)

# ── Data ───────────────────────────────────────────────────────────────────
with open(COMPANY / "model/model_output.json")           as f: mo  = json.load(f)
with open(COMPANY / "raw_data/ratios.json")              as f: rat = json.load(f)
with open(COMPANY / "valuation/valuation_summary.json")  as f: vs  = json.load(f)
with open(COMPANY / "analysis/business_model.json")      as f: bm  = json.load(f)
with open(COMPANY / "raw_data/peers.json")               as f: peers_raw = json.load(f)

# Historical ratios sorted chronologically
hist = sorted(rat["historical"], key=lambda x: x["year"])
YEARS_HIST    = [h["period"] for h in hist]          # FY2021–FY2025
PRICES_HIST   = [h["stock_price_at_fy_end"] for h in hist]
PE_HIST       = [h["pe_ratio"] for h in hist]
EV_EBITDA_HIST= [h["ev_ebitda"] for h in hist]

# Model data
HIST_YEARS    = mo["historical"]["years"]             # FY2021–FY2025
REVENUE_H     = mo["historical"]["income_statement"]["revenue"]
EBITDA_H      = mo["historical"]["income_statement"]["ebitda"]
NI_H          = mo["historical"]["income_statement"]["net_income"]
EPS_H         = mo["historical"]["income_statement"]["eps"]
FCF_H         = mo["historical"]["cash_flow"]["fcf"]
CAPEX_H       = [abs(c) for c in mo["historical"]["cash_flow"]["capex"]]
CFO_H         = mo["historical"]["cash_flow"]["cfo"]
EBITDA_MARGIN_H = [e/r for e,r in zip(EBITDA_H, REVENUE_H)]

PROJ_YEARS    = mo["projections"]["years"]            # FY2026E–FY2030E
REVENUE_P     = mo["projections"]["income_statement"]["revenue"]
EBITDA_P      = mo["projections"]["income_statement"]["ebitda"]
NI_P          = mo["projections"]["income_statement"]["net_income"]
EPS_P         = mo["projections"]["income_statement"]["eps"]
FCF_P         = mo["projections"]["cash_flow"]["fcf"]
CAPEX_P       = [abs(c) for c in mo["projections"]["cash_flow"]["capex"]]
EBITDA_MARGIN_P = [e/r for e,r in zip(EBITDA_P, REVENUE_P)]

ALL_YEARS_REV = HIST_YEARS + PROJ_YEARS
ALL_REVENUE   = REVENUE_H  + REVENUE_P
ALL_EBITDA    = EBITDA_H   + EBITDA_P

CURRENT_PRICE = vs["current_price"]   # 405.20
TARGET_PRICE  = vs["target_price"]    # 390.00

# ── Style constants ────────────────────────────────────────────────────────
DARK_NAVY  = "#0A1628"
NAVY       = "#1B2A4A"
BLUE       = "#2563EB"
LIGHT_BLUE = "#93C5FD"
GREEN      = "#16A34A"
AMBER      = "#D97706"
RED        = "#DC2626"
GRAY       = "#6B7280"
LIGHT_GRAY = "#E5E7EB"
WHITE      = "#FFFFFF"
GOLD       = "#F59E0B"

def apply_style(fig, ax_list=None):
    fig.patch.set_facecolor(DARK_NAVY)
    if ax_list:
        for ax in (ax_list if isinstance(ax_list, list) else [ax_list]):
            ax.set_facecolor(NAVY)
            ax.tick_params(colors=WHITE, labelsize=8)
            ax.xaxis.label.set_color(WHITE)
            ax.yaxis.label.set_color(WHITE)
            ax.title.set_color(WHITE)
            for spine in ax.spines.values():
                spine.set_edgecolor(GRAY)
            ax.grid(True, color=GRAY, alpha=0.25, linewidth=0.5)

def add_watermark(fig):
    fig.text(0.99, 0.01, "ERB Pipeline | March 5, 2026",
             ha="right", va="bottom", color=GRAY, fontsize=6, alpha=0.7)

def save(fig, name):
    path = CHARTS_DIR / name
    fig.savefig(path, dpi=150, bbox_inches="tight",
                facecolor=fig.get_facecolor(), edgecolor="none")
    plt.close(fig)
    print(f"  OK {name}")
    return path

def fmt_b(v):   return f"${v/1000:.1f}B"
def fmt_pct(v): return f"{v*100:.1f}%"

# ═══════════════════════════════════════════════════════════════════════════
# CHART 01 — Investment Summary (Rating Box)
# ═══════════════════════════════════════════════════════════════════════════
def chart_01():
    fig, ax = plt.subplots(figsize=(10, 5))
    fig.patch.set_facecolor(DARK_NAVY)
    ax.set_facecolor(DARK_NAVY)
    ax.axis("off")

    # Header
    ax.text(0.5, 0.95, "MSFT  —  Microsoft Corporation",
            ha="center", va="top", color=WHITE, fontsize=18, fontweight="bold",
            transform=ax.transAxes)
    ax.text(0.5, 0.87, "NASDAQ: MSFT  |  Technology — Software Infrastructure",
            ha="center", va="top", color=LIGHT_BLUE, fontsize=10,
            transform=ax.transAxes)

    # Rating box
    rating_color = AMBER   # HOLD
    rect = mpatches.FancyBboxPatch((0.35, 0.55), 0.30, 0.25,
                                    boxstyle="round,pad=0.02",
                                    linewidth=2, edgecolor=rating_color,
                                    facecolor="#1a1a2e", transform=ax.transAxes)
    ax.add_patch(rect)
    ax.text(0.50, 0.74, "HOLD", ha="center", va="top", color=rating_color,
            fontsize=28, fontweight="bold", transform=ax.transAxes)
    ax.text(0.50, 0.63, "Target: $390  |  Current: $405  |  -3.7%",
            ha="center", va="top", color=WHITE, fontsize=11, transform=ax.transAxes)

    # Key metrics grid
    metrics = [
        ("EV/EBITDA", "17.4x", "vs. peers 18.7x"),
        ("P/E (NTM)", "25.1x", "vs. peers 27.8x"),
        ("FCF Yield", "2.6%", "norm. 3.7-4.0%"),
        ("EBITDA Margin", "57.7%", "+919bp in 5 yrs"),
        ("Revenue CAGR", "13.8%", "5-yr FY2021-FY2025"),
        ("Net Cash", "$51.4B", "AAA rated"),
    ]
    cols, rows = 3, 2
    for i, (label, value, note) in enumerate(metrics):
        col, row = i % cols, i // cols
        x = 0.05 + col * 0.32
        y = 0.40 - row * 0.20
        ax.text(x, y, label, color=GRAY, fontsize=8, transform=ax.transAxes)
        ax.text(x, y - 0.06, value, color=WHITE, fontsize=13, fontweight="bold",
                transform=ax.transAxes)
        ax.text(x, y - 0.11, note, color=LIGHT_BLUE, fontsize=7.5,
                transform=ax.transAxes)

    ax.text(0.5, 0.02, "Bear: $191  |  Base: $353  |  Bull: $530",
            ha="center", va="bottom", color=GRAY, fontsize=9, transform=ax.transAxes)

    add_watermark(fig)
    save(fig, "chart_01_investment_summary.png")

# ═══════════════════════════════════════════════════════════════════════════
# CHART 02 — Price History + P/E Ratio (side by side — user request)
# ═══════════════════════════════════════════════════════════════════════════
def chart_02():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
    apply_style(fig, [ax1, ax2])

    # ── Left: Price History ───────────────────────────────────────────────
    x = np.arange(len(YEARS_HIST))
    bars = ax1.bar(x, PRICES_HIST, color=BLUE, alpha=0.85, width=0.5, zorder=3)
    # Color FY2025 gold
    bars[-1].set_color(GOLD)

    # Add current price line
    ax1.axhline(CURRENT_PRICE, color=AMBER, linestyle="--", linewidth=1.5,
                label=f"Current ${CURRENT_PRICE:.0f}")
    ax1.axhline(TARGET_PRICE, color=GREEN, linestyle=":", linewidth=1.5,
                label=f"Target ${TARGET_PRICE:.0f}")

    # Value labels
    for bar, price in zip(bars, PRICES_HIST):
        ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 8,
                 f"${price:.0f}", ha="center", va="bottom",
                 color=WHITE, fontsize=8, fontweight="bold")

    ax1.set_xticks(x)
    ax1.set_xticklabels(YEARS_HIST, rotation=0, fontsize=9)
    ax1.set_ylabel("Share Price (USD)", color=WHITE)
    ax1.set_title("MSFT Share Price — Fiscal Year End", color=WHITE, fontsize=11,
                  fontweight="bold", pad=10)
    ax1.set_ylim(0, max(PRICES_HIST) * 1.25)
    ax1.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"${v:.0f}"))
    ax1.legend(fontsize=8, facecolor=NAVY, labelcolor=WHITE, loc="upper left")

    # Annotate CAGR
    cagr = (PRICES_HIST[-1]/PRICES_HIST[0])**(1/(len(PRICES_HIST)-1)) - 1
    ax1.text(0.98, 0.05, f"4-yr CAGR: +{cagr*100:.1f}%",
             ha="right", va="bottom", color=GOLD, fontsize=9, fontweight="bold",
             transform=ax1.transAxes)

    # ── Right: P/E Ratio History ──────────────────────────────────────────
    # Add current P/E as separate bar
    all_pe_labels  = YEARS_HIST + ["Mar 2026"]
    all_pe_values  = PE_HIST + [rat["current"]["pe_ratio"]]
    x2 = np.arange(len(all_pe_labels))
    pe_bars = ax2.bar(x2, all_pe_values, color=LIGHT_BLUE, alpha=0.8, width=0.5, zorder=3)
    # Color current price bar differently
    pe_bars[-1].set_color(AMBER)

    # Historical average line
    pe_avg = np.mean(PE_HIST)
    ax2.axhline(pe_avg, color=RED, linestyle="--", linewidth=1.5,
                label=f"5-yr avg: {pe_avg:.1f}x")
    # Peer median line
    ax2.axhline(27.84, color=GREEN, linestyle=":", linewidth=1.5,
                label="Peer median: 27.8x")

    for bar, pe in zip(pe_bars, all_pe_values):
        ax2.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.4,
                 f"{pe:.1f}x", ha="center", va="bottom",
                 color=WHITE, fontsize=8, fontweight="bold")

    ax2.set_xticks(x2)
    ax2.set_xticklabels(all_pe_labels, rotation=0, fontsize=8.5)
    ax2.set_ylabel("P/E Ratio (x)", color=WHITE)
    ax2.set_title("MSFT P/E Ratio — Historical", color=WHITE, fontsize=11,
                  fontweight="bold", pad=10)
    ax2.set_ylim(0, max(all_pe_values) * 1.20)
    ax2.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"{v:.0f}x"))
    ax2.legend(fontsize=8, facecolor=NAVY, labelcolor=WHITE, loc="upper right")

    # Annotation: current discount/premium vs avg
    discount = (rat["current"]["pe_ratio"] - pe_avg) / pe_avg
    ax2.text(0.98, 0.05,
             f"Current {rat['current']['pe_ratio']:.1f}x  |  {'discount' if discount < 0 else 'premium'} to avg: {abs(discount*100):.0f}%",
             ha="right", va="bottom", color=AMBER, fontsize=8, fontweight="bold",
             transform=ax2.transAxes)

    fig.suptitle("Microsoft (MSFT) — Price & Valuation History",
                 color=WHITE, fontsize=13, fontweight="bold", y=1.01)
    fig.tight_layout(pad=2)
    add_watermark(fig)
    save(fig, "chart_02_price_and_pe.png")

# ═══════════════════════════════════════════════════════════════════════════
# CHART 03 — Revenue by Segment (stacked bar, MANDATORY)
# ═══════════════════════════════════════════════════════════════════════════
def chart_03():
    fig, ax = plt.subplots(figsize=(12, 6))
    apply_style(fig, ax)

    segs = bm["revenue_segments"]
    seg_names  = [s["name"].replace(" and ", " & ") for s in segs]
    seg_values = [s["revenue_mm"] for s in segs]
    colors_seg = [BLUE, GREEN, AMBER]
    short_names= ["PBP", "Intelligent Cloud", "MPC"]

    # Single FY2025 stacked bar
    bottom = 0
    for name, val, color, short in zip(short_names, seg_values, colors_seg, short_names):
        ax.bar(["FY2025"], [val], bottom=bottom, color=color, label=name, width=0.35)
        ax.text(0, bottom + val/2, f"{short}\n${val/1000:.1f}B\n{val/sum(seg_values)*100:.0f}%",
                ha="center", va="center", color=WHITE, fontsize=9, fontweight="bold")
        bottom += val

    # Also show YoY growth rates
    growth_ax = ax.twinx()
    growth_ax.set_facecolor(NAVY)
    for i, (seg, color) in enumerate(zip(segs, colors_seg)):
        yoy = seg.get("growth_rate_yoy", 0) * 100
        growth_ax.text(0.55 + i*0.15, yoy, f"+{yoy:.0f}%",
                      ha="center", color=color, fontsize=10, fontweight="bold")
    growth_ax.set_visible(False)

    ax.set_ylabel("Revenue ($M)", color=WHITE)
    ax.set_title("Microsoft FY2025 Revenue by Segment  |  Total: $281.7B",
                 color=WHITE, fontsize=11, fontweight="bold", pad=10)
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"${v/1000:.0f}B"))
    ax.legend(loc="upper right", facecolor=NAVY, labelcolor=WHITE, fontsize=9)
    ax.set_ylim(0, sum(seg_values) * 1.2)

    # Growth annotations beside
    for i, (seg, color) in enumerate(zip(segs, colors_seg)):
        yoy = seg.get("growth_rate_yoy", 0)
        ax.text(1.0 + i*0.4, seg["revenue_mm"]/2 + sum(seg_values[:i]),
                f"YoY:\n+{yoy*100:.0f}%",
                ha="center", va="center", color=color, fontsize=8, fontweight="bold",
                transform=ax.get_yaxis_transform())

    add_watermark(fig)
    save(fig, "chart_03_revenue_by_segment.png")

# ═══════════════════════════════════════════════════════════════════════════
# CHART 04 — Revenue & EBITDA Waterfall (Historical + Projected)
# ═══════════════════════════════════════════════════════════════════════════
def chart_04():
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 9))
    apply_style(fig, [ax1, ax2])

    all_y  = ALL_YEARS_REV
    all_r  = [v/1000 for v in ALL_REVENUE]   # to $B
    all_e  = [v/1000 for v in ALL_EBITDA]
    all_em = [e/r for e,r in zip(ALL_EBITDA, ALL_REVENUE)]

    x      = np.arange(len(all_y))
    n_hist = len(HIST_YEARS)

    # Revenue bars
    hist_bars = ax1.bar(x[:n_hist], all_r[:n_hist], color=BLUE, alpha=0.9, width=0.6, zorder=3)
    proj_bars = ax1.bar(x[n_hist:], all_r[n_hist:], color=LIGHT_BLUE, alpha=0.7, width=0.6,
                        label="Projected (Base)", zorder=3)

    # Value labels
    for bar, val in zip(list(hist_bars)+list(proj_bars), all_r):
        ax1.text(bar.get_x()+bar.get_width()/2, bar.get_height()+1,
                 f"${val:.0f}B", ha="center", va="bottom", color=WHITE,
                 fontsize=7.5, fontweight="bold")

    # YoY growth line
    growth_ax = ax1.twinx()
    growth_ax.set_facecolor(NAVY)
    growth_vals = [None] + [(all_r[i]-all_r[i-1])/all_r[i-1]*100 for i in range(1, len(all_r))]
    gx = [i for i in range(len(all_y)) if growth_vals[i] is not None]
    gy = [growth_vals[i] for i in gx]
    growth_ax.plot(gx, gy, color=GOLD, marker="o", linewidth=2, markersize=4, label="YoY Growth %")
    for xi, yi in zip(gx, gy):
        growth_ax.text(xi, yi+0.5, f"{yi:.0f}%", ha="center", va="bottom",
                      color=GOLD, fontsize=7)
    growth_ax.set_ylabel("YoY Growth %", color=GOLD)
    growth_ax.tick_params(axis="y", colors=GOLD, labelsize=8)
    growth_ax.spines["right"].set_edgecolor(GOLD)
    growth_ax.set_ylim(-5, 35)

    ax1.set_xticks(x)
    ax1.set_xticklabels(all_y, rotation=15, fontsize=8)
    ax1.set_ylabel("Revenue ($B)", color=WHITE)
    ax1.set_title("Revenue: Historical & Projected (Base Case)",
                  color=WHITE, fontsize=11, fontweight="bold", pad=8)
    ax1.set_ylim(0, max(all_r)*1.2)
    ax1.axvline(n_hist - 0.5, color=GRAY, linestyle="--", alpha=0.6, linewidth=1)
    ax1.text(n_hist - 0.45, max(all_r)*1.15, "Projected →", color=GRAY, fontsize=8)

    # EBITDA + Margin
    eb_hist = ax2.bar(x[:n_hist], all_e[:n_hist], color=GREEN, alpha=0.9, width=0.6, zorder=3)
    eb_proj = ax2.bar(x[n_hist:], all_e[n_hist:], color="#86EFAC", alpha=0.7, width=0.6,
                      label="Projected (Base)", zorder=3)

    for bar, val in zip(list(eb_hist)+list(eb_proj), all_e):
        ax2.text(bar.get_x()+bar.get_width()/2, bar.get_height()+1,
                 f"${val:.0f}B", ha="center", va="bottom", color=WHITE,
                 fontsize=7.5, fontweight="bold")

    # Margin line
    margin_ax = ax2.twinx()
    margin_ax.set_facecolor(NAVY)
    margin_ax.plot(x, [m*100 for m in all_em], color=AMBER, marker="s",
                   linewidth=2, markersize=4, label="EBITDA Margin %")
    for xi, mi in zip(x, all_em):
        margin_ax.text(xi, mi*100+0.5, f"{mi*100:.0f}%", ha="center", va="bottom",
                      color=AMBER, fontsize=7)
    margin_ax.set_ylabel("EBITDA Margin %", color=AMBER)
    margin_ax.tick_params(axis="y", colors=AMBER, labelsize=8)
    margin_ax.spines["right"].set_edgecolor(AMBER)
    margin_ax.set_ylim(40, 75)

    ax2.set_xticks(x)
    ax2.set_xticklabels(all_y, rotation=15, fontsize=8)
    ax2.set_ylabel("EBITDA ($B)", color=WHITE)
    ax2.set_title("EBITDA & Margin: Historical & Projected",
                  color=WHITE, fontsize=11, fontweight="bold", pad=8)
    ax2.set_ylim(0, max(all_e)*1.2)
    ax2.axvline(n_hist - 0.5, color=GRAY, linestyle="--", alpha=0.6, linewidth=1)

    fig.tight_layout(pad=2)
    add_watermark(fig)
    save(fig, "chart_04_revenue_ebitda_history_proj.png")

# ═══════════════════════════════════════════════════════════════════════════
# CHART 05 — FCF & Capex Trend
# ═══════════════════════════════════════════════════════════════════════════
def chart_05():
    fig, ax = plt.subplots(figsize=(12, 6))
    apply_style(fig, ax)

    all_y   = ALL_YEARS_REV
    fcf_all = [v/1000 for v in FCF_H + FCF_P]
    cap_all = [v/1000 for v in CAPEX_H + CAPEX_P]
    n_hist  = len(HIST_YEARS)
    x = np.arange(len(all_y))
    w = 0.3

    ax.bar(x - w/2, fcf_all, width=w, color=GREEN, alpha=0.85, label="FCF", zorder=3)
    ax.bar(x + w/2, cap_all, width=w, color=RED,   alpha=0.75, label="Capex", zorder=3)

    ax.axvline(n_hist - 0.5, color=GRAY, linestyle="--", alpha=0.6, linewidth=1)
    ax.text(n_hist - 0.45, max(fcf_all+cap_all)*1.12, "Projected →",
            color=GRAY, fontsize=8)

    # FCF conversion rate line
    conv_ax = ax.twinx()
    conv_ax.set_facecolor(NAVY)
    conv_rates = [f/(e/1000) * 100
                  for f, e in zip(fcf_all, [v/1000 for v in (EBITDA_H+EBITDA_P)])]
    conv_ax.plot(x, conv_rates, color=AMBER, marker="o", linewidth=2, markersize=5,
                 label="FCF/EBITDA %", zorder=4)
    for xi, cv in zip(x, conv_rates):
        conv_ax.text(xi, cv + 1, f"{cv:.0f}%", ha="center", va="bottom",
                    color=AMBER, fontsize=7.5)
    conv_ax.set_ylabel("FCF Conversion (FCF/EBITDA %)", color=AMBER)
    conv_ax.tick_params(axis="y", colors=AMBER, labelsize=8)
    conv_ax.spines["right"].set_edgecolor(AMBER)
    conv_ax.set_ylim(0, 100)

    ax.set_xticks(x)
    ax.set_xticklabels(all_y, rotation=15, fontsize=8)
    ax.set_ylabel("$B", color=WHITE)
    ax.set_title("FCF vs. Capex & FCF Conversion  |  AI Capex Surge Evident",
                 color=WHITE, fontsize=11, fontweight="bold", pad=8)
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"${v:.0f}B"))
    ax.legend(loc="upper left", facecolor=NAVY, labelcolor=WHITE, fontsize=9)
    ax.set_ylim(0, max(fcf_all+cap_all)*1.25)

    add_watermark(fig)
    save(fig, "chart_05_fcf_capex_trend.png")

# ═══════════════════════════════════════════════════════════════════════════
# CHART 06 — EPS History + Projections
# ═══════════════════════════════════════════════════════════════════════════
def chart_06():
    fig, ax = plt.subplots(figsize=(12, 5))
    apply_style(fig, ax)

    all_eps = EPS_H + EPS_P
    all_y   = ALL_YEARS_REV
    n_hist  = len(HIST_YEARS)
    x = np.arange(len(all_y))

    ax.plot(x[:n_hist], all_eps[:n_hist], color=BLUE, marker="o",
            linewidth=2.5, markersize=7, label="Actual EPS", zorder=4)
    ax.plot(x[n_hist-1:], all_eps[n_hist-1:], color=LIGHT_BLUE, marker="s",
            linewidth=2, markersize=6, linestyle="--", label="Projected EPS (Base)", zorder=4)
    ax.fill_between(x[:n_hist], all_eps[:n_hist], alpha=0.15, color=BLUE)

    for xi, eps in zip(x, all_eps):
        ax.text(xi, eps + 0.3, f"${eps:.2f}", ha="center", va="bottom",
               color=WHITE, fontsize=8.5, fontweight="bold")

    ax.axvline(n_hist - 0.5, color=GRAY, linestyle="--", alpha=0.6, linewidth=1)
    ax.set_xticks(x)
    ax.set_xticklabels(all_y, rotation=15, fontsize=9)
    ax.set_ylabel("EPS (USD)", color=WHITE)
    ax.set_title("MSFT Earnings Per Share  |  Historical & Projected",
                 color=WHITE, fontsize=11, fontweight="bold", pad=8)
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"${v:.0f}"))
    ax.legend(facecolor=NAVY, labelcolor=WHITE, fontsize=9)
    ax.set_ylim(0, max(all_eps) * 1.2)

    # 5-yr EPS CAGR
    cagr = (EPS_H[-1]/EPS_H[0])**(1/(len(EPS_H)-1)) - 1
    ax.text(0.98, 0.05, f"Hist. EPS CAGR: +{cagr*100:.1f}%",
            ha="right", va="bottom", color=GOLD, fontsize=9, fontweight="bold",
            transform=ax.transAxes)

    add_watermark(fig)
    save(fig, "chart_06_eps_history_proj.png")

# ═══════════════════════════════════════════════════════════════════════════
# CHART 07 — EBITDA Margin Expansion
# ═══════════════════════════════════════════════════════════════════════════
def chart_07():
    fig, ax = plt.subplots(figsize=(12, 5))
    apply_style(fig, ax)

    all_margins = [m*100 for m in EBITDA_MARGIN_H + EBITDA_MARGIN_P]
    all_y = ALL_YEARS_REV
    n_hist = len(HIST_YEARS)
    x = np.arange(len(all_y))

    colors = [GREEN]*n_hist + ["#86EFAC"]*(len(all_y)-n_hist)
    bars = ax.bar(x, all_margins, color=colors, alpha=0.85, width=0.6, zorder=3)

    for bar, m in zip(bars, all_margins):
        ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.3,
               f"{m:.1f}%", ha="center", va="bottom", color=WHITE,
               fontsize=8.5, fontweight="bold")

    ax.axhline(np.mean([m*100 for m in EBITDA_MARGIN_H]), color=AMBER,
               linestyle="--", linewidth=1.5, label=f"5-yr avg {np.mean([m*100 for m in EBITDA_MARGIN_H]):.1f}%")
    ax.axvline(n_hist - 0.5, color=GRAY, linestyle="--", alpha=0.6, linewidth=1)
    ax.text(n_hist - 0.45, min(all_margins)*0.98, "Projected →",
            color=GRAY, fontsize=8)

    ax.set_xticks(x)
    ax.set_xticklabels(all_y, rotation=15, fontsize=9)
    ax.set_ylabel("EBITDA Margin (%)", color=WHITE)
    ax.set_title("EBITDA Margin Expansion  |  +919bp in 5 Years",
                 color=WHITE, fontsize=11, fontweight="bold", pad=8)
    ax.set_ylim(40, 70)
    ax.legend(facecolor=NAVY, labelcolor=WHITE, fontsize=9)

    # Expansion annotation
    expansion = (EBITDA_MARGIN_H[-1] - EBITDA_MARGIN_H[0]) * 10000
    ax.text(0.98, 0.05, f"5-yr expansion: +{expansion:.0f}bp",
            ha="right", va="bottom", color=GOLD, fontsize=9, fontweight="bold",
            transform=ax.transAxes)

    add_watermark(fig)
    save(fig, "chart_07_ebitda_margin_expansion.png")

# ═══════════════════════════════════════════════════════════════════════════
# CHART 08 — Segment Revenue Mix (pie chart evolution)
# ═══════════════════════════════════════════════════════════════════════════
def chart_08():
    fig, ax = plt.subplots(figsize=(9, 7))
    fig.patch.set_facecolor(DARK_NAVY)
    ax.set_facecolor(DARK_NAVY)

    segs = bm["revenue_segments"]
    labels = ["Productivity &\nBusiness Processes", "Intelligent\nCloud", "More Personal\nComputing"]
    vals   = [s["revenue_mm"] for s in segs]
    pcts   = [s["pct_of_total"]*100 for s in segs]
    colors = [BLUE, GREEN, AMBER]
    explode = (0.03, 0.03, 0.03)

    wedges, texts, autotexts = ax.pie(
        vals, labels=None, colors=colors, autopct="%1.0f%%",
        startangle=90, explode=explode, pctdistance=0.75,
        wedgeprops=dict(linewidth=2, edgecolor=DARK_NAVY)
    )
    for at, color in zip(autotexts, colors):
        at.set_color(WHITE)
        at.set_fontweight("bold")
        at.set_fontsize(13)

    # Custom legend
    legend_labels = [f"{l.replace(chr(10), ' ')} | ${v/1000:.1f}B | +{segs[i]['growth_rate_yoy']*100:.0f}% YoY"
                     for i, (l, v) in enumerate(zip(labels, vals))]
    patches = [mpatches.Patch(color=c, label=l) for c, l in zip(colors, legend_labels)]
    ax.legend(handles=patches, loc="lower center", bbox_to_anchor=(0.5, -0.12),
              ncol=1, facecolor=NAVY, labelcolor=WHITE, fontsize=9, framealpha=0.9)

    ax.set_title("Revenue by Business Segment  |  FY2025: $281.7B",
                 color=WHITE, fontsize=12, fontweight="bold", pad=15)

    add_watermark(fig)
    save(fig, "chart_08_segment_mix_pie.png")

# ═══════════════════════════════════════════════════════════════════════════
# CHART 09 — ROIC & ROE Trends
# ═══════════════════════════════════════════════════════════════════════════
def chart_09():
    fig, ax = plt.subplots(figsize=(11, 5))
    apply_style(fig, ax)

    roic_vals = [0.3735, 0.3546, 0.2857, 0.2657, 0.2392]
    roe_vals  = [0.4708, 0.4715, 0.3882, 0.3713, 0.3328]
    wacc_base = 0.0914

    x = np.arange(len(YEARS_HIST))
    ax.plot(x, [r*100 for r in roic_vals], color=BLUE, marker="o", linewidth=2.5,
            markersize=7, label="ROIC", zorder=4)
    ax.plot(x, [r*100 for r in roe_vals], color=GREEN, marker="s", linewidth=2.5,
            markersize=7, label="ROE", zorder=4)
    ax.axhline(wacc_base*100, color=RED, linestyle="--", linewidth=1.8,
               label=f"WACC {wacc_base*100:.1f}% (base)", zorder=3)

    for xi, ri, rei in zip(x, roic_vals, roe_vals):
        ax.text(xi, ri*100 + 0.8, f"{ri*100:.0f}%", ha="center", va="bottom",
               color=WHITE, fontsize=8)
        ax.text(xi, rei*100 + 0.8, f"{rei*100:.0f}%", ha="center", va="bottom",
               color=WHITE, fontsize=8)

    # ROIC-WACC spread annotation
    spread = (roic_vals[-1] - wacc_base) * 100
    ax.annotate(f"ROIC-WACC spread: +{spread:.0f}bp",
                xy=(4, roic_vals[-1]*100), xytext=(3, roic_vals[-1]*100 + 8),
                color=GOLD, fontsize=9, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=GOLD, lw=1.2))

    ax.set_xticks(x)
    ax.set_xticklabels(YEARS_HIST, fontsize=9)
    ax.set_ylabel("Return (%)", color=WHITE)
    ax.set_title("ROIC & ROE vs. WACC  |  Economic Value Creation Confirmed",
                 color=WHITE, fontsize=11, fontweight="bold", pad=8)
    ax.set_ylim(0, 60)
    ax.legend(facecolor=NAVY, labelcolor=WHITE, fontsize=9)

    add_watermark(fig)
    save(fig, "chart_09_roic_roe_trend.png")

# ═══════════════════════════════════════════════════════════════════════════
# CHART 10 — Leverage & Balance Sheet
# ═══════════════════════════════════════════════════════════════════════════
def chart_10():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))
    apply_style(fig, [ax1, ax2])

    # Net debt/EBITDA trend
    nd_ebitda = [-0.61, -0.59, -0.67, 0.39, 0.02]
    x = np.arange(len(YEARS_HIST))
    colors = [GREEN if v < 0 else AMBER for v in nd_ebitda]
    bars = ax1.bar(x, nd_ebitda, color=colors, alpha=0.85, width=0.5, zorder=3)
    ax1.axhline(0, color=WHITE, linewidth=1, alpha=0.5)
    ax1.axhline(2.0, color=RED, linestyle="--", linewidth=1.5, alpha=0.7,
                label="Concern threshold (2.0x)")
    for bar, val in zip(bars, nd_ebitda):
        ax1.text(bar.get_x()+bar.get_width()/2,
                 bar.get_height() + (0.03 if val >= 0 else -0.07),
                 f"{val:.2f}x", ha="center", va="bottom", color=WHITE,
                 fontsize=9, fontweight="bold")
    ax1.set_xticks(x)
    ax1.set_xticklabels(YEARS_HIST, fontsize=9)
    ax1.set_ylabel("Net Debt / EBITDA (x)", color=WHITE)
    ax1.set_title("Leverage — Net Debt / EBITDA", color=WHITE, fontsize=10, pad=8)
    ax1.legend(facecolor=NAVY, labelcolor=WHITE, fontsize=8)
    ax1.set_ylim(-1.0, 2.5)
    ax1.text(0.05, 0.95, "FY2024 spike:\nActivision acquisition",
             transform=ax1.transAxes, color=AMBER, fontsize=7.5, va="top")

    # Capital allocation waterfall FY2025
    categories = ["CFO\n$136B", "Capex\n-$65B", "FCF\n$72B", "Dividends\n-$24B",
                  "Buybacks\n-$18B", "Acquisitions\n-$6B"]
    values     = [136162, -64551, 71611, -24082, -18420, -5978]
    colors_w   = [BLUE, RED, GREEN, AMBER, AMBER, GRAY]
    x2 = np.arange(len(categories))
    ax2.bar(x2, [abs(v)/1000 for v in values], color=colors_w, alpha=0.85, width=0.5, zorder=3)
    for xi, val in zip(x2, values):
        sign = "+" if val > 0 else ""
        ax2.text(xi, abs(val)/1000 + 1, f"{sign}${abs(val)/1000:.0f}B",
                ha="center", va="bottom", color=WHITE, fontsize=7.5, fontweight="bold")

    ax2.set_xticks(x2)
    ax2.set_xticklabels(categories, fontsize=7.5)
    ax2.set_ylabel("$B", color=WHITE)
    ax2.set_title("FY2025 Capital Allocation Waterfall", color=WHITE, fontsize=10, pad=8)
    ax2.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"${v:.0f}B"))

    fig.suptitle("Microsoft — Balance Sheet & Capital Allocation",
                 color=WHITE, fontsize=12, fontweight="bold", y=1.01)
    fig.tight_layout(pad=2)
    add_watermark(fig)
    save(fig, "chart_10_leverage_capex_allocation.png")

# ═══════════════════════════════════════════════════════════════════════════
# CHART 11 — Peer Comparison
# ═══════════════════════════════════════════════════════════════════════════
def chart_11():
    peers_data = peers_raw.get("peers", [])
    if not peers_data:
        print("  WARN No peer data, skipping chart_11")
        return

    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    apply_style(fig, list(axes))

    tickers = [p["ticker"] for p in peers_data]
    ev_ebitda = [p.get("ev_ebitda") or 0 for p in peers_data]
    pe_ratio  = [p.get("pe_ratio") or 0 for p in peers_data]
    rev_growth= [p.get("revenue_growth_yoy", 0)*100 for p in peers_data]
    ebitda_m  = [p.get("ebitda_margin", 0)*100 for p in peers_data]

    x = np.arange(len(tickers))
    w = 0.6

    def peer_bar(ax, vals, title, ylabel, fmt="x", highlight="MSFT"):
        clrs = [GOLD if t == highlight else BLUE for t in tickers]
        bars = ax.bar(x, vals, color=clrs, alpha=0.85, width=w, zorder=3)
        for bar, v in zip(bars, vals):
            if v:
                ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.3,
                       f"{v:.1f}{fmt}", ha="center", va="bottom", color=WHITE, fontsize=7.5)
        ax.set_xticks(x)
        ax.set_xticklabels(tickers, fontsize=8, rotation=0)
        ax.set_title(title, color=WHITE, fontsize=9, pad=6)
        ax.set_ylabel(ylabel, color=WHITE)
        med = np.median([v for v in vals if v > 0])
        ax.axhline(med, color=RED, linestyle="--", linewidth=1.2,
                   label=f"Median {med:.1f}{fmt}")
        ax.legend(facecolor=NAVY, labelcolor=WHITE, fontsize=7)

    peer_bar(axes[0], ev_ebitda, "EV/EBITDA", "Multiple (x)", "x")
    peer_bar(axes[1], pe_ratio,  "P/E Ratio", "Multiple (x)", "x")
    peer_bar(axes[2], ebitda_m,  "EBITDA Margin", "Margin (%)", "%")

    fig.suptitle("Peer Comparison — Key Valuation & Profitability Metrics",
                 color=WHITE, fontsize=12, fontweight="bold", y=1.01)
    fig.tight_layout(pad=2)
    add_watermark(fig)
    save(fig, "chart_11_peer_comparison.png")

# ═══════════════════════════════════════════════════════════════════════════
# CHART 12 — DCF Scenario Analysis
# ═══════════════════════════════════════════════════════════════════════════
def chart_12():
    fig, ax = plt.subplots(figsize=(10, 6))
    apply_style(fig, ax)

    scenarios = ["Bear (25%)", "Base (50%)", "Bull (25%)", "Weighted"]
    prices    = [
        mo["dcf"]["scenarios"]["bear"]["implied_price"],
        mo["dcf"]["scenarios"]["base"]["implied_price"],
        mo["dcf"]["scenarios"]["bull"]["implied_price"],
        mo["dcf"]["weighted_implied_price"],
    ]
    colors_s  = [RED, BLUE, GREEN, GOLD]
    x = np.arange(len(scenarios))

    bars = ax.bar(x, prices, color=colors_s, alpha=0.85, width=0.5, zorder=3)
    for bar, p in zip(bars, prices):
        ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+4,
               f"${p:.0f}", ha="center", va="bottom", color=WHITE,
               fontsize=12, fontweight="bold")

    ax.axhline(CURRENT_PRICE, color=WHITE, linestyle="--", linewidth=2,
               label=f"Current Price ${CURRENT_PRICE:.0f}", zorder=5)
    ax.axhline(TARGET_PRICE, color=AMBER, linestyle=":", linewidth=2,
               label=f"Target Price ${TARGET_PRICE:.0f}", zorder=5)

    ax.set_xticks(x)
    ax.set_xticklabels(scenarios, fontsize=10)
    ax.set_ylabel("Implied Share Price (USD)", color=WHITE)
    ax.set_title("DCF Scenario Analysis  |  UFCF-Based, Mid-Year Convention",
                 color=WHITE, fontsize=11, fontweight="bold", pad=8)
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"${v:.0f}"))
    ax.set_ylim(0, max(prices) * 1.2)
    ax.legend(facecolor=NAVY, labelcolor=WHITE, fontsize=9)

    # WACC / TG annotations
    waccs = ["9.8% / 2.0%", "9.14% / 2.5%", "8.5% / 3.0%", "Prob. Weighted"]
    for xi, wt in zip(x, waccs):
        ax.text(xi, 15, f"WACC/TG:\n{wt}", ha="center", va="bottom",
               color=GRAY, fontsize=7.5)

    add_watermark(fig)
    save(fig, "chart_12_dcf_scenarios.png")

# ═══════════════════════════════════════════════════════════════════════════
# CHART 13 — DCF Sensitivity Heatmap (MANDATORY chart_28 equivalent)
# ═══════════════════════════════════════════════════════════════════════════
def chart_13():
    fig, ax = plt.subplots(figsize=(10, 6))
    fig.patch.set_facecolor(DARK_NAVY)
    ax.set_facecolor(DARK_NAVY)

    matrix = mo["dcf"]["sensitivity"]["matrix"]
    wacc_r = [f"{w*100:.2f}%" for w in mo["dcf"]["sensitivity"]["wacc_range"]]
    tg_r   = [f"{t*100:.1f}%" for t in mo["dcf"]["sensitivity"]["tg_range"]]

    mat_arr = np.array(matrix)
    # Rows = TG (rows in matrix), Cols = WACC
    im = ax.imshow(mat_arr, cmap="RdYlGn", aspect="auto",
                   vmin=150, vmax=600)

    ax.set_xticks(range(len(wacc_r)))
    ax.set_xticklabels(wacc_r, fontsize=8.5, color=WHITE)
    ax.set_yticks(range(len(tg_r)))
    ax.set_yticklabels(tg_r, fontsize=8.5, color=WHITE)
    ax.set_xlabel("WACC →", color=WHITE, fontsize=10)
    ax.set_ylabel("← Terminal Growth Rate", color=WHITE, fontsize=10)
    ax.set_title("DCF Sensitivity — Implied Share Price ($)\n[Green = Higher Value | Red = Lower Value]",
                 color=WHITE, fontsize=11, fontweight="bold", pad=10)

    for i in range(len(tg_r)):
        for j in range(len(wacc_r)):
            val = mat_arr[i, j]
            # Highlight base case and current price area
            is_base = (abs(val - mo["dcf"]["scenarios"]["base"]["implied_price"]) < 5)
            fontw = "bold" if is_base else "normal"
            border = "►" if is_base else ""
            ax.text(j, i, f"{border}${val:.0f}", ha="center", va="center",
                   color=DARK_NAVY if val > 350 else WHITE,
                   fontsize=8.5, fontweight=fontw)

    # Highlight current price row/col
    ax.axhline(2 - 0.5, color=WHITE, linewidth=0.5, alpha=0.3)
    ax.axvline(3 - 0.5, color=WHITE, linewidth=0.5, alpha=0.3)

    cbar = fig.colorbar(im, ax=ax, fraction=0.04, pad=0.04)
    cbar.ax.yaxis.set_tick_params(color=WHITE, labelsize=8)
    plt.setp(cbar.ax.yaxis.get_ticklabels(), color=WHITE)
    cbar.set_label("Implied Price ($)", color=WHITE)

    add_watermark(fig)
    save(fig, "chart_13_dcf_sensitivity_heatmap.png")

# ═══════════════════════════════════════════════════════════════════════════
# CHART 14 — Valuation Football Field (MANDATORY)
# ═══════════════════════════════════════════════════════════════════════════
def chart_14():
    fig, ax = plt.subplots(figsize=(12, 6))
    fig.patch.set_facecolor(DARK_NAVY)
    ax.set_facecolor(DARK_NAVY)
    ax.tick_params(colors=WHITE, labelsize=9)
    ax.xaxis.label.set_color(WHITE)
    ax.title.set_color(WHITE)
    ax.grid(axis="x", color=GRAY, alpha=0.25, linewidth=0.5)
    for spine in ax.spines.values():
        spine.set_edgecolor(GRAY)

    methods = [
        ("DCF — Bear Case",     191,  191,  RED,        0.25),
        ("DCF — Base Case",     353,  353,  BLUE,       0.50),
        ("DCF — Bull Case",     530,  530,  GREEN,      0.25),
        ("DCF (Prob. Weighted)", 357, 357,  GOLD,       1.00),
        ("Comps — EV/Revenue",  258,  258,  GRAY,       0.05),
        ("Comps — P/E",         412,  412,  LIGHT_BLUE, 0.20),
        ("Comps — EV/EBITDA",   449,  449,  "#34D399",  0.30),
        ("Blended Target",      390,  390,  AMBER,      1.00),
    ]

    y_pos = range(len(methods))
    for i, (label, lo, hi, color, wt) in enumerate(methods):
        bar_height = 0.5 + wt * 0.3
        # Draw range bar (with small jitter for single-point)
        ax.barh(i, hi - lo + 5, left=lo - 2.5, height=bar_height,
                color=color, alpha=0.8, zorder=3)
        ax.text(hi + 6, i, f"${hi:.0f}", va="center", color=WHITE,
               fontsize=8.5, fontweight="bold")

    # Current price line
    ax.axvline(CURRENT_PRICE, color=WHITE, linestyle="-", linewidth=2.5,
               label=f"Current: ${CURRENT_PRICE:.0f}", zorder=6)
    ax.axvline(TARGET_PRICE, color=AMBER, linestyle="--", linewidth=2,
               label=f"Target: ${TARGET_PRICE:.0f}", zorder=6)

    ax.set_yticks(list(y_pos))
    ax.set_yticklabels([m[0] for m in methods], color=WHITE, fontsize=9)
    ax.set_xlabel("Implied Share Price (USD)", color=WHITE, fontsize=10)
    ax.set_title("Valuation Football Field  |  MSFT  |  All Methods",
                 color=WHITE, fontsize=12, fontweight="bold", pad=10)
    ax.set_xlim(100, 620)
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"${v:.0f}"))
    ax.legend(loc="lower right", facecolor=NAVY, labelcolor=WHITE, fontsize=9)

    add_watermark(fig)
    save(fig, "chart_14_valuation_football_field.png")

# ═══════════════════════════════════════════════════════════════════════════
# CHART 15 — Revenue Growth vs. Margin (Bubble Chart vs. Peers)
# ═══════════════════════════════════════════════════════════════════════════
def chart_15():
    peers_data = peers_raw.get("peers", [])
    if not peers_data:
        return

    fig, ax = plt.subplots(figsize=(11, 7))
    apply_style(fig, ax)

    for p in peers_data:
        rev_g = (p.get("revenue_growth_yoy") or 0) * 100
        em    = (p.get("ebitda_margin") or 0) * 100
        mc    = (p.get("market_cap_mm") or 100000) / 1000   # to $B
        color = GOLD if p["ticker"] == "MSFT" else BLUE
        alpha = 0.9 if p["ticker"] == "MSFT" else 0.6
        ax.scatter(rev_g, em, s=mc/3, color=color, alpha=alpha, zorder=4)
        ax.annotate(p["ticker"], (rev_g, em),
                   textcoords="offset points", xytext=(6, 3),
                   color=WHITE if p["ticker"] == "MSFT" else LIGHT_BLUE,
                   fontsize=9, fontweight="bold" if p["ticker"] == "MSFT" else "normal")

    ax.set_xlabel("Revenue Growth YoY (%)", color=WHITE, fontsize=10)
    ax.set_ylabel("EBITDA Margin (%)", color=WHITE, fontsize=10)
    ax.set_title("Growth vs. Profitability — MSFT vs. Peers\n(Bubble size = Market Cap)",
                 color=WHITE, fontsize=11, fontweight="bold", pad=8)

    # Quadrant lines
    peer_rev_g = np.median([p.get("revenue_growth_yoy", 0)*100 for p in peers_data])
    peer_em    = np.median([p.get("ebitda_margin", 0)*100 for p in peers_data])
    ax.axhline(peer_em,    color=GRAY, linestyle="--", alpha=0.5, linewidth=1)
    ax.axvline(peer_rev_g, color=GRAY, linestyle="--", alpha=0.5, linewidth=1)
    ax.text(peer_rev_g + 0.2, ax.get_ylim()[0]+2, f"Median Growth\n{peer_rev_g:.0f}%",
            color=GRAY, fontsize=7.5)

    msft_patch = mpatches.Patch(color=GOLD, label="MSFT")
    peer_patch = mpatches.Patch(color=BLUE, label="Peers")
    ax.legend(handles=[msft_patch, peer_patch], facecolor=NAVY, labelcolor=WHITE, fontsize=9)

    add_watermark(fig)
    save(fig, "chart_15_growth_vs_margin_bubble.png")

# ═══════════════════════════════════════════════════════════════════════════
# CHART 16 — EV/EBITDA Multiple History
# ═══════════════════════════════════════════════════════════════════════════
def chart_16():
    fig, ax = plt.subplots(figsize=(11, 5))
    apply_style(fig, ax)

    all_ev = EV_EBITDA_HIST + [rat["current"]["ev_ebitda"]]
    all_lbls = YEARS_HIST + ["Mar 2026"]
    x = np.arange(len(all_lbls))
    bars = ax.bar(x, all_ev, color=BLUE, alpha=0.8, width=0.5, zorder=3)
    bars[-1].set_color(AMBER)

    peer_median_ev = 18.72
    ax.axhline(peer_median_ev, color=RED, linestyle="--", linewidth=1.5,
               label=f"Peer median {peer_median_ev:.1f}x")
    avg_ev = np.mean(all_ev[:-1])
    ax.axhline(avg_ev, color=GREEN, linestyle=":", linewidth=1.5,
               label=f"5-yr avg {avg_ev:.1f}x")

    for bar, v in zip(bars, all_ev):
        ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.2,
               f"{v:.1f}x", ha="center", va="bottom", color=WHITE, fontsize=8.5, fontweight="bold")

    ax.set_xticks(x)
    ax.set_xticklabels(all_lbls, fontsize=9)
    ax.set_ylabel("EV/EBITDA (x)", color=WHITE)
    ax.set_title("MSFT EV/EBITDA Historical  |  Currently at 7% Discount to Peers",
                 color=WHITE, fontsize=11, fontweight="bold", pad=8)
    ax.set_ylim(0, max(all_ev) * 1.25)
    ax.legend(facecolor=NAVY, labelcolor=WHITE, fontsize=9)

    add_watermark(fig)
    save(fig, "chart_16_ev_ebitda_history.png")

# ═══════════════════════════════════════════════════════════════════════════
# CHART 17 — Three Scenarios (Revenue Bridge)
# ═══════════════════════════════════════════════════════════════════════════
def chart_17():
    fig, ax = plt.subplots(figsize=(12, 5))
    apply_style(fig, ax)

    years_proj = PROJ_YEARS
    # Bear: 10,9,8,7,6 revenue growth
    bear_rates  = [0.10, 0.09, 0.08, 0.07, 0.06]
    base_rates  = [0.15, 0.14, 0.13, 0.11, 0.10]
    bull_rates  = [0.18, 0.17, 0.16, 0.14, 0.12]

    base_rev = REVENUE_H[-1]
    bear_r = [base_rev * (1+r) for r in bear_rates]
    for i in range(1, len(bear_r)): bear_r[i] = bear_r[i-1] * (1+bear_rates[i])
    # recompute properly
    bear_revs, base_revs, bull_revs = [], [], []
    bv, bsv, blv = REVENUE_H[-1], REVENUE_H[-1], REVENUE_H[-1]
    for br, bsr, blr in zip(bear_rates, base_rates, bull_rates):
        bv   *= (1+br);   bear_revs.append(bv)
        bsv  *= (1+bsr);  base_revs.append(bsv)
        blv  *= (1+blr);  bull_revs.append(blv)

    x = np.arange(len(years_proj))
    ax.plot(x, [v/1000 for v in bear_revs], color=RED,  marker="v", linewidth=2,
            markersize=6, label="Bear (-10→6% growth)")
    ax.plot(x, [v/1000 for v in base_revs], color=BLUE, marker="o", linewidth=2.5,
            markersize=7, label="Base (15→10% growth)")
    ax.plot(x, [v/1000 for v in bull_revs], color=GREEN,marker="^", linewidth=2,
            markersize=6, label="Bull (18→12% growth)")

    # Fill between
    ax.fill_between(x, [v/1000 for v in bear_revs], [v/1000 for v in bull_revs],
                   alpha=0.1, color=BLUE)

    ax.set_xticks(x)
    ax.set_xticklabels(years_proj, fontsize=9)
    ax.set_ylabel("Revenue ($B)", color=WHITE)
    ax.set_title("Scenario Revenue Bridge: FY2026E–FY2030E",
                 color=WHITE, fontsize=11, fontweight="bold", pad=8)
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"${v:.0f}B"))
    ax.legend(facecolor=NAVY, labelcolor=WHITE, fontsize=9)

    add_watermark(fig)
    save(fig, "chart_17_scenario_revenue_bridge.png")

# ═══════════════════════════════════════════════════════════════════════════
# CHART 18 — Azure Growth Contribution (illustrative)
# ═══════════════════════════════════════════════════════════════════════════
def chart_18():
    fig, ax = plt.subplots(figsize=(11, 5))
    apply_style(fig, ax)

    # Azure revenue history (estimated from growth rates and segment data)
    azure_rev = [35_000, 45_200, 55_100, 69_100, 98_500]   # $M estimated
    ic_other  = [v - az for v, az in zip(
        [38800, 44000, 62500, 87464, 106265], azure_rev)]
    fy = YEARS_HIST
    x  = np.arange(len(fy))

    ax.bar(x, [v/1000 for v in azure_rev],  color=BLUE,  alpha=0.85, width=0.5, label="Azure", zorder=3)
    ax.bar(x, [v/1000 for v in ic_other],   color=GRAY,  alpha=0.7,  width=0.5,
           bottom=[v/1000 for v in azure_rev], label="Other IC", zorder=3)

    # Azure growth rate line
    az_growth_ax = ax.twinx()
    az_growth_ax.set_facecolor(NAVY)
    az_yoy = [None] + [(azure_rev[i]-azure_rev[i-1])/azure_rev[i-1]*100
                       for i in range(1, len(azure_rev))]
    az_x = [i for i in range(len(fy)) if az_yoy[i] is not None]
    az_y = [az_yoy[i] for i in az_x]
    az_growth_ax.plot(az_x, az_y, color=GOLD, marker="o", linewidth=2.5,
                      markersize=7, label="Azure YoY Growth %")
    for xi, yi in zip(az_x, az_y):
        az_growth_ax.text(xi, yi+1, f"{yi:.0f}%", ha="center", va="bottom",
                         color=GOLD, fontsize=9, fontweight="bold")
    az_growth_ax.set_ylabel("Azure Growth %", color=GOLD)
    az_growth_ax.tick_params(axis="y", colors=GOLD, labelsize=8)
    az_growth_ax.spines["right"].set_edgecolor(GOLD)
    az_growth_ax.set_ylim(0, 70)

    ax.set_xticks(x)
    ax.set_xticklabels(fy, fontsize=9)
    ax.set_ylabel("Intelligent Cloud Revenue ($B)", color=WHITE)
    ax.set_title("Azure & Intelligent Cloud Revenue  |  AI Driving Acceleration",
                 color=WHITE, fontsize=11, fontweight="bold", pad=8)
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"${v:.0f}B"))
    ax.legend(loc="upper left", facecolor=NAVY, labelcolor=WHITE, fontsize=9)

    add_watermark(fig)
    save(fig, "chart_18_azure_revenue_growth.png")

# ═══════════════════════════════════════════════════════════════════════════
# CHART 19 — Comps Valuation Comparison
# ═══════════════════════════════════════════════════════════════════════════
def chart_19():
    fig, ax = plt.subplots(figsize=(11, 6))
    apply_style(fig, ax)

    methods_comp = ["EV/EBITDA\n($448.51)", "P/E\n($412.03)", "EV/Revenue\n($257.69)"]
    impl_prices  = [
        mo["comps"]["multiples"]["ev_ebitda"]["implied_price"],
        mo["comps"]["multiples"]["pe"]["implied_price"],
        mo["comps"]["multiples"]["ev_revenue"]["implied_price"],
    ]
    peer_meds = [
        mo["comps"]["multiples"]["ev_ebitda"]["peer_median"],
        mo["comps"]["multiples"]["pe"]["peer_median"],
        mo["comps"]["multiples"]["ev_revenue"]["peer_median"],
    ]
    msft_curr = [
        mo["comps"]["multiples"]["ev_ebitda"]["msft_current"],
        mo["comps"]["multiples"]["pe"]["msft_current"],
        mo["comps"]["multiples"]["ev_revenue"]["msft_current"],
    ]

    x = np.arange(len(methods_comp))
    w = 0.3

    ax.bar(x - w/2, impl_prices, width=w, color=BLUE, alpha=0.85, label="Comps Implied Price", zorder=3)
    ax.axhline(CURRENT_PRICE, color=WHITE, linestyle="--", linewidth=2,
               label=f"Current ${CURRENT_PRICE:.0f}", zorder=5)
    ax.axhline(TARGET_PRICE, color=AMBER, linestyle=":", linewidth=2,
               label=f"Target ${TARGET_PRICE:.0f}", zorder=5)

    for xi, price in zip(x, impl_prices):
        ax.text(xi - w/2, price + 5, f"${price:.0f}", ha="center", va="bottom",
               color=WHITE, fontsize=10, fontweight="bold")

    # Multiple labels
    for xi, pm, mc in zip(x, peer_meds, msft_curr):
        ax.text(xi - w/2, 40, f"Peer: {pm:.1f}x\nMSFT: {mc:.1f}x",
               ha="center", va="bottom", color=LIGHT_BLUE, fontsize=7.5)

    ax.set_xticks(x)
    ax.set_xticklabels(methods_comp, fontsize=9)
    ax.set_ylabel("Implied Share Price (USD)", color=WHITE)
    ax.set_title("Comps-Implied Prices by Multiple  |  MSFT Discounts to EV/EBITDA & P/E Peers",
                 color=WHITE, fontsize=11, fontweight="bold", pad=8)
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"${v:.0f}"))
    ax.set_ylim(0, max(impl_prices) * 1.25)
    ax.legend(facecolor=NAVY, labelcolor=WHITE, fontsize=9)

    add_watermark(fig)
    save(fig, "chart_19_comps_implied_prices.png")

# ═══════════════════════════════════════════════════════════════════════════
# Run all charts
# ═══════════════════════════════════════════════════════════════════════════
if __name__ == "__main__":
    print("Phase 9 — Chart Generation (MSFT)")
    print("=" * 50)
    chart_01()
    chart_02()   # ← Price + P/E side by side (user request)
    chart_03()
    chart_04()
    chart_05()
    chart_06()
    chart_07()
    chart_08()
    chart_09()
    chart_10()
    chart_11()
    chart_12()
    chart_13()
    chart_14()   # ← Valuation Football Field (MANDATORY)
    chart_15()
    chart_16()
    chart_17()
    chart_18()
    chart_19()

    # Write chart index
    chart_files = sorted(CHARTS_DIR.glob("*.png"))
    index_path  = CHARTS_DIR / "chart_index.txt"
    with open(index_path, "w") as f:
        f.write(f"MSFT Chart Index — Generated {__import__('datetime').date.today()}\n")
        f.write("=" * 60 + "\n")
        for i, p in enumerate(chart_files, 1):
            f.write(f"{i:02d}. {p.name}\n")
    print(f"\nOK chart_index.txt written -- {len(chart_files)} charts total")
    print("Phase 9 Step 1 (Charts) COMPLETE")
