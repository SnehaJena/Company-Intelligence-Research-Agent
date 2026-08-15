import pdfplumber

def extract_resume_text(file):
    text = ""
    with pdfplumber.open(file) as pdf:
        for p in pdf.pages:
            text += p.extract_text() or ""
    return text.lower()

def analyze_skill_gap(text, role):
    skills = {
        "Software Engineer": ["python","java","git"],
        "Data Analyst": ["sql","excel","power bi"],
        "AI Engineer": ["machine learning","deep learning","python"]
    }

    req = skills.get(role, [])
    return [s for s in req if s not in text]