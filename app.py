import streamlit as st
import wikipedia
import google.generativeai as genai
import os
import matplotlib.pyplot as plt
import re

from utils.pdf_utils import generate_resume_pdf
from utils.job_agent import get_job_roles
from utils.finance_agent import get_financial_data
from utils.news_agent import get_company_news
from utils.resume_agent import (
    extract_resume_text,
    extract_name_from_resume,
    analyze_skill_gap,
    generate_company_specific_resume
)

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Company Intelligence Research Agent",
    page_icon="💬",
    layout="wide"
)

# ---------------- UI DESIGN ----------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #f5f7fb, #eef2ff);
}
.app-title {
    font-size: 42px;
    font-weight: 700;
    color: #1f2937;
}
.app-subtitle {
    font-size: 16px;
    color: #6b7280;
    margin-bottom: 25px;
}
.card {
    background: white;
    padding: 24px;
    border-radius: 18px;
    box-shadow: 0 10px 30px rgba(0,0,0,0.06);
    margin-bottom: 25px;
}
input[type="text"], textarea {
    border-radius: 14px !important;
}
button {
    border-radius: 14px !important;
    font-weight: 600 !important;
}
</style>
""", unsafe_allow_html=True)

# ---------------- GEMINI CONFIG ----------------
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

available_models = [
    m.name for m in genai.list_models()
    if "generateContent" in m.supported_generation_methods
]
model = genai.GenerativeModel(available_models[0])

# ---------------- SESSION STATE ----------------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "company_name" not in st.session_state:
    st.session_state.company_name = None

if "company_introduced" not in st.session_state:
    st.session_state.company_introduced = False

# ---------------- HEADER ----------------
st.markdown("<div class='app-title'>💬 Company Intelligence Research Agent</div>", unsafe_allow_html=True)
st.markdown(
    "<div class='app-subtitle'>Agentic AI system for company research, job analysis, and resume optimization</div>",
    unsafe_allow_html=True
)

# ======================================================
# 🤖 AI COMPANY CHATBOT
# ======================================================

st.markdown("<div class='card'>", unsafe_allow_html=True)
st.subheader("🤖 AI Company Chatbot")

col1, col2 = st.columns([6, 1])
with col1:
    user_input = st.text_input(
        "Ask like: Explain details about TCS / Show jobs / Finance status",
        label_visibility="collapsed"
    )
with col2:
    send_clicked = st.button("🚀 Send")

st.markdown("</div>", unsafe_allow_html=True)

# Show chat messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

def extract_company(text):
    match = re.search(r"(?:about|analyze|explain)\s+([A-Za-z &]+)", text, re.I)
    return match.group(1).strip() if match else None

# ---------------- CHAT LOGIC ----------------
if send_clicked and user_input:

    st.session_state.messages.append({"role": "user", "content": user_input})

    if not st.session_state.company_name:
        detected = extract_company(user_input)
        if detected:
            st.session_state.company_name = detected

    company = st.session_state.company_name

    if not company:
        st.session_state.messages.append(
            {"role": "assistant", "content": "Please mention the company name (e.g., Explain details about TCS)."}
        )
        st.rerun()

    wikipedia.set_lang("en")

    try:
        search = wikipedia.search(company)
        summary = wikipedia.page(search[0], auto_suggest=False).summary if search else ""
    except:
        summary = ""

    # FIRST MESSAGE → FULL REPORT
    if not st.session_state.company_introduced:

        prompt = f"""
Give a complete company intelligence report.

Company: {company}

Include:
1. Company overview
2. Job roles & hiring trends
3. Financial condition
4. Recent news
5. Career advice for students
"""
        response = model.generate_content(prompt).text

        st.session_state.messages.append({"role": "assistant", "content": response})
        st.session_state.messages.append({"role": "assistant", "content": get_job_roles(company)})
        st.session_state.messages.append({"role": "assistant", "content": get_company_news(company)})

        data = get_financial_data("TCS.NS")
        if not data.empty:
            fig, ax = plt.subplots()
            ax.plot(data.index, data["Close"])
            ax.set_title(f"{company} Financial Growth (5 Years)")
            ax.set_xlabel("Year")
            ax.set_ylabel("Stock Price")
            st.pyplot(fig)

        st.session_state.company_introduced = True
        st.rerun()

    # FOLLOW-UP QUESTIONS
    else:
        followup_prompt = f"""
Company: {company}
Explain in more detail:
{user_input}
"""
        response = model.generate_content(followup_prompt).text
        st.session_state.messages.append({"role": "assistant", "content": response})
        st.rerun()

# ======================================================
# 🎯 JOB ROLE → RESUME OPTIMIZATION + PDF DOWNLOAD
# ======================================================

if st.session_state.company_introduced:

    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader("🎯 Apply for a Job Role")

    selected_role = st.selectbox(
        "Select a job role",
        ["Software Engineer", "Data Analyst", "Product Manager", "Intern / Fresher"]
    )

    uploaded_resume = st.file_uploader("Upload your resume (PDF)", type=["pdf"])
    profile_photo = st.file_uploader("Upload profile photo (optional)", type=["jpg", "png"])

    if st.button("Analyze Skill Gap & Generate Resume"):

        if uploaded_resume:

            with st.spinner("Analyzing resume and generating optimized version..."):

                resume_text = extract_resume_text(uploaded_resume)

                # -------- NAME EXTRACTION --------
                detected_name = extract_name_from_resume(resume_text)
                candidate_name = st.text_input(
                    "Detected Name (edit if needed)",
                    value=detected_name
                )

                # -------- SKILL GAP --------
                skill_gap = analyze_skill_gap(
                    resume_text,
                    selected_role,
                    st.session_state.company_name,
                    model
                )

                st.subheader("📊 Skill Gap Analysis")
                st.markdown(skill_gap)

                if "quota" not in skill_gap.lower():

                    # -------- RESUME GENERATION --------
                    new_resume = generate_company_specific_resume(
                        resume_text,
                        selected_role,
                        st.session_state.company_name,
                        model
                    )

                    st.subheader("📝 ATS-Optimized Resume")
                    st.text_area("Generated Resume", new_resume, height=400)

                    # -------- PDF DOWNLOAD --------
                    pdf_buffer = generate_resume_pdf(
                        resume_text=new_resume,
                        name=candidate_name,
                        profile_image=profile_photo
                    )

                    st.download_button(
                        "📄 Download Resume as PDF",
                        pdf_buffer,
                        file_name=f"{candidate_name}_{selected_role}_Resume.pdf",
                        mime="application/pdf"
                    )
                else:
                    st.info("Resume generation skipped due to API quota limit.")

        else:
            st.warning("Please upload your resume.")

    st.markdown("</div>", unsafe_allow_html=True)
