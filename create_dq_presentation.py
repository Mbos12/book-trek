"""
Generate a creative PowerPoint presentation about Data Quality (DQ) in AI.
5 slides with modern, visually appealing layouts.
"""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
import os

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

# ── Color palette ──────────────────────────────────────────────
DARK_BG       = RGBColor(0x0F, 0x0F, 0x1A)   # near-black indigo
ACCENT_BLUE   = RGBColor(0x00, 0x96, 0xFF)   # vibrant blue
ACCENT_CYAN   = RGBColor(0x00, 0xE5, 0xCC)   # teal/cyan
ACCENT_PURPLE = RGBColor(0x7B, 0x2F, 0xFF)   # electric purple
ACCENT_PINK   = RGBColor(0xFF, 0x3C, 0xAC)   # hot pink
WHITE         = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT_GRAY    = RGBColor(0xBB, 0xBB, 0xCC)
MID_GRAY      = RGBColor(0x88, 0x88, 0x99)
CARD_BG       = RGBColor(0x1A, 0x1A, 0x2E)   # slightly lighter card


def add_dark_bg(slide):
    """Fill entire slide with dark background."""
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = DARK_BG


def add_shape_block(slide, left, top, width, height, fill_color, corner_radius=Inches(0.2)):
    """Add a rounded rectangle card."""
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    shape.line.fill.background()
    shape.shadow.inherit = False
    # Adjust corner rounding
    shape.adjustments[0] = 0.05
    return shape


def add_accent_bar(slide, left, top, width, height, color):
    """Add a thin accent bar (rectangle)."""
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, left, top, width, height
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    return shape


def add_circle(slide, left, top, size, color, opacity=1.0):
    """Add a decorative circle."""
    shape = slide.shapes.add_shape(
        MSO_SHAPE.OVAL, left, top, size, size
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    return shape


def set_text(tf, text, font_size=18, color=WHITE, bold=False, alignment=PP_ALIGN.LEFT, font_name="Calibri"):
    """Set text in a text frame."""
    tf.clear()
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.color.rgb = color
    p.font.bold = bold
    p.font.name = font_name
    p.alignment = alignment
    return p


def add_paragraph(tf, text, font_size=18, color=WHITE, bold=False, alignment=PP_ALIGN.LEFT, space_before=Pt(6), font_name="Calibri"):
    """Add a paragraph to existing text frame."""
    p = tf.add_paragraph()
    p.text = text
    p.font.size = Pt(font_size)
    p.font.color.rgb = color
    p.font.bold = bold
    p.font.name = font_name
    p.alignment = alignment
    if space_before:
        p.space_before = space_before
    return p


# ═══════════════════════════════════════════════════════════════
# SLIDE 1 – Title Slide
# ═══════════════════════════════════════════════════════════════
slide1 = prs.slides.add_slide(prs.slide_layouts[6])  # blank
add_dark_bg(slide1)

# Decorative circles (abstract data nodes)
circles_data = [
    (Inches(0.5), Inches(0.5), Inches(1.2), ACCENT_PURPLE),
    (Inches(11.5), Inches(0.3), Inches(0.9), ACCENT_BLUE),
    (Inches(10.0), Inches(5.8), Inches(1.5), ACCENT_CYAN),
    (Inches(0.8), Inches(5.5), Inches(0.7), ACCENT_PINK),
    (Inches(12.0), Inches(3.0), Inches(0.5), ACCENT_PURPLE),
    (Inches(2.0), Inches(6.2), Inches(0.4), ACCENT_BLUE),
]
for cx, cy, cs, cc in circles_data:
    c = add_circle(slide1, cx, cy, cs, cc)
    c.fill.fore_color.brightness = 0.3

# Gradient accent bar at top
add_accent_bar(slide1, Inches(0), Inches(0), prs.slide_width, Inches(0.06), ACCENT_BLUE)

# Title
txBox = slide1.shapes.add_textbox(Inches(1.5), Inches(1.8), Inches(10), Inches(1.2))
tf = txBox.text_frame
set_text(tf, "DATA QUALITY", font_size=54, color=WHITE, bold=True, alignment=PP_ALIGN.CENTER, font_name="Calibri Light")
add_paragraph(tf, "IN ARTIFICIAL INTELLIGENCE", font_size=54, color=ACCENT_CYAN, bold=True, alignment=PP_ALIGN.CENTER, font_name="Calibri Light", space_before=Pt(0))

# Subtitle
txBox2 = slide1.shapes.add_textbox(Inches(2.5), Inches(4.0), Inches(8), Inches(1.0))
tf2 = txBox2.text_frame
set_text(tf2, "Why the quality of your data determines the intelligence of your AI", font_size=22, color=LIGHT_GRAY, bold=False, alignment=PP_ALIGN.CENTER)

# Bottom accent line
add_accent_bar(slide1, Inches(5.5), Inches(5.3), Inches(2.3), Inches(0.04), ACCENT_CYAN)

# Tag line chips
chip_data = [("Accuracy", 4.0), ("Completeness", 5.8), ("Consistency", 8.0)]
for label, x in chip_data:
    chip = add_shape_block(slide1, Inches(x), Inches(5.8), Inches(1.6), Inches(0.45), CARD_BG)
    chip_tf = chip.text_frame
    chip_tf.word_wrap = False
    set_text(chip_tf, label, font_size=13, color=ACCENT_CYAN, bold=False, alignment=PP_ALIGN.CENTER)
    chip_tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    chip.text_frame.paragraphs[0].space_before = Pt(0)

# ═══════════════════════════════════════════════════════════════
# SLIDE 2 – What is Data Quality?
# ═══════════════════════════════════════════════════════════════
slide2 = prs.slides.add_slide(prs.slide_layouts[6])
add_dark_bg(slide2)
add_accent_bar(slide2, Inches(0), Inches(0), prs.slide_width, Inches(0.06), ACCENT_PURPLE)

# Section label
txLabel = slide2.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(4), Inches(0.4))
set_text(txLabel.text_frame, "01  |  FOUNDATIONS", font_size=12, color=MID_GRAY, bold=True, alignment=PP_ALIGN.LEFT)

