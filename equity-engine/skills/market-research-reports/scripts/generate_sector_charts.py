#!/usr/bin/env python3
"""
Sector Research Chart Generator

Generates 4-6 matplotlib charts from summary.json for sector research.
All charts: 300 DPI, white background, professional styling, PNG output.

Usage:
    python generate_sector_charts.py \
        --data-file data-base/sectors/real_estate/net_lease/summary.json \
        --output-dir data-base/sectors/real_estate/net_lease/charts/

    # Or with sector/sub-sector (constructs path automatically):
    python generate_sector_charts.py \
        --sector real_estate --sub-sector net_lease
"""

import argparse
import json
import os
import sys
from pathlib import Path

try:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import matplotlib.ticker as mticker
    import numpy as np
except ImportError:
    print("ERROR: matplotlib and numpy are required.")
    print("Install: pip install matplotlib numpy")
    sys.exit(1)


# -- Style constants ----------------------------------------------------------

COLORS_BLUE = ["#1a365d", "#2563eb", "#3b82f6", "#60a5fa", "#93c5fd",
               "#bfdbfe", "#dbeafe", "#eff6ff", "#c7d2fe", "#a5b4fc"]
COLOR_ACCENT = "#f59e0b"
COLOR_GRID = "#e5e7eb"
COLOR_TEXT = "#1f2937"
FONT_TITLE = 14
FONT_LABEL = 11
FONT_TICK = 9
FIG_DPI = 300


def setup_style():
    """Apply consistent chart styling."""
    plt.rcParams.update({
        "figure.facecolor": "white",
        "axes.facecolor": "white",
        "axes.grid": True,
        "axes.grid.axis": "both",
        "grid.color": COLOR_GRID,
        "grid.linewidth": 0.5,
        "grid.alpha": 0.7,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.edgecolor": "#d1d5db",
        "font.family": "sans-serif",
        "font.size": FONT_TICK,
        "axes.titlesize": FONT_TITLE,
        "axes.labelsize": FONT_LABEL,
    })


# -- Chart generators ---------------------------------------------------------

def chart_market_cap(data, output_dir):
    """Chart 1: Horizontal bar chart of competitor market caps."""
    competitors = data.get("competitors", [])
    if not competitors:
        print("  SKIP chart_01_market_cap: no competitor data")
        return

    # Sort ascending for horizontal bar (largest at top)
    competitors = sorted(competitors, key=lambda c: c.get("market_cap_bn", 0))

    names = [f"{c['name']} ({c.get('ticker', '?')})" for c in competitors]
    caps = [c.get("market_cap_bn", 0) for c in competitors]
    n = len(names)
    colors = COLORS_BLUE[:n] if n <= len(COLORS_BLUE) else COLORS_BLUE * 2

    fig, ax = plt.subplots(figsize=(10, max(4, n * 0.7)))
    bars = ax.barh(range(n), caps, color=list(reversed(colors[:n])), edgecolor="white", height=0.6)

    ax.set_yticks(range(n))
    ax.set_yticklabels(names, fontsize=FONT_TICK)
    ax.set_xlabel("Market Cap ($B)", fontsize=FONT_LABEL)
    ax.set_title("Market Capitalization Comparison", fontsize=FONT_TITLE, fontweight="bold", pad=15)

    # Value labels on bars
    for bar, val in zip(bars, caps):
        ax.text(bar.get_width() + max(caps) * 0.01, bar.get_y() + bar.get_height() / 2,
                f"${val:.1f}B", va="center", fontsize=FONT_TICK, color=COLOR_TEXT)

    ax.set_xlim(0, max(caps) * 1.15)
    plt.tight_layout()

    path = os.path.join(output_dir, "chart_01_market_cap.png")
    fig.savefig(path, dpi=FIG_DPI, bbox_inches="tight")
    plt.close(fig)
    print(f"  OK chart_01_market_cap.png")


