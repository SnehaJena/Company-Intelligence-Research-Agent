# CIRA — Company Insights & Resume Assistant

Lightweight Streamlit app to search companies, view overview, jobs, financial trends, and news. Includes simple resume utilities.

## Features
- Login screen (mock)
- Search company overview (Wikipedia)
- Job role links
- Financial trend (yfinance)
- Recent news (Google News RSS)
- Resume PDF utilities (generate/extract)

## Quick start
1. Create and activate your Python environment.
2. Install dependencies:

```bash
python -m pip install -r requirements.txt
```

3. Run the app:

```bash
python -m streamlit run app.py
```

Open the Local URL shown by Streamlit (usually `http://localhost:8502`).

## Files
- [app.py](app.py) — main Streamlit app
- [requirements.txt](requirements.txt) — dependencies
- [utils/job_agent.py](utils/job_agent.py) — job links helper
- [utils/finance_agent.py](utils/finance_agent.py) — yfinance wrapper
- [utils/news_agent.py](utils/news_agent.py) — RSS news fetcher
- [utils/pdf_utils.py](utils/pdf_utils.py) — resume PDF generator
- [utils/resume_agent.py](utils/resume_agent.py) — resume parsing & analysis

## Notes & Next steps
- Replace mock login with real auth if needed.
- Expand `ticker_map` in `utils/finance_agent.py` for more companies.
- Add resume upload UI in `app.py` to use `utils/resume_agent.py`.

If you want, I can add a simple resume upload form to `app.py` next.