# Title
txTitle = slide2.shapes.add_textbox(Inches(0.8), Inches(0.9), Inches(6), Inches(0.8))
set_text(txTitle.text_frame, "What is Data Quality?", font_size=40, color=WHITE, bold=True, alignment=PP_ALIGN.LEFT, font_name="Calibri Light")

# Left column – definition
add_accent_bar(slide2, Inches(0.8), Inches(2.0), Inches(0.06), Inches(1.8), ACCENT_PURPLE)
txDef = slide2.shapes.add_textbox(Inches(1.2), Inches(2.0), Inches(5.0), Inches(1.8))
tf_def = txDef.text_frame
tf_def.word_wrap = True
set_text(tf_def, "Data Quality (DQ) refers to the overall fitness of data for its intended use. In the context of AI and machine learning, DQ measures how well training and operational data supports accurate, fair, and reliable model outcomes.", font_size=17, color=LIGHT_GRAY, alignment=PP_ALIGN.LEFT)

# Right side – 6 dimension cards (2×3 grid)
dimensions = [
    ("\u2714  Accuracy", "Data correctly represents\nreal-world values", ACCENT_BLUE),
    ("\u2714  Completeness", "No critical missing values\nor gaps in records", ACCENT_CYAN),
    ("\u2714  Consistency", "Uniform formats & no\ncontradictions across sources", ACCENT_PURPLE),
    ("\u2714  Timeliness", "Data is current and\navailable when needed", ACCENT_PINK),
    ("\u2714  Validity", "Data conforms to defined\nrules and constraints", ACCENT_BLUE),
    ("\u2714  Uniqueness", "No unintended duplicate\nrecords in the dataset", ACCENT_CYAN),
]
for idx, (dim_title, dim_desc, dim_color) in enumerate(dimensions):
    col = idx % 3
    row = idx // 3
    card_left = Inches(7.0) + Inches(col * 2.15)
    card_top = Inches(1.0) + Inches(row * 2.9)
    card = add_shape_block(slide2, card_left, card_top, Inches(2.0), Inches(2.6), CARD_BG)
    # Accent strip on card
    add_accent_bar(slide2, card_left, card_top, Inches(2.0), Inches(0.05), dim_color)
    # Card text
    ctf = card.text_frame
    ctf.word_wrap = True
    ctf.paragraphs[0].space_before = Pt(14)
    set_text(ctf, dim_title, font_size=15, color=dim_color, bold=True, alignment=PP_ALIGN.LEFT)
    add_paragraph(ctf, dim_desc, font_size=12, color=LIGHT_GRAY, alignment=PP_ALIGN.LEFT, space_before=Pt(8))

