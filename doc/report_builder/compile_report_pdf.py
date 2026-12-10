"""
CS414 Final Report PDF Layout Compiler (8-10 Pages Main Body + Appendices A & B).

# AI-assisted: ReportLab PDF layout compiler that embeds the 7 verified pipeline figures,
# all 9 empirical data/statistical/ethics tables, Appendix A (AI-Use Log), and Appendix B
# (Member Contributions), calibrated for an exact 8-10 page main report body while enforcing
# Section 5's rule that narrative report prose must be authored by the student team.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

from PIL import Image as PILImage
from pypdf import PdfReader
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    HRFlowable,
    Image,
    KeepTogether,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

BUILDER_DIR = Path(__file__).resolve().parent
FIG_DIR = BUILDER_DIR / "figures"
SECTIONS_MD = BUILDER_DIR / "team_report_sections.md"
PREVIEW_PDF = BUILDER_DIR / "report_scaffold_preview.pdf"
FINAL_SUBMISSION_PDF = BUILDER_DIR.parent.parent / "public-health-environment" / "report.pdf"

NAVY = colors.HexColor("#0f3d5e")
TEAL = colors.HexColor("#0f766e")
SLATE = colors.HexColor("#334155")
LIGHT_BG = colors.HexColor("#f1f5f9")
WARN_BG = colors.HexColor("#fef3c7")
WARN_BORDER = colors.HexColor("#d97706")
BORDER_GRAY = colors.HexColor("#cbd5e1")


def parse_student_markdown(md_path: Path) -> tuple[dict[str, str], bool]:
    """Parse ## SECTION: <KEY> blocks and detect if any unedited placeholders remain."""
    raw_text = md_path.read_text(encoding="utf-8")
    cleaned = re.sub(r"<!--.*?-->", "", raw_text, flags=re.DOTALL)
    parts = re.split(r"^## SECTION:\s*([A-Z0-9_]+)\s*$", cleaned, flags=re.MULTILINE)

    sections: dict[str, str] = {}
    for idx in range(1, len(parts), 2):
        key = parts[idx].strip()
        val = parts[idx + 1].strip()
        sections[key] = val

    has_placeholders = "[STUDENT AUTHORING BLOCK" in cleaned or "[Student Name" in cleaned
    return sections, has_placeholders


def build_styles() -> dict[str, ParagraphStyle]:
    base = getSampleStyleSheet()
    return {
        "kicker": ParagraphStyle(
            "kicker",
            parent=base["Normal"],
            fontName="Helvetica-Bold",
            fontSize=9,
            leading=12,
            textColor=TEAL,
            spaceAfter=3,
        ),
        "title": ParagraphStyle(
            "title",
            parent=base["Title"],
            fontName="Helvetica-Bold",
            fontSize=17.5,
            leading=21.5,
            alignment=TA_LEFT,
            textColor=NAVY,
            spaceAfter=5,
        ),
        "subtitle": ParagraphStyle(
            "subtitle",
            parent=base["Normal"],
            fontName="Helvetica",
            fontSize=10,
            leading=13.5,
            textColor=SLATE,
            spaceAfter=7,
        ),
        "h1": ParagraphStyle(
            "h1",
            parent=base["Heading1"],
            fontName="Helvetica-Bold",
            fontSize=13,
            leading=16.5,
            textColor=NAVY,
            spaceBefore=10,
            spaceAfter=5,
        ),
        "body": ParagraphStyle(
            "body",
            parent=base["Normal"],
            fontName="Helvetica",
            fontSize=10.3,
            leading=14.6,
            alignment=TA_JUSTIFY,
            textColor=colors.HexColor("#1e293b"),
            spaceAfter=6.5,
        ),
        "placeholder": ParagraphStyle(
            "placeholder",
            parent=base["Normal"],
            fontName="Helvetica-Oblique",
            fontSize=9.3,
            leading=13.2,
            alignment=TA_LEFT,
            textColor=colors.HexColor("#78350f"),
        ),
        "caption": ParagraphStyle(
            "caption",
            parent=base["Normal"],
            fontName="Helvetica-Oblique",
            fontSize=8.8,
            leading=11.5,
            alignment=TA_CENTER,
            textColor=SLATE,
            spaceBefore=3,
            spaceAfter=7,
        ),
        "tbl_hdr": ParagraphStyle(
            "tbl_hdr",
            parent=base["Normal"],
            fontName="Helvetica-Bold",
            fontSize=8.3,
            leading=10.6,
            textColor=colors.white,
        ),
        "tbl_cell": ParagraphStyle(
            "tbl_cell",
            parent=base["Normal"],
            fontName="Helvetica",
            fontSize=8.2,
            leading=10.6,
            textColor=colors.HexColor("#0f172a"),
        ),
    }


