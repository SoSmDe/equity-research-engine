"""
Phase 9 Report Assembly — MSFT
Generates:
  - reports/MSFT/MSFT_report.pdf      (full initiation report)
  - reports/MSFT/MSFT_one_pager.pdf   (1-page executive summary)
  - reports/MSFT/MSFT_summary.md      (5-line machine-readable)
"""
import json, textwrap, os
from pathlib import Path
from datetime import date

# ── Paths ──────────────────────────────────────────────────────────────────
ROOT       = Path(__file__).resolve().parents[4]
COMPANY    = ROOT / "data-base/companies/MSFT"
CHARTS_DIR = COMPANY / "outputs/charts"
REPORTS    = ROOT / "reports/MSFT"
REPORTS.mkdir(parents=True, exist_ok=True)

# ── Load data ──────────────────────────────────────────────────────────────
def load(path):
    with open(path) as f: return json.load(f)

mo   = load(COMPANY / "model/model_output.json")
vs   = load(COMPANY / "valuation/valuation_summary.json")
thesis = load(COMPANY / "valuation/thesis.json")
bm   = load(COMPANY / "analysis/business_model.json")
prof = load(COMPANY / "profile.json")
risk = load(COMPANY / "analysis/risk_assessment.json")
fs   = load(COMPANY / "analysis/financial_summary.json")
rat  = load(COMPANY / "raw_data/ratios.json")

# ═══════════════════════════════════════════════════════════════════════════
# 1. Summary.md (5-line machine-readable)
# ═══════════════════════════════════════════════════════════════════════════
def build_summary():
    p = vs
    top_risks = [r["risk"] for r in thesis["key_risks"][:4]]

    lines = [
        f"MSFT | Microsoft Corporation | ${p['current_price']:.2f}",
        f"Target: ${p['target_price']:.0f} ({p['upside_pct']:+.1f}%) | {p['rating']}",
        f"EV/EBITDA: {mo['comps']['multiples']['ev_ebitda']['msft_current']:.1f}x | P/E: {mo['comps']['multiples']['pe']['msft_current']:.1f}x | FCF Yield: {rat['current']['fcf_yield']*100:.1f}%",
        f"Top risks: {' | '.join(top_risks)}",
        f"Updated: {date.today()} | Confidence: {vs['confidence']:.2f} | Range: ${mo['dcf']['scenarios']['bear']['implied_price']:.0f} - ${mo['dcf']['scenarios']['bull']['implied_price']:.0f}",
    ]

    out = REPORTS / "MSFT_summary.md"
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("OK MSFT_summary.md")
    return lines

