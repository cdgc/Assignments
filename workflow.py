from typing import TypedDict, List, Dict, Any
from langgraph.graph import StateGraph

from tools import resolve_ticker_tool, fetch_news_tool, fetch_stock_data_tool
from schemas import MarketSentimentOutput
from mlflow_utils import log_param

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import PydanticOutputParser

from dotenv import load_dotenv

load_dotenv()
import os 
import mlflow

class GraphState(TypedDict):
    company_name: str
    ticker: str
    news: List[str]
    stock_data: Dict[str, Any]
    sentiment_output: Dict[str, Any]
    final_output: Dict[str, Any]


llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0,
    google_api_key=os.getenv("GOOGLE_API_KEY")
)

parser = PydanticOutputParser(pydantic_object=MarketSentimentOutput)

def accept_input(state: GraphState):
    return {"company_name": state["company_name"]}


def resolve_ticker(state: GraphState):
    with mlflow.start_run(nested=True):
        ticker = resolve_ticker_tool(state["company_name"])
        mlflow.log_param("ticker", ticker)
    log_param("ticker", ticker)
    return {"ticker": ticker}


def fetch_news(state: GraphState):
    with mlflow.start_run(nested=True):
        news = fetch_news_tool(state["company_name"])
        mlflow.log_param("news", len(news))
    log_param("news_count", len(news))
    return {"news": news}


def fetch_stock_data(state: GraphState):
    with mlflow.start_run(nested=True):
        stock_data = fetch_stock_data_tool(state["ticker"])
        mlflow.log_param("stock_data", stock_data["current_price"])
    log_param("current_price", stock_data["current_price"])
    return {"stock_data": stock_data}


def analyze_sentiment(state: GraphState):
    prompt = f"""
    Analyze the following company data:

    Company: {state['company_name']}
    Ticker: {state['ticker']}

    News:
    {state['news']}

    Stock Data:
    {state['stock_data']}

    Instructions:
    - Classify sentiment (Positive/Negative/Neutral)
    - Extract entities (people, places, companies)
    - Identify industries
    - Provide confidence (0-1)
    - Give investment recommendation (Buy/Hold/Avoid)
    - If news data is empty or insufficient, explicitly mention it and reduce confidence score.
    - Strictly extract entities from the provided news only.
    - If no entities found, return empty lists.
    - Do not hallucinate names.
    - Generate news_summary strictly from provided news headlines only.
    - Do not introduce external knowledge.
    - If news is limited or weak, reduce confidence score below 0.7.

    {parser.get_format_instructions()}
    """

    response = llm.invoke(prompt)
    parsed = parser.parse(response.content)

    with mlflow.start_run(nested=True):
        mlflow.log_param("data", parsed.model_dump())

    return {"sentiment_output": parsed.model_dump()}


def generate_output(state: GraphState):
    sentiment = state["sentiment_output"].copy()

    MEDIA_SOURCES = {s.lower() for s in {
        "yahoo finance", "marketwatch", "the new york times", "nasdaq"
    }}

    filtered = [
        c for c in sentiment.get("other_companies_referred", []) or []
        if isinstance(c, str) and c.lower() not in MEDIA_SOURCES
    ]
    sentiment["other_companies_referred"] = filtered

    if sentiment.get("sentiment") == "Neutral" and sentiment.get("confidence_score", 0) > 0.8:
        sentiment["confidence_score"] = 0.75

    for key in [
        "company_name",
        "stock_code",
        "current_price",
        "price_change_7d",
        "price_change_30d",
        "fifty_two_week_high",
        "fifty_two_week_low",
    ]:
        sentiment.pop(key, None)

    final = {
        "company_name": state["company_name"],
        "stock_code": state["ticker"],
        "current_price": state["stock_data"]["current_price"],
        "price_change_7d": state["stock_data"]["price_change_7d"],
        "price_change_30d": state["stock_data"]["price_change_30d"],
        "fifty_two_week_high": state["stock_data"]["fifty_two_week_high"],
        "fifty_two_week_low": state["stock_data"]["fifty_two_week_low"],
        **sentiment
    }

    return {"final_output": final}


def build_graph():
    builder = StateGraph(GraphState)

    builder.add_node("input", accept_input)
    builder.add_node("ticker", resolve_ticker)
    builder.add_node("news", fetch_news)
    builder.add_node("stock", fetch_stock_data)
    builder.add_node("sentiment", analyze_sentiment)
    builder.add_node("output", generate_output)

    builder.set_entry_point("input")

    builder.add_edge("input", "ticker")
    builder.add_edge("ticker", "news")
    builder.add_edge("news", "stock")
    builder.add_edge("stock", "sentiment")
    builder.add_edge("sentiment", "output")

    return builder.compile()