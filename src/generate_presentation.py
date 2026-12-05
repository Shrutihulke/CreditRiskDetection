
from pathlib import Path
import matplotlib.pyplot as plt

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

# --------------------------------------------------
# PROJECT PATHS
# --------------------------------------------------

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "presentation"
OUTPUT.mkdir(exist_ok=True)

PPT_FILE = OUTPUT / "Credit_Risk_Analytics_Presentation.pptx"

# --------------------------------------------------
# PRESENTATION SETUP
# --------------------------------------------------

prs = Presentation()
prs.slide_width = Inches(13.33)
prs.slide_height = Inches(7.5)

BG = RGBColor(245, 247, 250)
NAVY = RGBColor(25, 45, 75)
BLUE = RGBColor(48, 105, 170)
DARK = RGBColor(45, 52, 60)
WHITE = RGBColor(255, 255, 255)
GREEN = RGBColor(40, 130, 90)

def add_background(slide):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 0, 0,
        prs.slide_width, prs.slide_height
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = BG
    shape.line.fill.background()

    # Send background behind all other shapes
    slide.shapes._spTree.remove(shape._element)
    slide.shapes._spTree.insert(2, shape._element)


def add_title(slide, title, subtitle=None):
    box = slide.shapes.add_textbox(
        Inches(0.6), Inches(0.35),
        Inches(12), Inches(0.7)
    )
    p = box.text_frame.paragraphs[0]
    p.text = title
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = NAVY

    if subtitle:
        box = slide.shapes.add_textbox(
            Inches(0.65), Inches(1.05),
            Inches(12), Inches(0.4)
        )
        p = box.text_frame.paragraphs[0]
        p.text = subtitle
        p.font.size = Pt(12)
        p.font.color.rgb = DARK


def add_bullets(slide, items, top=1.6):
    box = slide.shapes.add_textbox(
        Inches(0.9), Inches(top),
        Inches(11.6), Inches(5.3)
    )
    tf = box.text_frame
    tf.word_wrap = True

    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = item
        p.font.size = Pt(21)
        p.font.color.rgb = DARK
        p.space_after = Pt(18)
        p.level = 0


def add_slide(title, bullets, subtitle=None):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background(slide)
    add_title(slide, title, subtitle)
    add_bullets(slide, bullets)
    return slide


def add_chart_slide(title, chart_path, subtitle=None):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background(slide)
    add_title(slide, title, subtitle)
    slide.shapes.add_picture(
        str(chart_path),
        Inches(2.0), Inches(1.55),
        width=Inches(9.3), height=Inches(5.3)
    )
    return slide


def create_bar_chart(filename, labels, values, title, ylabel):
    path = OUTPUT / filename
    plt.figure(figsize=(9, 5))
    bars = plt.bar(labels, values)
    plt.title(title, fontsize=15)
    plt.ylabel(ylabel)
    plt.grid(axis="y", alpha=0.25)

    for bar, value in zip(bars, values):
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height(),
            f"{value:.2f}%",
            ha="center", va="bottom"
        )

    plt.tight_layout()
    plt.savefig(path, dpi=180)
    plt.close()
    return path


# --------------------------------------------------
# SLIDE 1: TITLE
# --------------------------------------------------

slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide)

box = slide.shapes.add_textbox(
    Inches(1), Inches(2),
    Inches(11.3), Inches(2.5)
)

tf = box.text_frame
p = tf.paragraphs[0]
p.text = "CONSUMER LENDING"
p.font.size = Pt(38)
p.font.bold = True
p.font.color.rgb = NAVY
p.alignment = PP_ALIGN.CENTER

p = tf.add_paragraph()
p.text = "RISK INSIGHTS THROUGH DATA-DRIVEN ANALYTICS"
p.font.size = Pt(25)
p.font.bold = True
p.font.color.rgb = BLUE
p.alignment = PP_ALIGN.CENTER

p = tf.add_paragraph()
p.text = "\nA Statistical Analysis and Business Recommendations Project"
p.font.size = Pt(17)
p.font.color.rgb = DARK
p.alignment = PP_ALIGN.CENTER


# --------------------------------------------------
# SLIDE 2: PROBLEM STATEMENT
# --------------------------------------------------

add_slide(
    "1. Business Problem",
    [
        "Consumer lending institutions face the risk of repayment failure.",
        "Poor assessment can lead to increased defaults and financial losses.",
        "Historical applicant and previous-loan data can reveal useful risk patterns.",
        "Objective: identify risk indicators and recommend responsible lending practices."
    ]
)


# --------------------------------------------------
# SLIDE 3: PROJECT OBJECTIVES
# --------------------------------------------------

add_slide(
    "2. Project Objectives",
    [
        "Clean and validate applicant and previous-loan datasets.",
        "Perform univariate, bivariate and multivariate analysis.",
        "Study relationships between financial attributes and loan default.",
        "Apply statistical hypothesis tests.",
        "Translate analytical findings into practical business recommendations."
    ]
)


# --------------------------------------------------
# SLIDE 4: DATASET OVERVIEW
# --------------------------------------------------

