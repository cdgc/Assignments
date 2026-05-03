from pydantic import BaseModel
from typing import List


class MarketSentimentOutput(BaseModel):
    company_name: str
    stock_code: str
    current_price: float
    price_change_7d: str
    price_change_30d: str
    fifty_two_week_high: float
    fifty_two_week_low: float
    news_summary: str
    sentiment: str
    confidence_score: float
    people_names: List[str]
    places_names: List[str]
    other_companies_referred: List[str]
    related_industries: List[str]
    market_implications: str
    investment_recommendation: str
    recommendation_rationale: str