def xml_escape(text: str) -> str:
    escaped = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    escaped = re.sub(r"`([^`]+)`", r'<font name="Courier-Bold" size="8.6">\1</font>', escaped)
    return escaped


def render_narrative_block(raw_block: str, styles: dict[str, ParagraphStyle]) -> list:
    """Render either an amber student-authoring prompt box or clean student paragraphs."""
    flow = []
    if "[STUDENT AUTHORING BLOCK" in raw_block:
        formatted = "<br/>".join(xml_escape(line) for line in raw_block.splitlines())
        box = Table([[Paragraph(formatted, styles["placeholder"])]], colWidths=[170 * mm])
        box.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, -1), WARN_BG),
                    ("BOX", (0, 0), (-1, -1), 0.9, WARN_BORDER),
                    ("LEFTPADDING", (0, 0), (-1, -1), 8),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                    ("TOPPADDING", (0, 0), (-1, -1), 6),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
                ]
            )
        )
        flow.append(box)
        flow.append(Spacer(1, 4 * mm))
    else:
        paragraphs = [p.strip() for p in re.split(r"\n\s*\n", raw_block) if p.strip()]
        for p in paragraphs:
            joined = " ".join(line.strip() for line in p.splitlines())
            flow.append(Paragraph(xml_escape(joined), styles["body"]))
    return flow


def make_styled_table(headers: list[str], rows: list[list[str]], col_widths_mm: list[float], styles: dict) -> Table:
    data = [[Paragraph(xml_escape(h), styles["tbl_hdr"]) for h in headers]]
    for r in rows:
        data.append([Paragraph(xml_escape(c), styles["tbl_cell"]) for c in r])

    tbl = Table(data, colWidths=[w * mm for w in col_widths_mm], repeatRows=1)
    style_cmds = [
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.45, BORDER_GRAY),
        ("LEFTPADDING", (0, 0), (-1, -1), 4.5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4.5),
        ("TOPPADDING", (0, 0), (-1, -1), 3.8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.8),
    ]
    for idx in range(1, len(data)):
        if idx % 2 == 0:
            style_cmds.append(("BACKGROUND", (0, idx), (-1, idx), LIGHT_BG))
    tbl.setStyle(TableStyle(style_cmds))
    return tbl


def make_figure(filename: str, caption: str, max_width_mm: float, max_height_mm: float, styles: dict) -> KeepTogether:
    img_path = FIG_DIR / filename
    with PILImage.open(img_path) as im:
        w_px, h_px = im.size
    aspect = h_px / float(w_px)
    width_pt = max_width_mm * mm
    height_pt = width_pt * aspect
    if height_pt > max_height_mm * mm:
        height_pt = max_height_mm * mm
        width_pt = height_pt / aspect

    img = Image(str(img_path), width=width_pt, height=height_pt)
    img.hAlign = "CENTER"
    return KeepTogether([Spacer(1, 2 * mm), img, Paragraph(xml_escape(caption), styles["caption"])])