# Quote box
quote_card = add_shape_block(slide2, Inches(0.8), Inches(4.4), Inches(5.5), Inches(1.1), CARD_BG)
qtf = quote_card.text_frame
qtf.word_wrap = True
set_text(qtf, '"Garbage in, garbage out" — the golden rule of AI.', font_size=16, color=ACCENT_CYAN, bold=True, alignment=PP_ALIGN.LEFT)
add_paragraph(qtf, "No algorithm can compensate for fundamentally flawed data.", font_size=13, color=MID_GRAY, alignment=PP_ALIGN.LEFT, space_before=Pt(6))

# Big decorative number
txNum = slide2.shapes.add_textbox(Inches(11.8), Inches(6.0), Inches(1.5), Inches(1.2))
set_text(txNum.text_frame, "DQ", font_size=48, color=RGBColor(0x22, 0x22, 0x38), bold=True, alignment=PP_ALIGN.RIGHT)

# ═══════════════════════════════════════════════════════════════
# SLIDE 3 – Why DQ Matters in AI
# ═══════════════════════════════════════════════════════════════
slide3 = prs.slides.add_slide(prs.slide_layouts[6])
add_dark_bg(slide3)
add_accent_bar(slide3, Inches(0), Inches(0), prs.slide_width, Inches(0.06), ACCENT_CYAN)

txLabel3 = slide3.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(4), Inches(0.4))
set_text(txLabel3.text_frame, "02  |  IMPACT", font_size=12, color=MID_GRAY, bold=True)

txTitle3 = slide3.shapes.add_textbox(Inches(0.8), Inches(0.9), Inches(8), Inches(0.8))
set_text(txTitle3.text_frame, "Why Data Quality Matters in AI", font_size=40, color=WHITE, bold=True, font_name="Calibri Light")

# Impact cards – horizontal row
impacts = [
    ("\u26A0\uFE0F  Model Accuracy", "Poor DQ leads to unreliable\npredictions and lower\nperformance metrics across\nall model types.", ACCENT_BLUE),
    ("\u2696\uFE0F  Bias & Fairness", "Incomplete or skewed data\nintroduces bias, leading to\ndiscriminatory outcomes in\nhigh-stakes decisions.", ACCENT_PURPLE),
    ("\U0001F4B0  Cost & Efficiency", "IBM estimates poor data quality\ncosts the US economy $3.1T\nannually. Fixing data upstream\nis 10× cheaper.", ACCENT_PINK),
    ("\U0001F512  Trust & Compliance", "Regulations like GDPR and the\nEU AI Act mandate data quality\nstandards. Non-compliance\nrisks fines & reputational damage.", ACCENT_CYAN),
]

for i, (title, desc, color) in enumerate(impacts):
    card_left = Inches(0.6 + i * 3.15)
    card = add_shape_block(slide3, card_left, Inches(2.2), Inches(2.9), Inches(3.5), CARD_BG)
    add_accent_bar(slide3, card_left, Inches(2.2), Inches(2.9), Inches(0.06), color)
    ctf = card.text_frame
    ctf.word_wrap = True
    ctf.paragraphs[0].space_before = Pt(16)
    set_text(ctf, title, font_size=17, color=color, bold=True)
    add_paragraph(ctf, desc, font_size=14, color=LIGHT_GRAY, space_before=Pt(12))

# Bottom stat bar
stat_bar = add_shape_block(slide3, Inches(0.6), Inches(6.1), Inches(12.1), Inches(0.9), RGBColor(0x15, 0x15, 0x28))
stf = stat_bar.text_frame
stf.word_wrap = True
set_text(stf, "KEY STAT:  AI models trained on high-quality data achieve up to 40% better accuracy than those trained on uncurated datasets.  (Gartner, 2024)", font_size=14, color=ACCENT_CYAN, bold=False, alignment=PP_ALIGN.CENTER)