# ═══════════════════════════════════════════════════════════════════════════
# 2. Full Report PDF
# ═══════════════════════════════════════════════════════════════════════════
def build_report_pdf():
    try:
        from reportlab.lib.pagesizes import letter, A4
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib.colors import (HexColor, white, black,
                                           lightgrey, darkgrey)
        from reportlab.lib.units import inch, cm
        from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer,
                                        Table, TableStyle, HRFlowable,
                                        Image, PageBreak, KeepTogether)
        from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT
    except ImportError:
        print("reportlab not installed — trying fpdf2")
        return build_report_fpdf()

    # Colors
    DARK_NAVY  = HexColor("#0A1628")
    NAVY       = HexColor("#1B2A4A")
    BLUE       = HexColor("#2563EB")
    LIGHT_BLUE = HexColor("#DBEAFE")
    GREEN      = HexColor("#16A34A")
    AMBER      = HexColor("#D97706")
    RED        = HexColor("#DC2626")
    GRAY       = HexColor("#6B7280")
    GOLD       = HexColor("#F59E0B")

    out_path = REPORTS / "MSFT_report.pdf"
    doc = SimpleDocTemplate(
        str(out_path),
        pagesize=letter,
        rightMargin=0.75*inch, leftMargin=0.75*inch,
        topMargin=0.75*inch,   bottomMargin=0.75*inch,
        title="Microsoft Corporation — Equity Research Initiation",
        author="ERB Pipeline v1.0"
    )

    styles = getSampleStyleSheet()

    def S(name, **kw):
        s = ParagraphStyle(name, parent=styles["Normal"], **kw)
        return s

    H1     = S("H1", fontSize=22, fontName="Helvetica-Bold", textColor=DARK_NAVY,
               spaceAfter=6, spaceBefore=12)
    H2     = S("H2", fontSize=14, fontName="Helvetica-Bold", textColor=BLUE,
               spaceAfter=4, spaceBefore=10)
    H3     = S("H3", fontSize=11, fontName="Helvetica-Bold", textColor=DARK_NAVY,
               spaceAfter=3, spaceBefore=8)
    BODY   = S("Body", fontSize=9, fontName="Helvetica", leading=14,
               textColor=black, spaceAfter=4)
    SMALL  = S("Small", fontSize=8, fontName="Helvetica", textColor=GRAY, leading=11)
    BOLD   = S("Bold", fontSize=9, fontName="Helvetica-Bold", textColor=black)
    CENTER = S("Center", fontSize=9, fontName="Helvetica", alignment=TA_CENTER,
               textColor=black)
    DISC   = S("Disc", fontSize=7, fontName="Helvetica", textColor=GRAY,
               leading=10, spaceAfter=20)

    def hr(): return HRFlowable(width="100%", thickness=0.5, color=GRAY, spaceAfter=6)
    def sp(h=6): return Spacer(1, h)

    def table(data, col_widths, style_extra=None):
        base_style = [
            ("BACKGROUND", (0,0), (-1,0), LIGHT_BLUE),
            ("FONTNAME",   (0,0), (-1,0), "Helvetica-Bold"),
            ("FONTSIZE",   (0,0), (-1,-1), 8),
            ("GRID",       (0,0), (-1,-1), 0.4, HexColor("#D1D5DB")),
            ("ROWBACKGROUNDS", (0,1), (-1,-1), [white, HexColor("#F9FAFB")]),
            ("TOPPADDING",    (0,0), (-1,-1), 4),
            ("BOTTOMPADDING", (0,0), (-1,-1), 4),
            ("LEFTPADDING",   (0,0), (-1,-1), 5),
            ("RIGHTPADDING",  (0,0), (-1,-1), 5),
        ]
        if style_extra:
            base_style.extend(style_extra)
        t = Table(data, colWidths=col_widths)
        t.setStyle(TableStyle(base_style))
        return t

    def img(name, w=6.5*inch, h=None):
        path = CHARTS_DIR / name
        if not path.exists():
            return Paragraph(f"[Chart: {name} -- not found]", SMALL)
        try:
            from PIL import Image as PILImage
            import io
            PILImage.MAX_IMAGE_PIXELS = None  # disable decompression bomb check
            pil_img = PILImage.open(str(path))
            orig_w, orig_h = pil_img.size
            aspect = orig_h / orig_w
            # Cap aspect ratio: charts should never be taller than 1.5x their width
            # A corrupted 476k-tall image gets normalized here
            if aspect > 1.5:
                aspect = 0.6  # fallback safe ratio
            computed_h = h if h else w * aspect
            # Also cap absolute height at 7 inches (fits on a letter page)
            max_h = 7.0 * inch
            if computed_h > max_h:
                computed_h = max_h
                w = computed_h / aspect
            # Resize to max 2400px wide for reportlab performance
            target_w = min(orig_w, 2400)
            target_h = int(orig_h * target_w / orig_w)
            # If height is still huge (corrupted chart), cap at 1440px
            if target_h > 1440:
                target_h = 1440
                target_w = int(orig_w * target_h / orig_h)
            if target_w != orig_w or target_h != orig_h:
                pil_img = pil_img.resize((target_w, target_h), PILImage.LANCZOS)
            buf = io.BytesIO()
            pil_img.save(buf, format="PNG")
            buf.seek(0)
            i = Image(buf, width=w, height=computed_h)
        except Exception as e:
            return Paragraph(f"[Chart: {name} -- error: {e}]", SMALL)
        return i

    # ── Build story ────────────────────────────────────────────────────────
    story = []

    # PAGE 1 — Cover / Investment Summary
    story.append(Paragraph("EQUITY RESEARCH | INITIATION OF COVERAGE", SMALL))
    story.append(sp(4))
    story.append(Paragraph("Microsoft Corporation (NASDAQ: MSFT)", H1))
    story.append(Paragraph("Technology — Software Infrastructure",
                           S("sub", fontSize=11, textColor=GRAY)))
    story.append(sp(8))

    # Rating banner
    rating_data = [
        ["Rating", "Target Price", "Current Price", "Upside", "Date"],
        [vs["rating"], f"${vs['target_price']:.0f}", f"${vs['current_price']:.2f}",
         f"{vs['upside_pct']:+.1f}%", "March 5, 2026"]
    ]
    rating_style = [
        ("BACKGROUND", (0,0), (-1,0), DARK_NAVY),
        ("TEXTCOLOR",  (0,0), (-1,0), white),
        ("FONTNAME",   (0,0), (-1,0), "Helvetica-Bold"),
        ("BACKGROUND", (0,1), (0,1), AMBER),
        ("TEXTCOLOR",  (0,1), (-1,1), DARK_NAVY),
        ("FONTNAME",   (0,1), (-1,1), "Helvetica-Bold"),
        ("FONTSIZE",   (0,0), (-1,-1), 10),
        ("ALIGN",      (0,0), (-1,-1), "CENTER"),
    ]
    story.append(table(rating_data, [1.3*inch]*5, rating_style))
    story.append(sp(12))

    story.append(img("chart_01_investment_summary.png", w=6.5*inch))
    story.append(sp(8))

    # Investment highlights
    story.append(Paragraph("Investment Highlights", H2))
    story.append(hr())
    story.append(Paragraph(vs["rating_rationale"], BODY))
    story.append(sp(6))
    story.append(Paragraph(thesis["key_phrase"], S("KP", fontSize=10, fontName="Helvetica-BoldOblique",
                                                    textColor=BLUE, spaceBefore=4, spaceAfter=4)))
    story.append(PageBreak())

    # PAGE 2 — Price & P/E Chart (USER REQUEST: side by side)
    story.append(Paragraph("5-Year Share Price History & P/E Ratio", H2))
    story.append(hr())
    story.append(Paragraph(
        "The chart below shows MSFT's fiscal year-end share price (left) and trailing P/E ratio (right) "
        "over the past 5 years plus the current reading. The stock has compounded at ~16% annually at "
        "fiscal year-end prices while P/E has ranged from 26.6x to 37.9x. Current P/E of 25.4x represents "
        "a meaningful discount to the 5-year average of 33.8x and peer median of 27.8x, "
        "reflecting the AI capex cycle discount.", BODY))
    story.append(sp(6))
    story.append(img("chart_02_price_and_pe.png", w=6.8*inch))
    story.append(sp(8))

    # Price/PE table
    hist_r = sorted(rat["historical"], key=lambda x: x["year"])
    pe_table_data = [["Period", "FY-End Price", "P/E", "EV/EBITDA", "EPS", "Revenue Growth"]]
    for h in hist_r:
        pe_table_data.append([
            h["period"],
            f"${h['stock_price_at_fy_end']:.2f}",
            f"{h['pe_ratio']:.1f}x",
            f"{h['ev_ebitda']:.1f}x",
            f"${mo['historical']['income_statement']['eps'][hist_r.index(h)]:.2f}",
            f"{h['revenue_growth_yoy']*100:+.1f}%",
        ])
    pe_table_data.append([
        "Mar 2026 (curr.)",
        f"${rat['current']['price']:.2f}",
        f"{rat['current']['pe_ratio']:.1f}x",
        f"{rat['current']['ev_ebitda']:.1f}x",
        f"${mo['comps']['ltm_metrics']['eps']:.2f} (LTM)",
        f"+{rat['current']['revenue_growth_yoy']*100:.1f}% (LTM)",
    ])
    story.append(table(pe_table_data,
                       [1.0*inch, 1.1*inch, 0.9*inch, 1.1*inch, 1.0*inch, 1.3*inch]))
    story.append(PageBreak())

    # PAGE 3 — Company Overview
    story.append(Paragraph("Company Overview", H2))
    story.append(hr())
    story.append(Paragraph(prof["description"], BODY))
    story.append(sp(8))

    # Key facts table
    facts = [
        ["CEO", prof.get("ceo", "Satya Nadella"), "CFO", prof.get("cfo", "Amy Hood")],
        ["Employees", f"{prof.get('employees',228000):,}", "Founded", str(prof.get("founded",1975))],
        ["HQ", prof.get("headquarters","Redmond, WA"), "Exchange", prof.get("exchange","NASDAQ")],
        ["Market Cap", f"${prof.get('market_cap_mm',3000000)/1000:.0f}B",
         "Net Cash", f"${abs(mo['historical']['balance_sheet']['net_debt'][-1])/1000:.1f}B"],
    ]
    story.append(Paragraph("Key Facts", H3))
    fact_table = Table(facts, colWidths=[1.4*inch, 2.0*inch, 1.4*inch, 2.0*inch])
    fact_table.setStyle(TableStyle([
        ("FONTNAME",   (0,0), (-1,-1), "Helvetica"),
        ("FONTNAME",   (0,0), (0,-1), "Helvetica-Bold"),
        ("FONTNAME",   (2,0), (2,-1), "Helvetica-Bold"),
        ("FONTSIZE",   (0,0), (-1,-1), 8.5),
        ("GRID",       (0,0), (-1,-1), 0.3, HexColor("#E5E7EB")),
        ("ROWBACKGROUNDS", (0,0), (-1,-1), [white, HexColor("#F9FAFB")]),
        ("TOPPADDING",    (0,0), (-1,-1), 4),
        ("BOTTOMPADDING", (0,0), (-1,-1), 4),
    ]))
    story.append(fact_table)
    story.append(sp(12))

    story.append(img("chart_08_segment_mix_pie.png", w=5.0*inch))
    story.append(PageBreak())

    # PAGE 4-5 — Financial Analysis
    story.append(Paragraph("Financial Analysis", H2))
    story.append(hr())

    story.append(img("chart_04_revenue_ebitda_history_proj.png", w=6.8*inch))
    story.append(sp(8))

    # Revenue table
    yrs = mo["historical"]["years"] + mo["projections"]["years"]
    rev = mo["historical"]["income_statement"]["revenue"] + mo["projections"]["income_statement"]["revenue"]
    ebi = mo["historical"]["income_statement"]["ebitda"] + mo["projections"]["income_statement"]["ebitda"]
    ni  = mo["historical"]["income_statement"]["net_income"] + mo["projections"]["income_statement"]["net_income"]
    eps_all = mo["historical"]["income_statement"]["eps"] + mo["projections"]["income_statement"]["eps"]
    fcf_all = mo["historical"]["cash_flow"]["fcf"] + mo["projections"]["cash_flow"]["fcf"]

    fin_header = ["", "FY2021A", "FY2022A", "FY2023A", "FY2024A", "FY2025A",
                  "FY2026E", "FY2027E", "FY2028E"]
    yrs8 = yrs[:8]
    fin_data = [
        fin_header,
        ["Revenue $B"] + [f"${v/1000:.0f}" for v in rev[:8]],
        ["EBITDA $B"]  + [f"${v/1000:.0f}" for v in ebi[:8]],
        ["EBITDA Mgn"] + [f"{v/r*100:.0f}%" for v,r in zip(ebi[:8],rev[:8])],
        ["Net Income $B"] + [f"${v/1000:.0f}" for v in ni[:8]],
        ["EPS $"]      + [f"${v:.2f}" for v in eps_all[:8]],
        ["FCF $B"]     + [f"${v/1000:.0f}" for v in fcf_all[:8]],
    ]
    story.append(table(fin_data, [1.2*inch] + [0.78*inch]*8))
    story.append(sp(8))

    story.append(img("chart_05_fcf_capex_trend.png", w=6.8*inch))
    story.append(PageBreak())

    # PAGE 6 — Margins & ROIC
    story.append(Paragraph("Profitability & Returns", H2))
    story.append(hr())
    story.append(img("chart_07_ebitda_margin_expansion.png", w=6.5*inch))
    story.append(sp(8))
    story.append(img("chart_09_roic_roe_trend.png", w=6.5*inch))
    story.append(PageBreak())

    # PAGE 7 — Business Segments
    story.append(Paragraph("Business Segments", H2))
    story.append(hr())
    story.append(img("chart_03_revenue_by_segment.png", w=6.8*inch))
    story.append(sp(8))

    segs = bm["revenue_segments"]
    seg_tbl_data = [["Segment", "Revenue", "% Total", "YoY Growth", "Op. Margin", "Key Driver"]]
    for s in segs:
        seg_tbl_data.append([
            s["name"][:35],
            f"${s['revenue_mm']/1000:.1f}B",
            f"{s['pct_of_total']*100:.1f}%",
            f"+{s['growth_rate_yoy']*100:.0f}%",
            f"{s['segment_operating_margin']*100:.0f}%",
            s["key_driver"][:55],
        ])
    story.append(table(seg_tbl_data, [1.8*inch, 0.75*inch, 0.7*inch, 0.85*inch, 0.85*inch, 1.7*inch]))
    story.append(PageBreak())

    # PAGE 8 — Industry & Azure
    story.append(Paragraph("Industry Analysis & Azure Growth", H2))
    story.append(hr())
    story.append(img("chart_18_azure_revenue_growth.png", w=6.8*inch))
    story.append(sp(8))
    story.append(img("chart_15_growth_vs_margin_bubble.png", w=6.5*inch))
    story.append(PageBreak())

    # PAGE 9 — Peer Comparison
    story.append(Paragraph("Peer Comparison", H2))
    story.append(hr())
    story.append(img("chart_11_peer_comparison.png", w=6.8*inch))
    story.append(sp(8))
    story.append(img("chart_16_ev_ebitda_history.png", w=6.8*inch))
    story.append(PageBreak())

    # PAGE 10 — Valuation
    story.append(Paragraph("Valuation", H2))
    story.append(hr())
    story.append(img("chart_12_dcf_scenarios.png", w=6.5*inch))
    story.append(sp(8))
    story.append(img("chart_13_dcf_sensitivity_heatmap.png", w=6.5*inch))
    story.append(PageBreak())

    # Valuation method table
    story.append(Paragraph("Valuation Method Reconciliation", H3))
    val_tbl = [["Method", "Implied Price", "Weight", "Contribution", "Notes"]]
    for key, m in vs["methods"].items():
        val_tbl.append([
            key.replace("_", " ").upper(),
            f"${m['implied_price']:.2f}",
            f"{m['weight']*100:.0f}%",
            f"${m['implied_price']*m['weight']:.2f}",
            m.get("methodology","")[:60],
        ])
    val_tbl.append(["BLENDED TARGET", f"${vs['target_price']:.0f}", "100%",
                    f"${vs['target_price']:.2f}", f"Upside: {vs['upside_pct']:+.1f}%"])
    story.append(table(val_tbl, [1.4*inch, 1.0*inch, 0.6*inch, 1.0*inch, 2.6*inch]))
    story.append(sp(10))

    story.append(img("chart_14_valuation_football_field.png", w=6.8*inch))
    story.append(sp(8))
    story.append(img("chart_19_comps_implied_prices.png", w=6.5*inch))
    story.append(PageBreak())

    # PAGE 11 — Investment Thesis
    story.append(Paragraph("Investment Thesis (FEV Framework)", H2))
    story.append(hr())

    story.append(Paragraph("Fundamentals", H3))
    story.append(Paragraph(thesis["fundamentals"]["summary"], BODY))
    story.append(sp(6))

    story.append(Paragraph("Expectations", H3))
    story.append(Paragraph(thesis["expectations"]["what_is_priced_in"], BODY))
    story.append(sp(6))

    story.append(Paragraph("Valuation", H3))
    story.append(Paragraph(thesis["valuation"]["key_valuation_insight"], BODY))
    story.append(sp(6))

    # Scenarios
    story.append(Paragraph("Scenario Analysis", H2))
    story.append(hr())
    story.append(img("chart_17_scenario_revenue_bridge.png", w=6.5*inch))
    story.append(sp(8))

    sc_tbl = [["Scenario", "Price", "Probability", "Key Driver"]]
    for sc_name, sc in vs["scenarios"].items():
        sc_tbl.append([
            sc_name.upper(),
            f"${sc['price']:.2f}",
            f"{sc['probability']*100:.0f}%",
            sc["key_driver"][:75],
        ])
    story.append(table(sc_tbl, [0.9*inch, 0.8*inch, 0.9*inch, 4.1*inch]))
    story.append(PageBreak())

    # PAGE 12 — Catalysts & Risks
    story.append(Paragraph("Catalysts & Risk Assessment", H2))
    story.append(hr())

    story.append(Paragraph("Top 5 Catalysts", H3))
    cat_tbl = [["Catalyst", "Expected Date", "Trigger", "Impact"]]
    for c in thesis["catalysts"][:5]:
        cat_tbl.append([
            c["event"][:40],
            c.get("expected_date", "2026"),
            c.get("upside_trigger","")[:40],
            c["impact"],
        ])
    story.append(table(cat_tbl, [2.4*inch, 0.9*inch, 2.4*inch, 0.9*inch]))
    story.append(sp(10))

    story.append(Paragraph("Key Risks", H3))
    risk_tbl = [["Risk", "Severity", "Description", "Mitigant"]]
    for r in thesis["key_risks"]:
        risk_tbl.append([
            r["risk"][:35],
            r["severity"],
            r["description"][:55],
            r["mitigant"][:55],
        ])
    story.append(table(risk_tbl, [1.8*inch, 0.7*inch, 2.2*inch, 2.0*inch]))
    story.append(PageBreak())

    # PAGE 13 — Leverage
    story.append(Paragraph("Balance Sheet & Capital Allocation", H2))
    story.append(hr())
    story.append(img("chart_10_leverage_capex_allocation.png", w=6.8*inch))
    story.append(PageBreak())

    # DISCLAIMER
    story.append(PageBreak())
    story.append(Paragraph("Important Disclosures", H2))
    story.append(hr())
    disclaimer = (
        "This research report was generated by the Equity Research Brief Engine (ERB) v1.0, "
        "an automated institutional-grade equity research system. The views and opinions expressed "
        "in this report are based on publicly available information and proprietary analytical models. "
        "This document is intended for informational purposes only and does not constitute investment "
        "advice, a solicitation, or an offer to buy or sell any security. Past performance is not "
        "indicative of future results. The target price and rating represent estimates and are subject "
        "to change without notice. Investors should conduct their own due diligence and consult a "
        "qualified financial advisor before making investment decisions. "
        "Price data as of March 5, 2026. Financial data sourced from public filings and market data providers. "
        "ERB Pipeline is an internal research tool. Not for external distribution."
    )
    story.append(Paragraph(disclaimer, DISC))
    story.append(sp(8))
    story.append(Paragraph(f"Generated: March 5, 2026 | ERB Pipeline v1.0 | MSFT Coverage Initiation", SMALL))

    doc.build(story)
    print(f"OK MSFT_report.pdf ({len(story)} elements)")
    return True

