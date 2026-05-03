import yfinance as yf
# from duckduckgo_search import DDGS
from ddgs import DDGS

STATIC_MAP = {
    "amazon": "AMZN",
    "google": "GOOGL",
    "alphabet": "GOOGL",
    "microsoft": "MSFT",
    "tesla": "TSLA",
}


def resolve_ticker_tool(company_name: str) -> str:
    name = company_name.lower()

    if name in STATIC_MAP:
        return STATIC_MAP[name]

    try:
        ticker = yf.Ticker(name).ticker
        return ticker
    except Exception:
        raise ValueError(f"Ticker not found for {company_name}")


def fetch_news_tool(company_name: str):
    results = []
    with DDGS() as ddgs:
        for r in ddgs.text(f"{company_name} latest news earnings AI market", max_results=10):
            # results.append(r["title"])
            title = r.get("title", "")
            body = r.get("body", "")
            results.append(f"{title}. {body}")

    return results[:5]


def fetch_stock_data_tool(ticker: str):
    stock = yf.Ticker(ticker)

    hist = stock.history(period="1mo")

    # latest_price = hist["Close"].iloc[-1]
    latest_price = float(hist["Close"].iloc[-1])
    price_7d = float(hist["Close"].iloc[-7])
    price_30d = float(hist["Close"].iloc[0])
    # price_7d = hist["Close"].iloc[-7]
    # price_30d = hist["Close"].iloc[0]

    change_7d = ((latest_price - price_7d) / price_7d) * 100
    change_30d = ((latest_price - price_30d) / price_30d) * 100

    info = stock.info

    return {
        "current_price": round(float(latest_price), 2),
        "price_change_7d": f"{round(change_7d, 2)}%",
        "price_change_30d": f"{round(change_30d, 2)}%",
        "fifty_two_week_high": info.get("fiftyTwoWeekHigh", 0),
        "fifty_two_week_low": info.get("fiftyTwoWeekLow", 0),
    }