# ═══════════════════════════════════════════════════════════════
# SLIDE 4 – DQ Framework / Best Practices
# ═══════════════════════════════════════════════════════════════
slide4 = prs.slides.add_slide(prs.slide_layouts[6])
add_dark_bg(slide4)
add_accent_bar(slide4, Inches(0), Inches(0), prs.slide_width, Inches(0.06), ACCENT_PINK)

txLabel4 = slide4.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(4), Inches(0.4))
set_text(txLabel4.text_frame, "03  |  FRAMEWORK", font_size=12, color=MID_GRAY, bold=True)

txTitle4 = slide4.shapes.add_textbox(Inches(0.8), Inches(0.9), Inches(10), Inches(0.8))
set_text(txTitle4.text_frame, "DQ Best Practices for AI Projects", font_size=40, color=WHITE, bold=True, font_name="Calibri Light")

# Pipeline flow – 5 steps as connected blocks
steps = [
    ("01", "PROFILE", "Audit & assess raw\ndata sources for\nquality baseline", ACCENT_BLUE),
    ("02", "CLEANSE", "Remove duplicates,\nfix errors, handle\nmissing values", ACCENT_CYAN),
    ("03", "VALIDATE", "Apply business rules\n& schema checks\nbefore ingestion", ACCENT_PURPLE),
    ("04", "MONITOR", "Continuous DQ\nmonitoring with\nalerts & dashboards", ACCENT_PINK),
    ("05", "GOVERN", "Establish ownership,\nlineage tracking\n& documentation", ACCENT_BLUE),
]

for i, (num, title, desc, color) in enumerate(steps):
    x = Inches(0.5 + i * 2.55)
    # Step card
    card = add_shape_block(slide4, x, Inches(2.2), Inches(2.3), Inches(3.2), CARD_BG)
    add_accent_bar(slide4, x, Inches(2.2), Inches(2.3), Inches(0.06), color)

    # Number circle
    circ = add_circle(slide4, x + Inches(0.15), Inches(2.55), Inches(0.55), color)
    circ_tf = circ.text_frame
    circ_tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    set_text(circ_tf, num, font_size=18, color=DARK_BG, bold=True, alignment=PP_ALIGN.CENTER)

    # Step title
    tx_step = slide4.shapes.add_textbox(x + Inches(0.1), Inches(3.3), Inches(2.1), Inches(0.45))
    set_text(tx_step.text_frame, title, font_size=18, color=color, bold=True)

    # Step description
    tx_desc = slide4.shapes.add_textbox(x + Inches(0.1), Inches(3.8), Inches(2.1), Inches(1.4))
    tx_desc.text_frame.word_wrap = True
    set_text(tx_desc.text_frame, desc, font_size=13, color=LIGHT_GRAY)

    # Arrow connector between cards (except last)
    if i < 4:
        arrow = slide4.shapes.add_shape(
            MSO_SHAPE.RIGHT_ARROW, x + Inches(2.35), Inches(3.6), Inches(0.18), Inches(0.3)
        )
        arrow.fill.solid()
        arrow.fill.fore_color.rgb = MID_GRAY
        arrow.line.fill.background()

# Bottom note
note4 = slide4.shapes.add_textbox(Inches(0.8), Inches(5.8), Inches(11), Inches(0.7))
note4.text_frame.word_wrap = True
set_text(note4.text_frame, "Tip:  Automate DQ checks in your ML pipeline using tools like Great Expectations, dbt tests, or custom validation scripts integrated into CI/CD.", font_size=14, color=MID_GRAY, alignment=PP_ALIGN.LEFT)


# ═══════════════════════════════════════════════════════════════
# SLIDE 5 – Key Takeaways & Call to Action
# ═══════════════════════════════════════════════════════════════
slide5 = prs.slides.add_slide(prs.slide_layouts[6])
add_dark_bg(slide5)
add_accent_bar(slide5, Inches(0), Inches(0), prs.slide_width, Inches(0.06), ACCENT_BLUE)

