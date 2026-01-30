from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.pagesizes import A4
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.units import inch
from io import BytesIO
import html
import os

def generate_resume_pdf(resume_text, name, profile_image=None):
    buffer = BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()
    story = []

    # ---------- HEADER ----------
    name_style = ParagraphStyle(
        "NameStyle",
        parent=styles["Title"],
        alignment=TA_CENTER,
        fontSize=22,
        spaceAfter=10
    )

    story.append(Paragraph(html.escape(name), name_style))
    story.append(Spacer(1, 10))

    if profile_image:
        img = Image(profile_image, width=1.2*inch, height=1.2*inch)
        img.hAlign = "RIGHT"
        story.append(img)
        story.append(Spacer(1, 12))

    # ---------- BODY ----------
    section_style = ParagraphStyle(
        "SectionStyle",
        parent=styles["Heading2"],
        spaceBefore=14,
        spaceAfter=6
    )

    body_style = styles["Normal"]

    for line in resume_text.split("\n"):
        line = line.strip()

        if line.isupper() and len(line) < 40:
            story.append(Spacer(1, 8))
            story.append(Paragraph(line, section_style))
            story.append(Spacer(1, 4))
        else:
            safe_line = html.escape(line)
            story.append(Paragraph(safe_line, body_style))

    doc.build(story)
    buffer.seek(0)
    return buffer