add_slide(
    "3. Dataset Overview",
    [
        "Applicant dataset: 307,511 records and 122 original columns.",
        "Previous-loan dataset: 1,670,214 records and 37 original columns.",
        "Target variable: TARGET.",
        "TARGET = 0: no recorded payment difficulty.",
        "TARGET = 1: payment difficulty / default indicator.",
        "Overall observed default rate: approximately 8.07%."
    ]
)


# --------------------------------------------------
# SLIDE 5: DATA CLEANING
# --------------------------------------------------

add_slide(
    "4. Data Cleaning and Validation",
    [
        "Checked missing values and duplicate identifiers.",
        "Handled DAYS_EMPLOYED = 365243 as a special unavailable placeholder.",
        "Created outlier and anomaly flags instead of automatically deleting records.",
        "Identified two negative previous-loan down-payment records.",
        "Validated financial columns and checked for infinite values.",
        "Generated cleaned datasets and feature-screening reports."
    ]
)


# --------------------------------------------------
# SLIDE 6: EXPLORATORY DATA ANALYSIS
# --------------------------------------------------

add_slide(
    "5. Exploratory Data Analysis",
    [
        "Univariate analysis: income, credit, age, education and employment.",
        "Bivariate analysis: financial and demographic attributes against TARGET.",
        "Multivariate analysis: income × credit × default.",
        "Age × occupation × default analysis.",
        "Housing conditions × external credit scores analysis.",
        "Correlation analysis to examine relationships among numerical variables."
    ]
)


# --------------------------------------------------
# SLIDE 7: DEFAULT RATE
# --------------------------------------------------

default_chart = create_bar_chart(
    "default_rate.png",
    ["No payment difficulty", "Payment difficulty"],
    [91.93, 8.07],
    "Applicant Target Distribution",
    "Share of applicants (%)"
)

add_chart_slide(
    "6. Overall Target Distribution",
    default_chart,
    "Approximately 8.07% of applicants are in TARGET = 1."
)


# --------------------------------------------------
# SLIDE 8: HYPOTHESIS TESTING
# --------------------------------------------------

add_slide(
    "7. Statistical Hypothesis Testing",
    [
        "Income: no statistically significant difference in mean income (p = 0.465).",
        "Gender: statistically significant association with TARGET.",
        "Education: statistically significant association with TARGET.",
        "Previous rejection: statistically significant association with current default.",
        "Chi-square tests were used for categorical associations; Welch's t-test was used for income means.",
        "Statistical significance does not establish causation."
    ]
)


# --------------------------------------------------
# SLIDE 9: PREVIOUS REJECTION FINDING
# --------------------------------------------------

rejection_chart = create_bar_chart(
    "previous_rejection_default_rate.png",
    ["No previous rejection", "Previous rejection"],
    [7.07, 10.32],
    "Default Rate by Previous Rejection History",
    "Default rate (%)"
)

add_chart_slide(
    "8. Previous Rejection and Current Default",
    rejection_chart,
    "Chi-square = 921.83 | df = 1 | p = 1.76 × 10⁻²⁰²"
)


# --------------------------------------------------
# SLIDE 10: BUSINESS RECOMMENDATIONS
# --------------------------------------------------

add_slide(
    "9. Business Recommendations",
    [
        "Strengthen income verification and repayment affordability assessment.",
        "Review existing credit exposure and repayment obligations.",
        "Use previous rejection history as a supplementary review indicator.",
        "Investigate inconsistencies in employment and financial information.",
        "Use external credit scores alongside other relevant financial evidence.",
        "Monitor portfolio default rates and periodically review lending policies."
    ]
)


# --------------------------------------------------
# SLIDE 11: RESPONSIBLE LENDING
# --------------------------------------------------

add_slide(
    "10. Responsible Credit Assessment",
    [
        "Do not use gender as an adverse lending decision criterion.",
        "Do not automatically reject applicants based on education or previous rejection.",
        "Use enhanced verification when financial information raises concerns.",
        "Refer incomplete or conflicting applications for manual review.",
        "Keep decisions transparent, fair and based on relevant financial evidence."
    ]
)


# --------------------------------------------------
# SLIDE 12: LIMITATIONS AND CONCLUSION
# --------------------------------------------------

add_slide(
    "11. Limitations and Conclusion",
    [
        "The analysis identifies associations, not causal relationships.",
        "No independently verified industry benchmark was supplied.",
        "The previous-loan test uses applicants matched to available loan-history records.",
        "Statistical significance does not necessarily imply commercial significance.",
        "The project demonstrates how statistical analytics can support informed lending decisions.",
        "Scope: data analytics and statistics; no machine learning or AI prediction model."
    ]
)


# --------------------------------------------------
# SAVE PRESENTATION
# --------------------------------------------------

prs.save(PPT_FILE)

print("\n========================================")
print("PRESENTATION GENERATED SUCCESSFULLY")
print("========================================")
print(f"Slides: {len(prs.slides)}")
print(f"File: {PPT_FILE}")
