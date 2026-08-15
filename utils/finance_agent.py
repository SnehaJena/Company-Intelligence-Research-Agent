import yfinance as yf

def get_financial_data(company):
    ticker_map = {
        "Google": "GOOGL",
        "Amazon": "AMZN",
        "Microsoft": "MSFT",
        "TCS": "TCS.NS",
        "Infosys": "INFY.NS"
    }

    ticker = ticker_map.get(company, "GOOGL")
    return yf.download(ticker, period="5y")

def get_trend(data):
    try:
        if data.empty:
            return "⚠️ No Data"

        close = data["Close"].dropna()

        if len(close) < 2:
            return "⚠️ Not enough data"

        start = float(close.iloc[0])
        end = float(close.iloc[-1])

        return "📈 Increasing" if end > start else "📉 Decreasing"

    except:
        return "⚠️ Error"