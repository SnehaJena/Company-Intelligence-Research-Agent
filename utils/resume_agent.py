import PyPDF2
import re

def extract_resume_text(file):
    reader = PyPDF2.PdfReader(file)
    text = ""
    for page in reader.pages:
        if page.extract_text():
            text += page.extract_text() + "\n"
    return text


def extract_name_from_resume(resume_text):
    lines = resume_text.split("\n")[:5]

    for line in lines:
        clean = line.strip()
        if (
            len(clean.split()) <= 4
            and clean.replace(" ", "").isalpha()
            and clean.lower() not in ["resume", "curriculum vitae", "cv"]
        ):
            return clean.title()

    return "Your Name"


def analyze_skill_gap(resume_text, job_role, company, model):
    prompt = f"""
Analyze the resume for the role of {job_role} at {company}.
Identify skill gaps, strengths, and improvement suggestions.
"""
    try:
        return model.generate_content(prompt).text
    except:
        return "⚠️ API quota exceeded."


def generate_company_specific_resume(resume_text, job_role, company, model):
    prompt = f"""
Rewrite this resume to be ATS-optimized for {job_role} at {company}.
Use clear sections: Education, Summary, Skills, Work History.
"""
    try:
        return model.generate_content(prompt).text
    except:
        return "⚠️ API quota exceeded."
