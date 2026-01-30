import yfinance as yf

def get_financial_data(ticker):
    stock = yf.Ticker(ticker)
    data = stock.history(period="5y")
    return data
