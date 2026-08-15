from reportlab.pdfgen import canvas
from io import BytesIO

def generate_resume_pdf(text):
    buffer = BytesIO()
    c = canvas.Canvas(buffer)
    c.drawString(100, 750, "Generated Resume")
    c.drawString(100, 730, text[:500])
    c.save()
    buffer.seek(0)
    return buffer