def chart_porter_five_forces(data, output_dir):
    """Chart 2: Radar/spider chart for Porter's Five Forces."""
    porter = data.get("porter_five_forces", {})
    if not porter:
        print("  SKIP chart_04_porter_five_forces: no porter data")
        return

    labels = ["Rivalry", "New Entrants", "Substitutes", "Buyer Power", "Supplier Power"]
    keys = ["rivalry", "new_entrants", "substitutes", "buyer_power", "supplier_power"]
    values = [porter.get(k, {}).get("score", 2.5) for k in keys]

    # Close the polygon
    angles = np.linspace(0, 2 * np.pi, len(labels), endpoint=False).tolist()
    values_plot = values + [values[0]]
    angles_plot = angles + [angles[0]]

    fig, ax = plt.subplots(figsize=(8, 8), subplot_kw=dict(polar=True))

    # Grid styling
    ax.set_theta_offset(np.pi / 2)
    ax.set_theta_direction(-1)
    ax.set_rlabel_position(0)
    ax.set_yticks([1, 2, 3, 4, 5])
    ax.set_yticklabels(["1", "2", "3", "4", "5"], fontsize=FONT_TICK, color="#9ca3af")
    ax.set_ylim(0, 5)

    # Plot
    ax.plot(angles_plot, values_plot, "o-", linewidth=2, color=COLORS_BLUE[1], markersize=8)
    ax.fill(angles_plot, values_plot, alpha=0.15, color=COLORS_BLUE[1])

    # Labels
    ax.set_xticks(angles)
    label_texts = []
    for i, (label, key) in enumerate(zip(labels, keys)):
        rating = porter.get(key, {}).get("rating", "?")
        label_texts.append(f"{label}\n({rating})")
    ax.set_xticklabels(label_texts, fontsize=FONT_LABEL, fontweight="bold")

    ax.set_title("Porter's Five Forces", fontsize=FONT_TITLE, fontweight="bold", pad=30)

    plt.tight_layout()
    path = os.path.join(output_dir, "chart_04_porter_five_forces.png")
    fig.savefig(path, dpi=FIG_DPI, bbox_inches="tight")
    plt.close(fig)
    print(f"  OK chart_04_porter_five_forces.png")


def chart_key_metrics(data, output_dir):
    """Chart 3: Key operating metrics comparison (sector-specific)."""
    competitors = data.get("competitors", [])
    key_metrics = data.get("key_metrics", {})
    if not competitors:
        print("  SKIP chart_03: no competitor data")
        return

    # Detect available metrics from competitor data
    # Try occupancy (REIT), then revenue growth, then generic
    sample = competitors[0]

    if "occupancy_pct" in sample:
        # REIT-style: occupancy + property count
        _chart_reit_metrics(competitors, key_metrics, output_dir)
    elif "revenue_bn" in sample and "growth_pct" in sample:
        _chart_growth_metrics(competitors, output_dir)
    else:
        # Generic: just show market cap as a fallback bar chart
        print("  SKIP chart_03: no sector-specific metrics found in competitor data")
        return


def _chart_reit_metrics(competitors, key_metrics, output_dir):
    """REIT-specific: cap rates or occupancy comparison."""
    competitors = sorted(competitors, key=lambda c: c.get("market_cap_bn", 0), reverse=True)
    names = [c.get("ticker", c["name"][:6]) for c in competitors]
    occupancy = [c.get("occupancy_pct", 0) for c in competitors]

    fig, ax = plt.subplots(figsize=(10, 5))

    x = np.arange(len(names))
    bars = ax.bar(x, occupancy, width=0.5, color=COLORS_BLUE[1], edgecolor="white")

    # Sector average line
    avg = key_metrics.get("sector_avg_occupancy_pct", sum(occupancy) / len(occupancy) if occupancy else 0)
    if avg > 0:
        ax.axhline(y=avg, color=COLOR_ACCENT, linestyle="--", linewidth=1.5, label=f"Sector Avg: {avg:.1f}%")
        ax.legend(fontsize=FONT_TICK)

    ax.set_xticks(x)
    ax.set_xticklabels(names, fontsize=FONT_LABEL, fontweight="bold")
    ax.set_ylabel("Occupancy (%)", fontsize=FONT_LABEL)
    ax.set_title("Occupancy Rate Comparison", fontsize=FONT_TITLE, fontweight="bold", pad=15)

    # Narrow y-axis to show differences (e.g. 96-100% not 0-100%)
    min_val = min(occupancy) if occupancy else 95
    ax.set_ylim(max(0, min_val - 2), 100.5)

    # Value labels
    for bar, val in zip(bars, occupancy):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.1,
                f"{val:.1f}%", ha="center", va="bottom", fontsize=FONT_TICK)

    plt.tight_layout()
    path = os.path.join(output_dir, "chart_03_key_metrics.png")
    fig.savefig(path, dpi=FIG_DPI, bbox_inches="tight")
    plt.close(fig)
    print(f"  OK chart_03_key_metrics.png (occupancy)")


