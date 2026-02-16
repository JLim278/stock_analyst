from pydantic import BaseModel
from typing import Optional

class StockAnalysisResponse(BaseModel):
    """
    Defines the structure of the JSON response sent from backend to frontend.
    This ensures that the API always returns data in a consistent format.
    
    Pydantic automatically validates the data types and converts them if needed.
    """
    ticker: str                  # Stock symbol (e.g., "AAPL")
    current_price: float         # Current stock price in dollars
    rsi_14: float                # RSI momentum indicator (0-100)
    moving_average_50: float     # 50-day moving average price
    sentiment_score: float       # Market sentiment score
    long_term_returns: str       # AI analysis of long-term performance
    profitability: str           # AI analysis of company profitability
    growth: str                  # AI analysis of growth prospects
    cash_position: str           # AI analysis of cash reserves
    earnings_report: str         # AI analysis of recent earnings
    ai_report: str               # Full AI-generated summary