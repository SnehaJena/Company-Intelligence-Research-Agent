import streamlit as st
import wikipedia
import matplotlib.pyplot as plt

from utils.job_agent import get_job_roles
from utils.finance_agent import get_financial_data, get_trend
from utils.news_agent import get_company_news

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="CIRA", page_icon="🏢", layout="wide")

# ---------------- SESSION ----------------
if "page" not in st.session_state:
    st.session_state.page = "home"

if "selected_company" not in st.session_state:
    st.session_state.selected_company = None

# ---------------- CARDS / THEME ----------------
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #f6f8fc 0%, #eef4ff 100%);
        color: #10253d;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }

    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0f172a 0%, #111827 100%);
        color: white;
    }

    [data-testid="stSidebarNav"] {
        padding-top: 1rem;
    }

    .card {
        background: rgba(255,255,255,0.94);
        padding: 1.2rem 1.3rem;
        border-radius: 18px;
        box-shadow: 0 10px 30px rgba(15, 23, 42, 0.08);
        border: 1px solid rgba(148, 163, 184, 0.2);
        margin-bottom: 1.25rem;
    }

    .metric-card {
        background: linear-gradient(135deg, #dbeafe 0%, #eff6ff 100%);
        border-radius: 18px;
        padding: 1rem 1.1rem;
        border: 1px solid #bfdbfe;
        box-shadow: 0 8px 20px rgba(59,130,246,0.08);
    }

    .top-badge {
        display: inline-block;
        padding: 0.35rem 0.7rem;
        border-radius: 999px;
        background: #dbeafe;
        color: #1d4ed8;
        font-size: 0.73rem;
        font-weight: 700;
        letter-spacing: 0.04em;
        text-transform: uppercase;
        margin-bottom: 0.8rem;
    }

    .overview-box {
        background: linear-gradient(135deg, #f8fafc 0%, #eef2ff 100%);
        border-left: 5px solid #4f46e5;
        padding: 1rem 1.1rem;
        border-radius: 12px;
        color: #1f2937;
        line-height: 1.7;
    }

    .stButton > button {
        border-radius: 10px;
        padding: 0.55rem 1rem;
        font-weight: 600;
        background: linear-gradient(135deg, #2563eb, #4f46e5);
        color: white;
        border: none;
    }

    .stButton > button:hover {
        background: linear-gradient(135deg, #1d4ed8, #4338ca);
        color: white;
    }
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
def render_sidebar():
    st.sidebar.title("CIRA")
    st.sidebar.caption("Company Insights & Resume Assistant")
    st.sidebar.markdown("---")
    st.sidebar.markdown("### Navigation")
    st.sidebar.markdown("- Search companies")
    st.sidebar.markdown("- Overview snapshot")
    st.sidebar.markdown("- Jobs, finance, and news")
    st.sidebar.markdown("---")
    st.sidebar.markdown("### Status")
    st.sidebar.success("Dashboard ready")

# render the sidebar
render_sidebar()

# ======================================================
# 🔐 LOGIN PAGE
# ======================================================
def login_page():
    st.markdown("""
    <style>

    .stApp {
        background: linear-gradient(135deg, #232526, #414345);
    }

    /* CENTER CARD */
    .login-card {
        width: 350px;
        margin: 120px auto;
        background: #a8c686;
        border-radius: 10px;
        padding: 25px;
        text-align: center;
        box-shadow: 0 10px 25px rgba(0,0,0,0.3);
    }

    /* TOP STRIP */
    .top-strip {
        background: #8fae6f;
        height: 40px;
        border-radius: 10px 10px 0 0;
        margin: -25px -25px 20px -25px;
    }

    /* TITLE */
    .welcome {
        font-size: 16px;
        margin-bottom: 10px;
        color: white;
    }

    /* PROFILE ICON */
    .profile {
        width: 70px;
        height: 70px;
        border-radius: 50%;
        background: rgba(0,0,0,0.2);
        margin: auto;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 28px;
        color: white;
        margin-bottom: 15px;
    }

    /* INPUT */
    .stTextInput input {
        background: #eaeaea !important;
        border-radius: 5px !important;
        border: none !important;
        padding: 10px !important;
    }

    /* CHECKBOX TEXT WHITE */
    .stCheckbox label {
        color: white !important;
    }

    /* BUTTON */
    .stButton button {
        background: #8fae6f;
        color: white;
        width: 100%;
        border-radius: 5px;
        font-weight: bold;
    }

    .stButton button:hover {
        background: #7a995f;
    }

    /* FOOTER */
    .footer {
        margin-top: 15px;
        font-size: 13px;
        color: white;
    }

    </style>
    """, unsafe_allow_html=True)

    # CARD START
    st.markdown("<div class='login-card'>", unsafe_allow_html=True)

    st.markdown("<div class='top-strip'></div>", unsafe_allow_html=True)

    # ✅ Welcome ABOVE profile
    st.markdown("<div class='welcome'>Welcome to this platform 🚀</div>", unsafe_allow_html=True)

    # PROFILE
    st.markdown("<div class='profile'>👤</div>", unsafe_allow_html=True)

    # INPUTS
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    # OPTIONS
    col1, col2 = st.columns([2,2])

    with col1:
        remember = st.checkbox("Remember Me")

    with col2:
        st.markdown("<p style='font-size:12px; text-align:right; color:white;'>Forgot?</p>", unsafe_allow_html=True)

    st.write("")

    # BUTTON
    if st.button("Sign In"):
        if username and password:
            st.session_state.page = "home"
            st.rerun()
        else:
            st.warning("Enter username & password")

    # FOOTER
    st.markdown("<div class='footer'>Don’t have an account? Sign Up</div>", unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)
# ======================================================
# 🔍 SEARCH PAGE
# ======================================================
def home_page():
    st.markdown("<div class='top-badge'>Dashboard</div>", unsafe_allow_html=True)
    st.title("CIRA Overview")
    st.caption("Discover company context, role trends, financial direction, and the latest coverage in one place.")

    overview_cols = st.columns(3)
    with overview_cols[0]:
        st.markdown("<div class='metric-card'><h4>Search</h4><p>Company lookup and overview summary</p></div>", unsafe_allow_html=True)
    with overview_cols[1]:
        st.markdown("<div class='metric-card'><h4>Jobs</h4><p>Role trends and hiring signals</p></div>", unsafe_allow_html=True)
    with overview_cols[2]:
        st.markdown("<div class='metric-card'><h4>News</h4><p>Fresh updates and market movement</p></div>", unsafe_allow_html=True)

    st.markdown("<div class='card'>", unsafe_allow_html=True)
    query = st.text_input("Search company", placeholder="Try Google, Microsoft, Infosys, Tesla...")

    if st.button("Analyze Company"):
        if query:
            st.session_state.selected_company = query.strip()
            st.session_state.page = "analysis"
            st.rerun()
        else:
            st.warning("Enter a company name")
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader("Overview")
    st.markdown("""
    - Search any public company and see a quick business summary.
    - Review hiring trends and relevant job roles.
    - Check whether the stock trajectory is rising or falling.
    - Scan current news for the latest updates and context.
    """)
    st.markdown("</div>", unsafe_allow_html=True)

# ======================================================
# 📄 FIXED OVERVIEW FUNCTION (100% WORKING)
# ======================================================
def get_company_overview(company):
    if not company or not str(company).strip():
        return "Overview not available"

    wikipedia.set_lang("en")

    try:
        candidate = str(company).strip()
        try:
            page = wikipedia.page(candidate, auto_suggest=True)
            summary = page.summary.strip()
            return summary[:1200] if summary else "Overview not available"
        except wikipedia.exceptions.DisambiguationError as e:
            if not e.options:
                return "Overview not available"
            page = wikipedia.page(e.options[0], auto_suggest=False)
            summary = page.summary.strip()
            return summary[:1200] if summary else "Overview not available"
        except wikipedia.exceptions.PageError:
            results = wikipedia.search(candidate)
            if results:
                page = wikipedia.page(results[0], auto_suggest=False)
                summary = page.summary.strip()
                return summary[:1200] if summary else "Overview not available"
            return "Overview not available"
    except Exception:
        return "Overview not available"

# ======================================================
# 📊 ANALYSIS PAGE
# ======================================================
def analysis_page():
    company = st.session_state.selected_company

    col1, col2 = st.columns(2)

    with col1:
        if st.button("⬅ Back"):
            st.session_state.page = "home"
            st.rerun()

    with col2:
        if st.button("🔍 Search Again"):
            st.session_state.page = "home"
            st.rerun()

    st.markdown("<div class='top-badge'>Analysis</div>", unsafe_allow_html=True)
    st.title(f"🏢 {company}")

    overview = get_company_overview(company)
    jobs = get_job_roles(company)
    data = get_financial_data(company)
    news = get_company_news(company)

    # ---------- OVERVIEW ----------
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader("📄 Company Overview")
    st.markdown(f"<div class='overview-box'>{overview}</div>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

    col_jobs, col_finance = st.columns([1, 1])

    with col_jobs:
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.subheader("💼 Job Opportunities")
        for job in jobs:
            st.markdown(f"- {job}")
        st.markdown("</div>", unsafe_allow_html=True)

    with col_finance:
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.subheader("📊 Financial Trend")

        if not data.empty:
            trend = get_trend(data)
            if "Increasing" in trend:
                st.success(f"📈 {trend}")
            else:
                st.error(f"📉 {trend}")

            fig, ax = plt.subplots(figsize=(5, 2.8))
            ax.plot(data.index, data["Close"], color="#2563eb", linewidth=2)
            ax.set_title("5-Year Growth", fontsize=10)
            ax.tick_params(axis='both', labelsize=8)
            fig.tight_layout()
            st.pyplot(fig, use_container_width=True)
        else:
            st.warning("No financial data available")

        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader("📰 Recent News")
    for n in news:
        st.markdown(f"• {n}")
    st.markdown("</div>", unsafe_allow_html=True)

# ======================================================
# 🔁 ROUTER
# ======================================================
if st.session_state.page == "login":
    login_page()

elif st.session_state.page == "home":
    home_page()

elif st.session_state.page == "analysis":
    analysis_page()