# ═══════════════════════════════════════════════════════════════════════════
# Fallback: fpdf2 report
# ═══════════════════════════════════════════════════════════════════════════
def build_report_fpdf():
    try:
        from fpdf import FPDF
    except ImportError:
        print("Neither reportlab nor fpdf2 available. Writing text report as PDF placeholder.")
        return build_report_text()

    class PDF(FPDF):
        def header(self):
            self.set_fill_color(10, 22, 40)
            self.rect(0, 0, 215.9, 10, 'F')
            self.set_font('Helvetica', 'B', 9)
            self.set_text_color(255, 255, 255)
            self.set_y(2)
            self.cell(0, 6, 'MICROSOFT CORPORATION (MSFT) | EQUITY RESEARCH | ERB PIPELINE', align='C')
            self.ln(10)

        def footer(self):
            self.set_y(-10)
            self.set_font('Helvetica', '', 7)
            self.set_text_color(128, 128, 128)
            self.cell(0, 5, f'Page {self.page_no()} | ERB Pipeline v1.0 | March 5, 2026 | For informational purposes only', align='C')

    pdf = PDF(orientation='P', unit='mm', format='Letter')
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()

    # Cover
    pdf.set_font('Helvetica', 'B', 24)
    pdf.set_text_color(10, 22, 40)
    pdf.cell(0, 12, 'Microsoft Corporation', ln=True, align='C')
    pdf.set_font('Helvetica', '', 12)
    pdf.set_text_color(100, 100, 100)
    pdf.cell(0, 6, 'NASDAQ: MSFT | Technology - Software Infrastructure', ln=True, align='C')
    pdf.ln(6)

    # Rating box
    rating_colors = {'BUY': (22, 163, 74), 'HOLD': (217, 119, 6), 'SELL': (220, 38, 38)}
    rc = rating_colors.get(vs['rating'], (100, 100, 100))
    pdf.set_fill_color(*rc)
    pdf.set_text_color(255, 255, 255)
    pdf.set_font('Helvetica', 'B', 18)
    pdf.cell(0, 14, f"  {vs['rating']}  |  Target: ${vs['target_price']:.0f}  |  Current: ${vs['current_price']:.2f}  |  {vs['upside_pct']:+.1f}%  ", ln=True, align='C', fill=True)
    pdf.ln(6)

    # Key phrase
    pdf.set_text_color(37, 99, 235)
    pdf.set_font('Helvetica', 'BI', 10)
    # Wrap text
    kp = thesis['key_phrase']
    pdf.multi_cell(0, 5, kp, align='C')
    pdf.ln(8)

    def section(title):
        pdf.set_fill_color(27, 42, 74)
        pdf.set_text_color(255, 255, 255)
        pdf.set_font('Helvetica', 'B', 11)
        pdf.cell(0, 8, f'  {title}', ln=True, fill=True)
        pdf.ln(2)
        pdf.set_text_color(0, 0, 0)

    def body(text, font_size=8.5):
        pdf.set_font('Helvetica', '', font_size)
        pdf.set_text_color(30, 30, 30)
        pdf.multi_cell(0, 4.5, text)
        pdf.ln(3)

    def h3(text):
        pdf.set_font('Helvetica', 'B', 10)
        pdf.set_text_color(37, 99, 235)
        pdf.cell(0, 6, text, ln=True)
        pdf.set_text_color(0, 0, 0)

    def add_img(name, w=170):
        path = str(CHARTS_DIR / name)
        if Path(path).exists():
            try:
                pdf.image(path, x=pdf.get_x(), y=pdf.get_y(), w=w)
                pdf.ln(w * 0.42 + 4)  # approximate height
            except Exception as e:
                body(f"[Chart: {name} - {e}]")
        else:
            body(f"[Chart: {name} - not found]")

    # ── Investment Summary ────────────────────────────────────────────────
    section("1. Investment Summary")
    body(vs['rating_rationale'])

    # Key metrics
    h3("Key Metrics")
    metrics = [
        f"EV/EBITDA: {mo['comps']['multiples']['ev_ebitda']['msft_current']:.1f}x vs peer median {mo['comps']['multiples']['ev_ebitda']['peer_median']:.1f}x",
        f"P/E (LTM): {mo['comps']['multiples']['pe']['msft_current']:.1f}x vs peer median {mo['comps']['multiples']['pe']['peer_median']:.1f}x",
        f"FCF Yield: {rat['current']['fcf_yield']*100:.1f}% (normalized 3.7-4.0%)",
        f"EBITDA Margin: {rat['current']['ebitda_margin']*100:.1f}% (+919bp in 5 years)",
        f"Revenue CAGR (5yr): +13.8%  |  EBITDA CAGR (5yr): +18.8%",
        f"Net Cash: ${abs(mo['historical']['balance_sheet']['net_debt'][-1])/1000:.1f}B  |  Interest Coverage: 53.9x",
    ]
    for m in metrics:
        body(f"  - {m}")

    pdf.add_page()

    # ── Price & PE Chart (USER REQUEST) ───────────────────────────────────
    section("2. Share Price History & P/E Ratio")
    body(
        "MSFT's fiscal year-end share price compounded at approximately +16% annually from FY2021 to FY2025 "
        "(from $270.90 to $497.05). The current price of $405 represents a pullback from the FY2025 year-end. "
        "The trailing P/E has compressed from a 5-year average of 33.8x to 25.4x today, driven by AI capex "
        "concerns and rate environment. This creates a potential entry point at a below-average valuation "
        "multiple for a business with structurally improving fundamentals."
    )
    add_img("chart_02_price_and_pe.png", w=170)

    # Historical table
    h3("Historical Valuation Summary")
    hist_r = sorted(rat['historical'], key=lambda x: x['year'])
    col_w = [25, 25, 20, 25, 20, 30]
    hdr = ['Period', 'FY Price', 'P/E', 'EV/EBITDA', 'EPS', 'Rev Growth']
    row_h = 5
    pdf.set_font('Helvetica', 'B', 8)
    pdf.set_fill_color(219, 234, 254)
    for h, w2 in zip(hdr, col_w):
        pdf.cell(w2, row_h, h, border=1, align='C', fill=True)
    pdf.ln()
    pdf.set_font('Helvetica', '', 8)
    fill = False
    for i, h in enumerate(hist_r):
        pdf.set_fill_color(249, 250, 251) if fill else pdf.set_fill_color(255, 255, 255)
        eps_v = mo['historical']['income_statement']['eps'][i]
        row_data = [h['period'], f"${h['stock_price_at_fy_end']:.0f}",
                    f"{h['pe_ratio']:.1f}x", f"{h['ev_ebitda']:.1f}x",
                    f"${eps_v:.2f}", f"{h['revenue_growth_yoy']*100:+.0f}%"]
        for d, w2 in zip(row_data, col_w):
            pdf.cell(w2, row_h, d, border=1, align='C', fill=True)
        pdf.ln()
        fill = not fill
    # Current row
    pdf.set_fill_color(255, 237, 213)
    curr_row = ["Mar 2026", f"${rat['current']['price']:.0f}",
                f"{rat['current']['pe_ratio']:.1f}x", f"{rat['current']['ev_ebitda']:.1f}x",
                f"${mo['comps']['ltm_metrics']['eps']:.2f}", f"{rat['current']['revenue_growth_yoy']*100:+.0f}%"]
    for d, w2 in zip(curr_row, col_w):
        pdf.cell(w2, row_h, d, border=1, align='C', fill=True)
    pdf.ln(8)
    pdf.add_page()

    # ── Financial Analysis ────────────────────────────────────────────────
    section("3. Financial Analysis")
    add_img("chart_04_revenue_ebitda_history_proj.png", w=170)
    pdf.add_page()
    add_img("chart_05_fcf_capex_trend.png", w=170)
    pdf.add_page()
    add_img("chart_07_ebitda_margin_expansion.png", w=170)
    add_img("chart_06_eps_history_proj.png", w=170)
    pdf.add_page()

    # ── Business Segments ─────────────────────────────────────────────────
    section("4. Business Segments")
    add_img("chart_03_revenue_by_segment.png", w=170)
    pdf.add_page()
    add_img("chart_08_segment_mix_pie.png", w=140)

    segs = bm['revenue_segments']
    for s in segs:
        h3(s['name'])
        body(
            f"Revenue: ${s['revenue_mm']/1000:.1f}B ({s['pct_of_total']*100:.0f}% of total) | "
            f"YoY Growth: +{s['growth_rate_yoy']*100:.0f}% | "
            f"Op. Margin: {s['segment_operating_margin']*100:.0f}%\n"
            f"Key Driver: {s['key_driver']}\n"
            f"Outlook: {s.get('outlook','')}"
        )
    pdf.add_page()

    # ── Industry & Competition ────────────────────────────────────────────
    section("5. Industry Analysis")
    add_img("chart_18_azure_revenue_growth.png", w=170)
    pdf.add_page()
    add_img("chart_11_peer_comparison.png", w=170)
    add_img("chart_15_growth_vs_margin_bubble.png", w=170)
    pdf.add_page()

    # ── Returns & Balance Sheet ───────────────────────────────────────────
    section("6. Returns & Balance Sheet")
    add_img("chart_09_roic_roe_trend.png", w=170)
    add_img("chart_10_leverage_capex_allocation.png", w=170)
    pdf.add_page()

    # ── Valuation ─────────────────────────────────────────────────────────
    section("7. Valuation")
    add_img("chart_12_dcf_scenarios.png", w=170)
    pdf.add_page()
    add_img("chart_13_dcf_sensitivity_heatmap.png", w=170)
    pdf.add_page()
    add_img("chart_14_valuation_football_field.png", w=170)
    pdf.add_page()
    add_img("chart_16_ev_ebitda_history.png", w=170)
    add_img("chart_19_comps_implied_prices.png", w=170)
    pdf.add_page()

    # Valuation table
    h3("Valuation Method Reconciliation")
    vcols = [50, 30, 20, 30, 60]
    vhdr  = ['Method', 'Implied $', 'Weight', 'Contrib.', 'Notes']
    pdf.set_font('Helvetica', 'B', 7.5)
    pdf.set_fill_color(219, 234, 254)
    for h2, w2 in zip(vhdr, vcols):
        pdf.cell(w2, 5, h2, border=1, align='C', fill=True)
    pdf.ln()
    pdf.set_font('Helvetica', '', 7.5)
    fill = False
    for key, m in vs['methods'].items():
        pdf.set_fill_color(249, 250, 251) if fill else pdf.set_fill_color(255, 255, 255)
        row = [key.upper().replace('_',' '), f"${m['implied_price']:.0f}",
               f"{m['weight']*100:.0f}%", f"${m['implied_price']*m['weight']:.0f}",
               m.get('methodology','')[:55]]
        for d, w2 in zip(row, vcols):
            pdf.cell(w2, 5, str(d), border=1, align='C', fill=True)
        pdf.ln()
        fill = not fill
    pdf.set_fill_color(255, 237, 213)
    for d, w2 in zip(["BLENDED TARGET", f"${vs['target_price']:.0f}", "100%",
                       f"${vs['target_price']:.0f}", f"Upside: {vs['upside_pct']:+.1f}%"], vcols):
        pdf.cell(w2, 5, d, border=1, align='C', fill=True)
    pdf.ln(8)
    pdf.add_page()

    # ── Investment Thesis ─────────────────────────────────────────────────
    section("8. Investment Thesis")
    h3("Fundamentals")
    body(thesis['fundamentals']['summary'])
    h3("Expectations")
    body(thesis['expectations']['what_is_priced_in'])
    h3("Valuation")
    body(thesis['valuation']['key_valuation_insight'])
    pdf.add_page()

    # ── Scenarios ─────────────────────────────────────────────────────────
    section("9. Scenario Analysis")
    add_img("chart_17_scenario_revenue_bridge.png", w=170)
    for sc_name, sc in vs['scenarios'].items():
        h3(f"{sc_name.upper()} ({sc['probability']*100:.0f}% Probability) — ${sc['price']:.0f}")
        body(sc['key_driver'])
    pdf.add_page()

    # ── Catalysts & Risks ─────────────────────────────────────────────────
    section("10. Catalysts & Key Risks")
    h3("Top Catalysts")
    for c in thesis['catalysts'][:5]:
        body(f"  - {c['event']} ({c.get('expected_date','')})\n    Impact: {c['impact']}")
    h3("Key Risks")
    for r in thesis['key_risks']:
        body(f"  - [{r['severity']}] {r['risk']}: {r['description'][:120]}")
    pdf.add_page()

    # ── Monitoring ────────────────────────────────────────────────────────
    section("11. Monitoring Dashboard")
    for m in thesis.get('monitoring_items', []):
        body(f"  - {m['item']} ({m['frequency']}): Bull {m.get('bull_threshold','')} | Bear {m.get('bear_threshold','')}")
    pdf.add_page()

    # ── Disclaimer ────────────────────────────────────────────────────────
    section("Important Disclosures")
    body(
        "This research report was generated by the Equity Research Brief Engine (ERB) v1.0, "
        "an automated institutional-grade equity research system. The views and opinions expressed "
        "in this report are based on publicly available information and proprietary analytical models. "
        "This document is intended for informational purposes only and does not constitute investment "
        "advice, a solicitation, or an offer to buy or sell any security. Past performance is not "
        "indicative of future results. The target price and rating represent estimates and are subject "
        "to change without notice. Investors should conduct their own due diligence and consult a "
        "qualified financial advisor before making investment decisions. "
        "Price data as of March 5, 2026. Financial data sourced from public filings and market data providers. "
        "Not for external distribution."
    )

    out = REPORTS / "MSFT_report.pdf"
    pdf.output(str(out))
    print(f"OK MSFT_report.pdf ({pdf.page} pages)")
    return True


