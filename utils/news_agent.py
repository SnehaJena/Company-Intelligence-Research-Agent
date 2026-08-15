import feedparser
from urllib.parse import quote

def get_company_news(company):
    try:
        # ✅ FIX: Encode spaces & special characters
        encoded_company = quote(company)

        url = f"https://news.google.com/rss/search?q={encoded_company}"

        feed = feedparser.parse(url)

        news_list = []

        for entry in feed.entries[:5]:
            # Show title + clickable link (use ASCII arrow to avoid console encoding issues)
            news_list.append(f"{entry.title} -> {entry.link}")

        return news_list

    except Exception as e:
        return ["⚠️ Unable to fetch news"]