txLabel5 = slide5.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(4), Inches(0.4))
set_text(txLabel5.text_frame, "04  |  TAKEAWAYS", font_size=12, color=MID_GRAY, bold=True)

txTitle5 = slide5.shapes.add_textbox(Inches(0.8), Inches(0.9), Inches(10), Inches(0.8))
set_text(txTitle5.text_frame, "Key Takeaways", font_size=40, color=WHITE, bold=True, font_name="Calibri Light")

# Takeaway items – left column
takeaways = [
    ("Data is the foundation of AI", "Without quality data, even the most advanced algorithms fail to deliver reliable results."),
    ("DQ is measurable and improvable", "Define metrics (accuracy, completeness, consistency) and track them continuously."),
    ("Invest early, save exponentially", "Fixing data issues at the source is 10-100× cheaper than fixing model outputs downstream."),
    ("Governance is not optional", "Assign data stewards, document lineage, and enforce quality standards organization-wide."),
]

for i, (heading, body) in enumerate(takeaways):
    y_pos = Inches(2.1 + i * 1.2)
    # Accent dot
    dot = add_circle(slide5, Inches(0.8), y_pos + Inches(0.08), Inches(0.2), [ACCENT_BLUE, ACCENT_CYAN, ACCENT_PURPLE, ACCENT_PINK][i])
    # Heading
    txH = slide5.shapes.add_textbox(Inches(1.2), y_pos, Inches(5.5), Inches(0.4))
    set_text(txH.text_frame, heading, font_size=18, color=WHITE, bold=True)
    # Body
    txB = slide5.shapes.add_textbox(Inches(1.2), y_pos + Inches(0.4), Inches(5.5), Inches(0.5))
    txB.text_frame.word_wrap = True
    set_text(txB.text_frame, body, font_size=13, color=LIGHT_GRAY)

# Right side – CTA card
cta_card = add_shape_block(slide5, Inches(7.5), Inches(2.0), Inches(5.0), Inches(4.2), CARD_BG)
add_accent_bar(slide5, Inches(7.5), Inches(2.0), Inches(5.0), Inches(0.06), ACCENT_CYAN)
cta_tf = cta_card.text_frame
cta_tf.word_wrap = True
cta_tf.paragraphs[0].space_before = Pt(20)
set_text(cta_tf, "Start Your DQ Journey", font_size=26, color=ACCENT_CYAN, bold=True, alignment=PP_ALIGN.CENTER)
add_paragraph(cta_tf, "", font_size=10, color=DARK_BG, space_before=Pt(8))
add_paragraph(cta_tf, "\u2460  Audit your current data assets", font_size=16, color=WHITE, space_before=Pt(14), alignment=PP_ALIGN.LEFT)
add_paragraph(cta_tf, "\u2461  Define DQ metrics & thresholds", font_size=16, color=WHITE, space_before=Pt(10), alignment=PP_ALIGN.LEFT)
add_paragraph(cta_tf, "\u2462  Implement automated DQ pipelines", font_size=16, color=WHITE, space_before=Pt(10), alignment=PP_ALIGN.LEFT)
add_paragraph(cta_tf, "\u2463  Train teams on DQ best practices", font_size=16, color=WHITE, space_before=Pt(10), alignment=PP_ALIGN.LEFT)
add_paragraph(cta_tf, "\u2464  Monitor, iterate, and improve", font_size=16, color=WHITE, space_before=Pt(10), alignment=PP_ALIGN.LEFT)

# Bottom bar
add_accent_bar(slide5, Inches(0), Inches(7.2), prs.slide_width, Inches(0.06), ACCENT_BLUE)
txFooter = slide5.shapes.add_textbox(Inches(0.8), Inches(6.7), Inches(11), Inches(0.4))
set_text(txFooter.text_frame, "Better data.  Better AI.  Better outcomes.", font_size=18, color=MID_GRAY, bold=True, alignment=PP_ALIGN.CENTER)


# ── Save ──────────────────────────────────────────────────────
output_path = "/home/user/book-trek/DQ_in_AI_Presentation.pptx"
prs.save(output_path)
print(f"Presentation saved to: {output_path}")