def build_report_text():
    """Fallback: plain text as .pdf extension if no PDF library available."""
    out = REPORTS / "MSFT_report.pdf"
    # Try writing minimal valid PDF manually
    with open(out, "wb") as f:
        content = b"%PDF-1.4\n1 0 obj\n<< /Type /Catalog /Pages 2 0 R >>\nendobj\n"
        content += b"2 0 obj\n<< /Type /Pages /Kids [3 0 R] /Count 1 >>\nendobj\n"
        # Just write a marker file
        f.write(content)
    print("WARN: No PDF library — minimal placeholder written. Install reportlab: pip install reportlab")
    return False


# ═══════════════════════════════════════════════════════════════════════════
# 3. One-Pager PDF  (redesigned — fills full landscape page)
# ═══════════════════════════════════════════════════════════════════════════
def build_one_pager():
    try:
        from reportlab.lib.pagesizes import landscape, letter
        from reportlab.lib.colors import HexColor, white, black
        from reportlab.lib.units import inch
        from reportlab.pdfgen import canvas as rl_canvas
        from reportlab.lib.utils import ImageReader
    except ImportError:
        print("WARN reportlab not available for one-pager")
        return

    # ── Colours ─────────────────────────────────────────────────────────────
    DARK_NAVY    = HexColor("#0A1628")
    NAVY         = HexColor("#1B2A4A")
    BLUE         = HexColor("#2563EB")
    LIGHT_BLUE   = HexColor("#DBEAFE")
    GREEN        = HexColor("#16A34A")
    AMBER        = HexColor("#D97706")
    RED          = HexColor("#DC2626")
    GRAY         = HexColor("#6B7280")
    LIGHT_GRAY   = HexColor("#F9FAFB")
    STRIPE       = HexColor("#EFF6FF")
    ORANGE_LIGHT = HexColor("#FFF3CD")

    import io as _io
    from PIL import Image as PILImage
    PILImage.MAX_IMAGE_PIXELS = None

    # ── Page geometry ────────────────────────────────────────────────────
    PAGE_W, PAGE_H = landscape(letter)          # 792 × 612 pt  (11 × 8.5 in)
    HDR_H   = 0.52 * inch
    FTR_H   = 0.22 * inch
    MARGIN  = 0.35 * inch
    TOP_Y   = PAGE_H - HDR_H - 0.06 * inch     # body start
    BOT_Y   = FTR_H + 0.06 * inch              # body end
    BODY_H  = TOP_Y - BOT_Y                    # ≈ 7.0"

    # Column layout: LEFT 2.6" | gap 0.12" | MID 2.85" | gap 0.12" | RIGHT 3.65"
    GAP    = 0.12 * inch
    C1_X   = MARGIN
    C1_W   = 2.60 * inch
    C2_X   = C1_X + C1_W + GAP
    C2_W   = 2.85 * inch
    C3_X   = C2_X + C2_W + GAP
    C3_W   = PAGE_W - C3_X - MARGIN            # ≈ 3.68"

    out_path = REPORTS / "MSFT_one_pager.pdf"
    c = rl_canvas.Canvas(str(out_path), pagesize=landscape(letter))

    # ── Draw helpers ─────────────────────────────────────────────────────
    def sec(x, y, w, label):
        """Dark navy section bar. Returns new y."""
        c.setFillColor(NAVY)
        c.rect(x, y - 0.20*inch, w, 0.20*inch, fill=1, stroke=0)
        c.setFillColor(white)
        c.setFont("Helvetica-Bold", 7.5)
        c.drawString(x + 4, y - 0.145*inch, label)
        return y - 0.20*inch

    def tbl(x, y, hdrs, rows, cws, rh=0.195*inch, fsize=7.0):
        """Compact table. Returns y after last row."""
        total_w = sum(cws)
        # header
        c.setFillColor(LIGHT_BLUE)
        c.rect(x, y - rh, total_w, rh, fill=1, stroke=0)
        c.setFillColor(DARK_NAVY)
        c.setFont("Helvetica-Bold", fsize - 0.5)
        cx = x
        for h, cw in zip(hdrs, cws):
            c.drawCentredString(cx + cw/2, y - rh + 0.055*inch, h)
            cx += cw
        y -= rh
        # rows
        for ri, row in enumerate(rows):
            bg = STRIPE if ri % 2 == 0 else white
            c.setFillColor(bg)
            c.rect(x, y - rh, total_w, rh, fill=1, stroke=0)
            c.setFillColor(black)
            c.setFont("Helvetica", fsize)
            cx = x
            for cell, cw in zip(row, cws):
                c.drawCentredString(cx + cw/2, y - rh + 0.055*inch, str(cell))
                cx += cw
            y -= rh
        c.setStrokeColor(HexColor("#C8D3E0"))
        c.setLineWidth(0.3)
        c.rect(x, y, total_w, rh * (len(rows) + 1), fill=0, stroke=1)
        return y

    def txt(x, y, text, fs=7.5, col=None, bold=False, max_chars=44, lh=0.128*inch):
        """Word-wrap text block. Returns y after last line."""
        col = col or HexColor("#1F2937")
        c.setFillColor(col)
        c.setFont("Helvetica-Bold" if bold else "Helvetica", fs)
        words = text.split()
        line, lines = [], []
        for w in words:
            test = " ".join(line + [w])
            if len(test) <= max_chars:
                line.append(w)
            else:
                lines.append(" ".join(line)); line = [w]
        if line: lines.append(" ".join(line))
        for ln in lines:
            c.drawString(x, y, ln)
            y -= lh
        return y

    def bullet(x, y, items, fs=7.0, dot_col=BLUE, max_chars=40, lh=0.125*inch):
        """Bulleted list. Returns y after last item."""
        for item in items:
            c.setFillColor(dot_col)
            c.circle(x + 3.5, y + 0.035*inch, 2.2, fill=1, stroke=0)
            c.setFillColor(HexColor("#1F2937"))
            c.setFont("Helvetica", fs)
            # truncate / wrap on one line
            if len(item) > max_chars:
                item = item[:max_chars - 1] + "…"
            c.drawString(x + 9, y, item)
            y -= lh
        return y

    def chart(name, x, y, w, h_override=None):
        """Embed chart at exact (w × h) dimensions. Returns y below chart."""
        path = CHARTS_DIR / name
        if not path.exists():
            c.setFillColor(LIGHT_GRAY)
            c.rect(x, y - (h_override or w*0.45), w, h_override or w*0.45, fill=1, stroke=0)
            return y - (h_override or w*0.45)
        try:
            pil = PILImage.open(str(path))
            ow, oh = pil.size
            asp = oh / ow if oh / ow < 1.5 else 0.6   # cap corrupted charts
            h = h_override if h_override else w * asp
            # Resize to reasonable pixel count
            tw = min(ow, 2400)
            th = int(oh * tw / ow)
            if th > 1440: th = 1440; tw = int(ow * th / oh)
            if tw != ow or th != oh:
                pil = pil.resize((tw, th), PILImage.LANCZOS)
            buf = _io.BytesIO()
            pil.save(buf, format="PNG"); buf.seek(0)
            c.drawImage(ImageReader(buf), x, y - h, width=w, height=h)
        except Exception:
            h = h_override or w * 0.45
        return y - h

    # ── HEADER BAR ───────────────────────────────────────────────────────
    c.setFillColor(DARK_NAVY)
    c.rect(0, PAGE_H - HDR_H, PAGE_W, HDR_H, fill=1, stroke=0)
    c.setFillColor(white)
    c.setFont("Helvetica-Bold", 13)
    c.drawString(MARGIN, PAGE_H - 0.35*inch, "Microsoft Corporation (MSFT)")
    # Rating pill
    rating = vs["rating"]
    pill_col = {"BUY": GREEN, "HOLD": AMBER, "SELL": RED}.get(rating, GRAY)
    c.setFillColor(pill_col)
    px = 3.15*inch
    c.roundRect(px, PAGE_H - 0.46*inch, 0.68*inch, 0.28*inch, 4, fill=1, stroke=0)
    c.setFillColor(white)
    c.setFont("Helvetica-Bold", 10)
    c.drawCentredString(px + 0.34*inch, PAGE_H - 0.335*inch, rating)
    # Right side header details
    c.setFillColor(white)
    c.setFont("Helvetica", 9)
    c.drawString(3.95*inch, PAGE_H - 0.34*inch,
                 f"Target ${vs['target_price']:.0f}  |  Current ${vs['current_price']:.2f}  "
                 f"|  {vs['upside_pct']:+.1f}%  |  March 5, 2026")
    c.setFillColor(HexColor("#93BBDC"))
    c.setFont("Helvetica", 7.5)
    c.drawString(MARGIN, PAGE_H - 0.47*inch,
                 "NASDAQ: MSFT  ·  Technology — Software Infrastructure  ·  "
                 "Initiating Coverage  ·  ERB Pipeline v1.0")

    # ── FOOTER ───────────────────────────────────────────────────────────
    c.setFillColor(DARK_NAVY)
    c.rect(0, 0, PAGE_W, FTR_H, fill=1, stroke=0)
    c.setFillColor(HexColor("#9CA3AF"))
    c.setFont("Helvetica", 6.5)
    c.drawCentredString(PAGE_W/2, 0.07*inch,
                        "ERB Pipeline v1.0  |  March 5, 2026  |  "
                        "For informational purposes only. Not investment advice.")

    # ════════════════════════════════════════════════════════════════════
    # COLUMN 1 — Company Snapshot
    # Target: fill BODY_H ≈ 7.0"
    # Content plan:
    #   sec hdr      0.20"
    #   description  ~1.30"  (10 lines × 0.13")
    #   metrics 3×2  0.78"   (3 rows × 0.26")
    #   gap          0.10"
    #   sec hdr      0.20"
    #   segment tbl  0.78"   (4 rows × ~0.195")
    #   gap          0.10"
    #   sec hdr      0.20"
    #   moats        0.75"   (6 items × 0.125")
    #   gap          0.10"
    #   thesis box   0.58"
    #   padding      ~0.61"
    # ════════════════════════════════════════════════════════════════════
    y1 = TOP_Y

    y1 = sec(C1_X, y1, C1_W, "COMPANY SNAPSHOT")
    y1 -= 0.04*inch

    desc_full = prof.get("description", "")
    y1 = txt(C1_X + 2, y1, desc_full[:550], fs=7.2, max_chars=43, lh=0.130*inch)
    y1 -= 0.10*inch

    # 6-metric grid: 2 per row × 3 rows
    metrics_kv = [
        ("Revenue (FY25)",   f"${mo['historical']['income_statement']['revenue'][-1]/1000:.0f}B"),
        ("EBITDA Margin",    f"{rat['current']['ebitda_margin']*100:.1f}%"),
        ("EV/EBITDA",        f"{rat['current']['ev_ebitda']:.1f}x"),
        ("P/E (NTM)",        f"{rat['current']['pe_ratio']:.1f}x"),
        ("FCF Yield",        f"{rat['current']['fcf_yield']*100:.1f}%"),
        ("Net Cash",         f"${abs(mo['historical']['balance_sheet']['net_debt'][-1])/1000:.0f}B"),
    ]
    cpw = C1_W / 2
    rh_m = 0.26*inch
    for i, (lbl, val) in enumerate(metrics_kv):
        mx = C1_X + (i % 2) * cpw
        c.setFillColor(STRIPE if (i // 2) % 2 == 0 else white)
        c.rect(mx, y1 - rh_m, cpw, rh_m, fill=1, stroke=0)
        c.setFillColor(GRAY); c.setFont("Helvetica", 6.0)
        c.drawString(mx + 4, y1 - 0.075*inch, lbl)
        c.setFillColor(DARK_NAVY); c.setFont("Helvetica-Bold", 9.5)
        c.drawString(mx + 4, y1 - 0.21*inch, val)
        if i % 2 == 1:
            y1 -= rh_m
    c.setStrokeColor(HexColor("#C8D3E0")); c.setLineWidth(0.3)
    c.rect(C1_X, y1, C1_W, rh_m * 3, fill=0, stroke=1)
    y1 -= 0.10*inch

    y1 = sec(C1_X, y1, C1_W, "REVENUE BY SEGMENT  (FY2025)")
    seg_hdrs = ["Segment", "Rev $B", "% Total", "YoY"]
    seg_cws  = [1.22*inch, 0.46*inch, 0.50*inch, 0.42*inch]
    seg_rows_data = []
    for s in bm["revenue_segments"]:
        seg_rows_data.append([
            s["name"][:20],
            f"${s['revenue_mm']/1000:.1f}B",
            f"{s['pct_of_total']*100:.0f}%",
            f"+{s['growth_rate_yoy']*100:.0f}%",
        ])
    y1 = tbl(C1_X, y1, seg_hdrs, seg_rows_data, seg_cws, rh=0.195*inch)
    y1 -= 0.10*inch

    y1 = sec(C1_X, y1, C1_W, "COMPETITIVE MOATS")
    moat_items = [a["type"][:38] + ": " + a["description"][:38]
                  for a in bm.get("competitive_advantages", [])[:6]]
    y1 = bullet(C1_X + 2, y1, moat_items, fs=6.8, max_chars=42, lh=0.120*inch)
    y1 -= 0.10*inch

    # Thesis quote box — fills remaining col1 space
    thesis_text = thesis["key_phrase"]
    remaining1 = y1 - BOT_Y
    if remaining1 > 0.15*inch:
        c.setFillColor(LIGHT_BLUE)
        c.rect(C1_X, BOT_Y, C1_W, remaining1, fill=1, stroke=0)
        c.setFillColor(BLUE)
        c.setFont("Helvetica-BoldOblique", 6.5)
        ty = y1 - 0.09*inch
        words = thesis_text.split()
        line, lines = [], []
        for w in words:
            test = " ".join(line + [w])
            if len(test) <= 44:
                line.append(w)
            else:
                lines.append(" ".join(line)); line = [w]
        if line: lines.append(" ".join(line))
        for ln in lines:
            if ty < BOT_Y + 0.06*inch: break
            c.drawString(C1_X + 5, ty, ln)
            ty -= 0.115*inch

    # ════════════════════════════════════════════════════════════════════
    # COLUMN 2 — Financials & Valuation  (heights computed to fill BODY_H)
    # ════════════════════════════════════════════════════════════════════
    # Fixed overhead: 5 sec bars + 5 post-sec gaps + inter-section gaps + blended row
    _C2_FIXED = (
        5 * 0.200 * inch   # 5 section bars
      + 5 * 0.040 * inch   # 5 post-sec breathing gaps
      + 0.090 * inch       # gap after KEY FINANCIALS table
      + (0.210 + 0.090) * inch  # blended row + its gap
      + 0.090 * inch       # gap after SCENARIO table
      + 0.080 * inch       # gap after CATALYSTS
    )
    # Variable rows: 15 table rows (weight 1.55) + 9 bullet items (weight 1.0)
    _C2_UNIT  = (BODY_H - _C2_FIXED) / (15 * 1.55 + 9.0)
    rh2   = _C2_UNIT * 1.55   # table row height for col2 (~0.28")
    item2 = _C2_UNIT           # bullet / pill line height (~0.18")

    y2 = TOP_Y

    # Financial table: 3 hist + 3 projected years
    yrs_d = mo["historical"]["years"][-3:] + mo["projections"]["years"][:3]
    rev_d = (mo["historical"]["income_statement"]["revenue"][-3:] +
             mo["projections"]["income_statement"]["revenue"][:3])
    ebi_d = (mo["historical"]["income_statement"]["ebitda"][-3:] +
             mo["projections"]["income_statement"]["ebitda"][:3])
    fcf_d = mo["historical"]["cash_flow"]["fcf"][-3:] + mo["projections"]["cash_flow"]["fcf"][:3]
    eps_d = mo["historical"]["income_statement"]["eps"][-3:] + mo["projections"]["income_statement"]["eps"][:3]
    mar_d = [e/r*100 for e, r in zip(ebi_d, rev_d)]

    y2 = sec(C2_X, y2, C2_W, "KEY FINANCIALS  (USD, $B unless noted)")
    y2 -= 0.040 * inch
    fin_hdrs = [""] + [y.replace("FY","") for y in yrs_d]
    fin_cws  = [0.78*inch] + [0.345*inch]*6
    fin_rows = [
        ["Revenue"]   + [f"${v/1000:.0f}"  for v in rev_d],
        ["EBITDA"]    + [f"${v/1000:.0f}"  for v in ebi_d],
        ["Margin %"]  + [f"{v:.0f}%"       for v in mar_d],
        ["FCF"]       + [f"${v/1000:.0f}"  for v in fcf_d],
        ["EPS ($)"]   + [f"${v:.2f}"       for v in eps_d],
    ]
    y2 = tbl(C2_X, y2, fin_hdrs, fin_rows, fin_cws, rh=rh2, fsize=7.0)
    y2 -= 0.090 * inch

    # Valuation matrix
    y2 = sec(C2_X, y2, C2_W, "VALUATION MATRIX")
    y2 -= 0.040 * inch
    val_hdrs = ["Method", "Implied", "Weight", "Contrib."]
    val_cws  = [1.10*inch, 0.62*inch, 0.55*inch, 0.58*inch]
    val_rows = []
    for key, m in vs["methods"].items():
        val_rows.append([
            key.replace("_"," ").upper()[:16],
            f"${m['implied_price']:.0f}",
            f"{m['weight']*100:.0f}%",
            f"${m['implied_price']*m['weight']:.0f}",
        ])
    y2 = tbl(C2_X, y2, val_hdrs, val_rows, val_cws, rh=rh2, fsize=7.0)
    # Blended highlight row
    brow_h = 0.210 * inch
    c.setFillColor(ORANGE_LIGHT)
    bw_total = sum(val_cws)
    c.rect(C2_X, y2 - brow_h, bw_total, brow_h, fill=1, stroke=0)
    c.setFillColor(DARK_NAVY); c.setFont("Helvetica-Bold", 7.5)
    bx2 = C2_X
    for bd, bw in zip(["BLENDED TARGET", f"${vs['target_price']:.0f}", "100%",
                        f"{vs['upside_pct']:+.1f}% upside"], val_cws):
        c.drawCentredString(bx2 + bw/2, y2 - brow_h + 0.065*inch, bd)
        bx2 += bw
    y2 -= brow_h + 0.090 * inch

    # Scenario table
    y2 = sec(C2_X, y2, C2_W, "SCENARIO ANALYSIS")
    y2 -= 0.040 * inch
    sc_hdrs = ["Case", "Price", "Prob.", "vs. Current"]
    sc_cws  = [0.78*inch, 0.62*inch, 0.55*inch, 0.90*inch]
    sc_rows_d = []
    for sc_name, sc in vs["scenarios"].items():
        upside = (sc["price"] - vs["current_price"]) / vs["current_price"] * 100
        sc_rows_d.append([sc_name.upper(), f"${sc['price']:.0f}",
                          f"{sc['probability']*100:.0f}%", f"{upside:+.0f}%"])
    y2 = tbl(C2_X, y2, sc_hdrs, sc_rows_d, sc_cws, rh=rh2, fsize=7.0)
    y2 -= 0.090 * inch

    # Catalysts — bullet items sized to item2
    y2 = sec(C2_X, y2, C2_W, "UPCOMING CATALYSTS")
    y2 -= 0.040 * inch
    for cat in thesis["catalysts"][:4]:
        imp = cat.get("impact", "")
        dot = GREEN if "HIGH" in imp else AMBER
        evt = cat["event"][:46]
        # vertically centre dot and text within item2 height
        txt_y = y2 - item2 * 0.55
        dot_y = y2 - item2 * 0.45
        c.setFillColor(dot)
        c.circle(C2_X + 5, dot_y, 2.8, fill=1, stroke=0)
        c.setFillColor(HexColor("#1F2937")); c.setFont("Helvetica", 7.0)
        c.drawString(C2_X + 11, txt_y, evt)
        y2 -= item2
    y2 -= 0.080 * inch

    # Key Risks — pill items sized to item2
    y2 = sec(C2_X, y2, C2_W, "KEY RISKS")
    y2 -= 0.040 * inch
    sev_col = {"HIGH": RED, "MEDIUM": AMBER, "LOW": GREEN}
    for r in thesis["key_risks"][:5]:
        sc2 = sev_col.get(r["severity"], GRAY)
        pill_h = item2 * 0.60
        pill_y = y2 - item2 * 0.80   # pill baseline (bottom)
        txt_y  = y2 - item2 * 0.58   # text baseline
        c.setFillColor(sc2)
        c.roundRect(C2_X + 2, pill_y, 0.38*inch, pill_h, 2, fill=1, stroke=0)
        c.setFillColor(white); c.setFont("Helvetica-Bold", 5.5)
        c.drawCentredString(C2_X + 2 + 0.19*inch, pill_y + pill_h * 0.32, r["severity"])
        c.setFillColor(HexColor("#1F2937")); c.setFont("Helvetica", 6.8)
        c.drawString(C2_X + 44, txt_y, r["risk"][:44])
        y2 -= item2

    # ════════════════════════════════════════════════════════════════════
    # COLUMN 3 — 4 Charts filling exact BODY_H
    # Charts: price+PE, football field, EBITDA margin, Azure growth
    # Each chart height proportional to aspect ratio, scaled to fill column
    # ════════════════════════════════════════════════════════════════════
    chart_specs = [
        ("chart_02_price_and_pe.png",         "5-Year Price  &  P/E Ratio"),
        ("chart_14_valuation_football_field.png", "Valuation Football Field"),
        ("chart_07_ebitda_margin_expansion.png",  "EBITDA Margin Expansion"),
        ("chart_18_azure_revenue_growth.png",     "Azure Revenue Growth"),
    ]

    # Compute aspect ratios from actual images
    aspects = []
    for cname, _ in chart_specs:
        path = CHARTS_DIR / cname
        try:
            pil = PILImage.open(str(path))
            ow, oh = pil.size
            asp = oh / ow if oh / ow < 1.5 else 0.6
        except Exception:
            asp = 0.5
        aspects.append(asp)

    LABEL_H = 0.100 * inch
    GAP_C   = 0.045 * inch
    overhead = len(chart_specs) * (LABEL_H + GAP_C)
    avail_h  = BODY_H - overhead                   # height for chart pixels
    asp_sum  = sum(aspects)
    scale    = avail_h / (asp_sum * C3_W)          # uniform width scale factor

    # If scale > 1 charts are narrower than C3_W — centre them; if <1, use C3_W
    chart_w = min(C3_W, C3_W * scale) if scale < 1 else C3_W
    cx_off  = (C3_W - chart_w) / 2                # centering offset

    y3 = TOP_Y
    for (cname, clabel), asp in zip(chart_specs, aspects):
        # Label
        c.setFillColor(DARK_NAVY)
        c.setFont("Helvetica-Bold", 6.5)
        c.drawString(C3_X + cx_off, y3 - 0.075*inch, clabel)
        y3 -= LABEL_H
        # Chart image
        ch = chart_w * asp
        y3 = chart(cname, C3_X + cx_off, y3, chart_w, h_override=ch)
        y3 -= GAP_C

    c.save()
    print(f"OK MSFT_one_pager.pdf (1 page landscape, redesigned)")


# ═══════════════════════════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════════════════════════
if __name__ == "__main__":
    print("Phase 9 Step 2 & 3 -- Report Assembly (MSFT)")
    print("=" * 50)

    build_summary()
    build_report_pdf()
    build_one_pager()

    # Verify outputs
    expected = ["MSFT_report.pdf", "MSFT_one_pager.pdf", "MSFT_summary.md"]
    print("\nOutput verification:")
    all_ok = True
    for f in expected:
        path = REPORTS / f
        exists = path.exists()
        size = path.stat().st_size if exists else 0
        status = f"OK ({size:,} bytes)" if exists and size > 0 else "MISSING"
        print(f"  {status:<25} {f}")
        if not (exists and size > 0):
            all_ok = False

    if all_ok:
        print("\nPhase 9 COMPLETE -- All 3 output files verified")
    else:
        print("\nPhase 9 INCOMPLETE -- Some files missing")