def _chart_growth_metrics(competitors, output_dir):
    """Growth sector: revenue growth comparison."""
    competitors = sorted(competitors, key=lambda c: c.get("market_cap_bn", 0), reverse=True)
    names = [c.get("ticker", c["name"][:6]) for c in competitors]
    growth = [c.get("growth_pct", 0) for c in competitors]

    fig, ax = plt.subplots(figsize=(10, 5))
    x = np.arange(len(names))
    colors = [COLORS_BLUE[1] if g >= 0 else "#ef4444" for g in growth]
    bars = ax.bar(x, growth, width=0.5, color=colors, edgecolor="white")

    ax.set_xticks(x)
    ax.set_xticklabels(names, fontsize=FONT_LABEL, fontweight="bold")
    ax.set_ylabel("Revenue Growth (%)", fontsize=FONT_LABEL)
    ax.set_title("Revenue Growth Comparison", fontsize=FONT_TITLE, fontweight="bold", pad=15)
    ax.axhline(y=0, color="#6b7280", linewidth=0.8)

    for bar, val in zip(bars, growth):
        offset = 0.3 if val >= 0 else -0.8
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + offset,
                f"{val:.1f}%", ha="center", fontsize=FONT_TICK)

    plt.tight_layout()
    path = os.path.join(output_dir, "chart_03_key_metrics.png")
    fig.savefig(path, dpi=FIG_DPI, bbox_inches="tight")
    plt.close(fig)
    print(f"  OK chart_03_key_metrics.png (growth)")


def chart_yield_vs_growth(data, output_dir):
    """Chart 4: Scatter plot positioning competitors on yield vs growth."""
    competitors = data.get("competitors", [])
    peer_pos = data.get("peer_positioning", {})
    if not competitors or len(competitors) < 3:
        print("  SKIP chart_06_yield_vs_growth: insufficient competitor data")
        return

    # Try to extract yield and growth from competitor data or peer_positioning
    # This chart may need manually provided data; generate a placeholder if missing
    # For now, use market_cap as bubble size and position by index

    fig, ax = plt.subplots(figsize=(10, 7))

    # If competitors have dividend_yield and affo_growth, use them
    has_yield_growth = all("dividend_yield_pct" in c and "affo_growth_pct" in c for c in competitors)

    if has_yield_growth:
        for i, c in enumerate(competitors):
            x = c["affo_growth_pct"]
            y = c["dividend_yield_pct"]
            size = max(c.get("market_cap_bn", 5) * 15, 100)
            ax.scatter(x, y, s=size, color=COLORS_BLUE[min(i, len(COLORS_BLUE) - 1)],
                       alpha=0.7, edgecolors="white", linewidth=1.5, zorder=3)
            ax.annotate(c.get("ticker", c["name"][:5]),
                        (x, y), textcoords="offset points", xytext=(8, 8),
                        fontsize=FONT_LABEL, fontweight="bold", color=COLOR_TEXT)
        ax.set_xlabel("AFFO Growth (%)", fontsize=FONT_LABEL)
        ax.set_ylabel("Dividend Yield (%)", fontsize=FONT_LABEL)
    else:
        # Fallback: use market cap as x, index as y (simple positioning)
        for i, c in enumerate(competitors):
            x = c.get("market_cap_bn", 5)
            y = i + 1
            size = max(x * 10, 100)
            ax.scatter(x, y, s=size, color=COLORS_BLUE[min(i, len(COLORS_BLUE) - 1)],
                       alpha=0.7, edgecolors="white", linewidth=1.5, zorder=3)
            ax.annotate(f"{c.get('ticker', '?')} - {c.get('positioning', '')[:40]}",
                        (x, y), textcoords="offset points", xytext=(10, 0),
                        fontsize=FONT_TICK, color=COLOR_TEXT)
        ax.set_xlabel("Market Cap ($B)", fontsize=FONT_LABEL)
        ax.set_ylabel("Competitive Tier", fontsize=FONT_LABEL)

    ax.set_title("Competitive Positioning", fontsize=FONT_TITLE, fontweight="bold", pad=15)
    plt.tight_layout()

    path = os.path.join(output_dir, "chart_06_yield_vs_growth.png")
    fig.savefig(path, dpi=FIG_DPI, bbox_inches="tight")
    plt.close(fig)
    print(f"  OK chart_06_yield_vs_growth.png")