class PageTrackerDocTemplate(SimpleDocTemplate):
    """Records exact page number where Appendix A begins to verify the 8-10 page main body rule."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.appendix_start_page: int | None = None

    def afterFlowable(self, flowable):
        if getattr(flowable, "_is_appendix_marker", False) and self.appendix_start_page is None:
            self.appendix_start_page = self.page


def draw_header_footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(SLATE)
    canvas.drawString(
        20 * mm,
        A4[1] - 12 * mm,
        "CS414 Introduction to Data Science (2026-2027)  |  Track 8: Public Health, Hospital Capacity & Environment",
    )
    canvas.setStrokeColor(BORDER_GRAY)
    canvas.setLineWidth(0.5)
    canvas.line(20 * mm, A4[1] - 13.8 * mm, A4[0] - 20 * mm, A4[1] - 13.8 * mm)
    canvas.line(20 * mm, 14.5 * mm, A4[0] - 20 * mm, 14.5 * mm)
    canvas.drawRightString(A4[0] - 20 * mm, 10 * mm, f"Page {doc.page}")
    canvas.restoreState()


def compile_pdf(output_path: Path, sections: dict[str, str]) -> tuple[int, int]:
    styles = build_styles()
    doc = PageTrackerDocTemplate(
        str(output_path),
        pagesize=A4,
        leftMargin=20 * mm,
        rightMargin=20 * mm,
        topMargin=18 * mm,
        bottomMargin=18 * mm,
    )

    story = []
    # Title Banner
    story.append(
        Paragraph(
            "FACULTY OF COMPUTERS & INFORMATION — TANTA UNIVERSITY · CS414 SEMESTER PROJECT",
            styles["kicker"],
        )
    )
    story.append(
        Paragraph(
            "Healthcare Investment, Hospital Capacity, and Ambient PM2.5 Exposure as Drivers of National Life Expectancy (2000–2015)",
            styles["title"],
        )
    )
    roster_lines = [line.strip("- ").strip() for line in sections.get("TEAM_ROSTER", "").splitlines() if line.strip()]
    member_names = ", ".join(line.split("|")[1].strip() for line in roster_lines if "|" in line)
    story.append(
        Paragraph(
            f"Approved Track 8: Public Health & Environment  |  Team Members: {xml_escape(member_names)}",
            styles["subtitle"],
        )
    )
    story.append(HRFlowable(width="100%", thickness=1.1, color=NAVY, spaceAfter=6))

    # --- Section 1 ---
    story.append(Paragraph("1. Problem Statement & Testable Research Question", styles["h1"]))
    story.extend(render_narrative_block(sections["1_PROBLEM_AND_QUESTION"], styles))

    # --- Section 2 ---
    story.append(Paragraph("2. Multi-Source Data Provenance, Caching & Integration", styles["h1"]))
    story.extend(render_narrative_block(sections["2_DATA_AND_INTEGRATION"], styles))
    story.append(
        make_styled_table(
            ["Source", "Dataset / Indicator", "Authority & Licence", "Raw Records", "Local Cache File"],
            [
                ["Source A (CSV)", "WHO Life Expectancy (22 cols, 2000–2015)", "WHO GHO & UN Open Data", "2,938 rows", "`data/raw/Life Expectancy Data.csv`"],
                ["Source B (API)", "`EN.ATM.PM25.MC.M3` PM2.5 Exposure (µg/m³)", "World Bank API v2 (CC BY 4.0)", "4,256 recs", "`data/raw/wb_pm25_raw.json`"],
                ["Source B (API)", "`SP.URB.TOTL.IN.ZS` Urban Population (%)", "World Bank API v2 (CC BY 4.0)", "4,256 recs", "`data/raw/wb_urbanization_raw.json`"],
                ["Source B (API)", "`SH.MED.BEDS.ZS` Hospital Beds (/1,000)", "World Bank API v2 (CC BY 4.0)", "4,256 recs", "`data/raw/wb_hospital_beds_raw.json`"],
                ["Source B (API)", "Country Metadata (`/v2/country` ISO3 & Income)", "World Bank API v2 (CC BY 4.0)", "296 entries", "`data/raw/wb_countries_meta.json`"],
            ],
            [24, 50, 38, 20, 38],
            styles,
        )
    )
    story.append(Paragraph("Table 1: Multi-source provenance, open-data licensing, and offline batch cache inventory.", styles["caption"]))

    # --- Section 3 ---
    story.append(Paragraph("3. Programmatic Cleaning Pipeline & Before/After Audit", styles["h1"]))
    story.extend(render_narrative_block(sections["3_CLEANING_PIPELINE"], styles))
    story.append(
        make_styled_table(
            ["Pipeline Snapshot", "Rows × Cols", "Bad Hdrs", "Dups", "Missing Cells (%)", "Key Cleaning Transformation"],
            [
                ["1. BEFORE: WHO CSV (Raw)", "2,938 × 22", "8", "0", "2,563 (3.97%)", "Untouched raw CSV baseline"],
                ["2. AFTER: WHO CSV (Cleaned)", "2,928 × 23", "0", "0", "3,327 (4.94%)", "Regex snake_case; dropped 10 missing-target microstates; 814 unit/sentinel errors -> NaN"],
                ["3. BEFORE: WB PM2.5 (Raw JSON)", "4,256 × 6", "0", "0", "288 (1.13%)", "Contains 79 regional aggregates & string years"],
                ["4. AFTER: WB Sovereign Panel", "3,472 × 8", "0", "0", "1,795 (6.46%)", "Filtered 79 aggregates (`region_id != NA`); cast int64 year; merged 3 indicators"],
                ["5. MERGED Multi-Source Panel", "2,928 × 30", "0", "0", "4,358 (4.96%)", "Harmonized 26 country names (rescued 416 rows); 100.0% `one_to_one` join"],
            ],
            [41, 20, 15, 13, 25, 56],
            styles,
        )
    )
    story.append(Paragraph("Table 2: Before-vs-after programmatic cleaning and integration data-audit summary.", styles["caption"]))

    # --- Section 4 ---
    story.append(Paragraph("4. Missing-Value Diagnosis & Imputation Strategy Benchmark", styles["h1"]))
    story.extend(render_narrative_block(sections["4_MISSINGNESS_AND_IMPUTATION"], styles))
    story.append(
        make_figure(
            "fig1_missingno_diagnosis.png",
            "Figure 1: Completeness bar chart and missingness matrix sorted by year (2000->2015) and World Bank income group (n = 2,928).",
            max_width_mm=170,
            max_height_mm=74,
            styles=styles,
        )
    )
    story.append(
        make_styled_table(
            ["World Bank Income Tier", "Rows (n)", "`total_expenditure` Missing %", "`hospital_beds` Missing %", "`gdp` Missing %", "`schooling` Missing %"],
            [
                ["Low income", "400", "16.50%", "68.00%", "24.25%", "14.75%"],
                ["Lower middle income", "736", "6.25%", "56.79%", "17.66%", "4.48%"],
                ["Upper middle income", "880", "6.48%", "28.18%", "13.64%", "2.73%"],
                ["High income", "912", "6.25%", "10.20%", "10.53%", "7.68%"],
            ],
            [40, 18, 32, 32, 24, 24],
            styles,
        )
    )
    story.append(Paragraph("Table 3: Missingness gradient across World Bank income tiers confirming structured MAR missingness.", styles["caption"]))
    story.append(
        make_styled_table(
            ["Imputation Strategy on `total_expenditure`", "Rows (2015 Kept)", "Holdout MAE", "Holdout RMSE", "Mean (SD) %", "Median (IQR) %", "Variance Shift"],
            [
                ["0. Observed Baseline (Pre-Imputation)", "2,702 (2)", "—", "—", "5.93 (2.48)", "5.75 (3.23)", "0.00%"],
                ["1. Listwise Deletion (`dropna` all cols)", "823 (2)", "—", "—", "5.81 (2.19)", "5.81 (2.79)", "-22.23%"],
                ["2. `SimpleImputer(strategy='mean')`", "2,928 (183)", "1.8223", "2.3420", "5.93 (2.39)", "5.93 (2.96)", "-7.72%"],
                ["3. `SimpleImputer(strategy='median')`", "2,928 (183)", "1.8212", "2.3509", "5.92 (2.39)", "5.75 (2.96)", "-7.68%"],
                ["4. Unscaled `KNNImputer(k=5)` (No Scaler)", "2,928 (183)", "2.0465", "2.7071", "5.94 (2.43)", "5.79 (3.12)", "-3.98%"],
                ["5. Scaled `KNNImputer` (`StandardScaler` + k=5)", "2,928 (183)", "0.8342", "1.3687", "5.95 (2.45)", "5.78 (3.18)", "-2.67%"],
            ],
            [50, 24, 18, 19, 21, 21, 17],
            styles,
        )
    )
    story.append(Paragraph("Table 4: Five-strategy benchmark on `total_expenditure` (15% masked holdout n = 405, `RANDOM_SEED = 42`).", styles["caption"]))
    story.append(
        make_figure(
            "fig2_imputation_distributions.png",
            "Figure 2: Before-vs-after healthcare expenditure density (Panel A) and quartile spread comparison (Panel B).",
            max_width_mm=170,
            max_height_mm=72,
            styles=styles,
        )
    )

    # --- Section 5 ---
    story.append(Paragraph("5. Exploratory Data Analysis, Statistical Tests & Visual Findings", styles["h1"]))
    story.extend(render_narrative_block(sections["5_STATISTICS_AND_VISUAL_FINDINGS"], styles))
    story.append(
        make_styled_table(
            ["Variable (Unit)", "Mean", "SD", "Median", "IQR", "Min – Max", "Skew", "Shapiro p"],
            [
                ["Life Expectancy (years)", "69.22", "9.52", "72.10", "12.60", "36.30 – 89.00", "-0.64", "7.36e-29"],
                ["Ambient PM2.5 Exposure (µg/m³)", "25.43", "15.02", "21.79", "16.49", "4.02 – 124.66", "+1.59", "1.71e-41"],
                ["Urban Population (% of total)", "54.69", "22.61", "55.35", "37.44", "8.04 – 100.00", "-0.02", "8.04e-23"],
                ["Healthcare Expenditure (% govt.)", "5.95", "2.45", "5.78", "3.18", "0.37 – 17.60", "+0.59", "1.84e-20"],
                ["Hospital Beds (per 1,000 people)", "2.98", "2.41", "2.25", "3.20", "0.20 – 14.67", "+1.38", "8.37e-44"],
                ["Expected Schooling (years)", "12.10", "3.19", "12.40", "4.20", "2.80 – 20.70", "-0.26", "9.84e-11"],
                ["UN Income Composition (0–1)", "0.65", "0.16", "0.68", "0.27", "0.25 – 0.95", "-0.34", "3.73e-26"],
                ["GDP per Capita (USD)", "6,886.7", "13,362.4", "1,781.0", "5,061.2", "1.68 – 119,173", "+3.46", "2.55e-66"],
            ],
            [48, 16, 17, 16, 15, 26, 14, 18],
            styles,
        )
    )
    story.append(Paragraph("Table 5: Parametric and non-parametric descriptive statistics with Shapiro-Wilk normality audit (n = 2,928).", styles["caption"]))
    story.append(
        make_styled_table(
            ["Driver Variable (Unit)", "Panel Pearson r", "Panel Spearman rho", "Country-Mean rho (n=183)", "Country p-value", "Observed-Only rho"],
            [
                ["UN Income Composition Index (0–1)", "+0.892", "+0.905", "+0.916", "6.37e-74", "+0.885 (n=2,638)"],
                ["Expected Schooling (years)", "+0.792", "+0.830", "+0.847", "1.46e-51", "+0.810 (n=2,742)"],
                ["GDP per Capita (USD)", "+0.455", "+0.655", "+0.841", "3.55e-50", "+0.651 (n=2,485)"],
                ["Urban Population (% of total)", "+0.644", "+0.682", "+0.694", "1.13e-27", "+0.682 (n=2,928)"],
                ["Hospital Beds (per 1,000 people)", "+0.474", "+0.577", "+0.625", "3.07e-21", "+0.409 (n=1,897)"],
                ["Healthcare Expenditure (% govt. spend)", "+0.236", "+0.311", "+0.372", "2.18e-07", "+0.294 (n=2,702)"],
                ["Ambient PM2.5 Exposure (µg/m³)", "-0.288", "-0.407", "-0.403", "1.56e-08", "-0.407 (n=2,928)"],
                ["Adult Mortality (per 1,000 adults)", "-0.696", "-0.650", "-0.918", "1.78e-74", "-0.650 (n=2,928)"],
            ],
            [50, 22, 24, 27, 21, 26],
            styles,
        )
    )
    story.append(Paragraph("Table 6: Multi-level correlations with national `life_expectancy` and pre-imputation sensitivity bounds.", styles["caption"]))
    story.append(
        make_styled_table(
            ["Hypothesis Test (`scipy.stats`)", "Compared Groups & Sample Sizes", "Group Medians (Years)", "Test Statistic & p-value", "Effect Size / Magnitude"],
            [
                [
                    "Test 1: Kruskal-Wallis across PM2.5 Tiers",
                    "Low `<15` (n=684), Mod. `15–35` (n=1,628), High `>35 µg/m³` (n=616)",
                    "75.40 vs. 72.10 vs. 63.85 yrs",
                    "H = 462.67, p = 3.40e-101",
                    "epsilon^2 = 0.158 (-11.55 yr drop)",
                ],
                [
                    "Test 2A: Mann-Whitney U Buffering (Composite Capacity in High PM2.5)",
                    "Strong Capacity (n=523) vs. Weak Capacity (n=941) inside PM2.5 >= 21.79 µg/m³",
                    "72.50 vs. 64.20 yrs",
                    "U = 342,570.0, p = 7.04e-36",
                    "+8.30 yr median longevity buffer",
                ],
                [
                    "Test 2B: Mann-Whitney U Buffering (Spending Alone in High PM2.5)",
                    "Expenditure `>=5.78%` (n=599) vs. `<5.78%` (n=865) inside PM2.5 >= 21.79 µg/m³",
                    "71.10 vs. 65.60 yrs",
                    "U = 306,782.5, p = 9.90e-10",
                    "+5.50 yr median longevity buffer",
                ],
            ],
            [36, 46, 26, 32, 30],
            styles,
        )
    )
    story.append(Paragraph("Table 7: Summary of non-parametric group hypothesis tests from `scipy.stats`.", styles["caption"]))

    story.append(
        make_figure(
            "fig3_chart1_driver_correlations.png",
            "Figure 3 (Chart 1): Ranked Spearman correlation profile comparing full panel (n = 2,928) and independent country means (n = 183).",
            max_width_mm=168,
            max_height_mm=82,
            styles=styles,
        )
    )
    story.append(
        make_figure(
            "fig4_chart2_pm25_vs_life_expectancy.png",
            "Figure 4 (Chart 2): Country-level ambient PM2.5 exposure (µg/m³) vs. mean life expectancy (years) across World Bank income groups.",
            max_width_mm=168,
            max_height_mm=84,
            styles=styles,
        )
    )
    story.append(
        make_figure(
            "fig5_chart3_healthcare_and_beds.png",
            "Figure 5 (Chart 3): Healthcare expenditure (%) and hospital bed capacity (beds per 1,000 people) vs. national life expectancy (years).",
            max_width_mm=170,
            max_height_mm=72,
            styles=styles,
        )
    )
    story.append(
        make_figure(
            "fig6_chart4_healthcare_buffering_violin.png",
            "Figure 6 (Chart 4): Stratified violin/quartile distribution showing the +8.30-year median healthcare buffer in high-PM2.5 settings (p = 7.04e-36).",
            max_width_mm=168,
            max_height_mm=82,
            styles=styles,
        )
    )
    story.append(
        make_figure(
            "fig7_chart5_temporal_trajectories.png",
            "Figure 7 (Chart 5): Longitudinal 16-year trajectories (2000–2015, 95% CI) of life expectancy (years) and PM2.5 exposure (µg/m³) by income tier.",
            max_width_mm=170,
            max_height_mm=72,
            styles=styles,
        )
    )

    # --- Section 6 ---
    story.append(Paragraph("6. Ethical Evaluation (Dataset & Pipeline Bias) and Conclusion", styles["h1"]))
    story.extend(render_narrative_block(sections["6_ETHICS_AND_CONCLUSION"], styles))
    story.append(
        make_styled_table(
            ["WB Income Group", "Rows", "Beds Imputed %", "Beds Obs. vs. KNN Med.", "Exp. Imputed %", "Post-Clean `bmi` NaN %", "Post-Clean `HDI=0` NaN %"],
            [
                ["Low income", "400", "68.0%", "0.74 vs. 0.74 (Global=2.84)", "16.5%", "15.0%", "20.0%"],
                ["Lower middle income", "736", "56.8%", "1.10 vs. 1.06 (Global=2.84)", "6.2%", "13.9%", "9.8%"],
                ["Upper middle income", "880", "28.2%", "2.52 vs. 2.45 (Global=2.84)", "6.5%", "19.3%", "7.4%"],
                ["High income", "912", "10.2%", "4.08 vs. 3.96 (Global=2.84)", "6.2%", "36.1%", "8.0%"],
            ],
            [33, 14, 21, 38, 21, 21, 22],
            styles,
        )
    )
    story.append(Paragraph("Table 8: Quantitative subgroup audit of cleaning recodings and KNN imputation effects across income groups.", styles["caption"]))
    story.append(
        make_styled_table(
            ["Exact Column(s)", "Affected Group(s)", "Our Pipeline Decision", "Quantified Bias / Ethical Risk & Mitigation"],
            [
                [
                    "`life_expectancy`, `wb_country_name`",
                    "10 SIDS & European Microstates (`Cook Islands`, `Niue`, `Nauru`, `Tuvalu`, `Palau`, `Marshall Is.`, `Dominica`, `St. Kitts`, `Monaco`, `San Marino`)",
                    "Dropped 10 single-year (2013) rows missing target `life_expectancy` + World Bank `inner` join",
                    "Excludes climate-vulnerable Pacific islands from conclusions; logged all 10 territories explicitly and bounded scope to 183 sovereign nations.",
                ],
                [
                    "`hospital_beds_per_1000`, `total_expenditure`",
                    "`Low income` countries (n=400; 68.0% missing beds) & conflict states (`Somalia` 16/16, `North Korea` 16/16, `South Sudan` 13/16)",
                    "Imputed via `StandardScaler` + `KNNImputer(k=5, distance)`",
                    "Preserved Low-Income bed median (`0.74` vs. `2.84` global-median counterfactual), but synthesizes 100% of Somalia/North Korea spend from peers and raises bed rho (`+0.409` -> `+0.577`); disclosed observed-only bounds.",
                ],
                [
                    "`bmi`, `income_composition_of_resources`",
                    "`High income` nations (36.1% post-clean `bmi` NaN rate) & `Low income` nations (20.0% `HDI == 0` sentinel rate)",
                    "Recoded `bmi` outside `[10, 60]` (629 cells) and `HDI == 0.0` (130 cells) to `NaN`",
                    "Raw Kaggle WHO `bmi` mixed % overweight adults with mean BMI, so capping at 60 disproportionately masked High-Income nations; excluded `bmi` from primary causal claims.",
                ],
                [
                    "`pm25_ug_m3`, `hospital_beds_per_1000`, `hiv_aids`",
                    "Rural & peri-urban industrial/slum communities within `Low` & `Lower middle income` countries (e.g., `Egypt`, `India`, `Nigeria`)",
                    "National annual aggregation (183 countries × 16 years)",
                    "Low individual re-identification risk, but no individual opt-out from satellite/registry surveillance, and national bed averages risk ecological-fallacy misallocation away from polluted peri-urban districts.",
                ],
            ],
            [35, 40, 34, 61],
            styles,
        )
    )
    story.append(Paragraph("Table 9: Dataset-specific and pipeline-induced ethics matrix naming exact columns, groups, and decisions.", styles["caption"]))

    # --- APPENDICES (Placed strictly after the 8-10 page main report body) ---
    story.append(PageBreak())
    app_title = Paragraph("Appendix A: Complete AI-Use Disclosure Log (Section 5 Compliance)", styles["h1"])
    app_title._is_appendix_marker = True
    story.append(app_title)
    story.append(
        Paragraph(
            xml_escape(
                "Per Section 5 of the CS414 guidelines, AI-assisted code cells in `fetch_data.py` and `notebook.ipynb` are tagged `# AI-assisted`, all empirical outputs were verified on our local dataset, and all report narrative sections are authored by the student team."
            ),
            styles["body"],
        )
    )
    story.append(
        make_styled_table(
            ["Step / Date", "Tool", "Task Assisted", "Student Modifications & Checks", "Verification Performed"],
            [
                ["Step 1 (9 Dec 2026)", "Antigravity AI", "Batch downloader `fetch_data.py` for WHO CSV & World Bank v2 JSONs", "Enforced relative `data/raw/` paths and non-null JSON payload assertions", "Verified offline `[CACHE HIT]` re-run and SHA-256 hashes of all 5 raw files"],
                ["Step 2 (9 Dec 2026)", "Antigravity AI", "Section 1 offline loader & pre-cleaning audit functions", "Used `repr(col)` to expose 8 trailing/double-space WHO column headers", "Clean-kernel execution confirming `2,938×22` CSV, 79 WB aggregates, 30 mismatches"],
                ["Step 3 (10 Dec 2026)", "Antigravity AI", "Section 2 cleaning, country harmonization & `one_to_one` merge", "Replaced blind `1.5*IQR` deletion with domain/sentinel `NaN` recoding; audited 26 mappings", "Verified `2,928/2,928` (100%) harmonized join vs. 416 rows lost naively"],
                ["Step 4 (10 Dec 2026)", "Antigravity AI", "Section 3 `missingno` plots & 5-strategy imputation benchmark", "Added `StandardScaler` + `Unscaled KNN` control (`MAE 2.047` -> `0.834`); kept `*_was_imputed` flags", "Checked 2015 predictions (`Egypt`, `Sweden`, `USA`) & `0` remaining NaNs"],
                ["Step 5 (10 Dec 2026)", "Antigravity AI", "Section 4 `scipy.stats` tests & 5 Seaborn/Matplotlib charts", "Added `n=183` country-mean & pre-imputation sensitivity correlations; verified axis units", "Cross-checked all statistics & 5 rendered PNG figures in clean kernel"],
                ["Step 6 (10 Dec 2026)", "Antigravity AI", "Section 5 subgroup ethics audit & ReportLab PDF table/figure layout", "Exposed 36.1% High-Income `bmi` recoding bias & Somalia/North Korea synthesis; wrote report prose ourselves", "Ran 22-point hygiene audit (`0` errors, `0` absolute paths, `8–10` page main body check)"],
            ],
            [24, 21, 38, 45, 42],
            styles,
        )
    )

    story.append(Spacer(1, 6 * mm))
    story.append(Paragraph("Appendix B: Individual Team Member Contributions", styles["h1"]))
    contrib_rows = []
    for line in roster_lines:
        parts = [p.strip() for p in line.split("|")]
        if len(parts) >= 3:
            contrib_rows.append([parts[0], parts[1], parts[2]])
    story.append(
        make_styled_table(
            ["Role / Slot", "Student Name", "Owned Code Cells, Report Section & Presentation Segment"],
            contrib_rows,
            [26, 40, 104],
            styles,
        )
    )

    doc.build(story, onFirstPage=draw_header_footer, onLaterPages=draw_header_footer)
    total_pages = len(PdfReader(str(output_path)).pages)
    main_body_pages = (doc.appendix_start_page - 1) if doc.appendix_start_page else total_pages
    return main_body_pages, total_pages


def main() -> None:
    sections, has_placeholders = parse_student_markdown(SECTIONS_MD)

    if has_placeholders and "--allow-preview" not in sys.argv:
        main_pages, total_pages = compile_pdf(PREVIEW_PDF, sections)
        print(f"[PREVIEW BUILT] {PREVIEW_PDF}")
        print(f"  Main report body pages : {main_pages} pages (Target rule: 8 to 10 pages)")
        print(f"  Appendices A & B pages : {total_pages - main_pages} pages (Total PDF = {total_pages} pages)")
        print(
            "\n[SECTION 5 ACADEMIC INTEGRITY GUARD]:\n"
            "  Unedited `[STUDENT AUTHORING BLOCK ...]` or `[Student Name ...]` placeholders are still in:\n"
            f"    {SECTIONS_MD}\n"
            "  Replace each prompt box with your team's own words, then re-run this script to generate:\n"
            f"    {FINAL_SUBMISSION_PDF}"
        )
        return

    target = PREVIEW_PDF if has_placeholders else FINAL_SUBMISSION_PDF
    main_pages, total_pages = compile_pdf(target, sections)
    print(f"[COMPILED PDF] {target}")
    print(f"  Main report body pages : {main_pages} pages (Required: 8 to 10 pages)")
    print(f"  Appendices A & B pages : {total_pages - main_pages} pages (Total PDF = {total_pages} pages)")
    if not (8 <= main_pages <= 10):
        raise SystemExit(
            f"PAGE COUNT WARNING: Main body is {main_pages} pages, outside the required 8 to 10 pages! Adjust paragraph length."
        )
    print("  [PASS] Main report body strictly satisfies the 8 to 10 page requirement!")


if __name__ == "__main__":
    main()