def chart_property_count(data, output_dir):
    """Optional Chart 5: Property/store count comparison (REITs, retail)."""
    competitors = data.get("competitors", [])
    if not competitors or not any("properties" in c for c in competitors):
        return  # Skip silently if not applicable

    competitors = sorted(competitors, key=lambda c: c.get("properties", 0))
    names = [f"{c.get('ticker', '?')}" for c in competitors]
    counts = [c.get("properties", 0) for c in competitors]

    if max(counts) == 0:
        return

    n = len(names)
    fig, ax = plt.subplots(figsize=(10, max(4, n * 0.7)))
    bars = ax.barh(range(n), counts, color=COLORS_BLUE[2], edgecolor="white", height=0.6)

    ax.set_yticks(range(n))
    ax.set_yticklabels(names, fontsize=FONT_LABEL, fontweight="bold")
    ax.set_xlabel("Number of Properties", fontsize=FONT_LABEL)
    ax.set_title("Portfolio Size Comparison", fontsize=FONT_TITLE, fontweight="bold", pad=15)

    ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, p: f"{x:,.0f}"))

    for bar, val in zip(bars, counts):
        ax.text(bar.get_width() + max(counts) * 0.01, bar.get_y() + bar.get_height() / 2,
                f"{val:,}", va="center", fontsize=FONT_TICK, color=COLOR_TEXT)

    ax.set_xlim(0, max(counts) * 1.15)
    plt.tight_layout()

    path = os.path.join(output_dir, "chart_02_property_count.png")
    fig.savefig(path, dpi=FIG_DPI, bbox_inches="tight")
    plt.close(fig)
    print(f"  OK chart_02_property_count.png")


# -- Main ---------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(description="Generate sector research charts from summary.json")
    parser.add_argument("--data-file", type=str, help="Path to summary.json")
    parser.add_argument("--output-dir", type=str, help="Output directory for charts")
    parser.add_argument("--sector", type=str, help="Sector name (alternative to --data-file)")
    parser.add_argument("--sub-sector", type=str, help="Sub-sector name (alternative to --data-file)")
    args = parser.parse_args()

    # Resolve paths
    if args.data_file:
        data_file = args.data_file
    elif args.sector and args.sub_sector:
        data_file = f"data-base/sectors/{args.sector}/{args.sub_sector}/summary.json"
    else:
        parser.error("Provide either --data-file or both --sector and --sub-sector")

    if args.output_dir:
        output_dir = args.output_dir
    elif args.sector and args.sub_sector:
        output_dir = f"data-base/sectors/{args.sector}/{args.sub_sector}/charts/"
    else:
        output_dir = os.path.join(os.path.dirname(data_file), "charts")

    # Load data
    if not os.path.exists(data_file):
        print(f"ERROR: Data file not found: {data_file}")
        sys.exit(1)

    with open(data_file, "r", encoding="utf-8") as f:
        data = json.load(f)

    # Create output dir
    os.makedirs(output_dir, exist_ok=True)

    print(f"Generating charts for: {data.get('sector', 'Unknown Sector')}")
    print(f"  Data file: {data_file}")
    print(f"  Output dir: {output_dir}")
    print()

    # Setup style
    setup_style()

    # Generate charts
    chart_market_cap(data, output_dir)
    chart_property_count(data, output_dir)  # Optional, REIT-specific
    chart_key_metrics(data, output_dir)
    chart_porter_five_forces(data, output_dir)
    chart_yield_vs_growth(data, output_dir)

    # Count generated
    pngs = [f for f in os.listdir(output_dir) if f.endswith(".png")]
    print(f"\nDone. Generated {len(pngs)} charts in {output_dir}")

    if len(pngs) < 4:
        print("WARNING: Fewer than 4 charts generated. Check data completeness.")
        sys.exit(1)


if __name__ == "__main__":
    main()
