import os
import yfinance as yf
import pandas as pd
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables from .env file (contains API keys)
load_dotenv()

# Configure the Google Gemini AI with our API key
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def calculate_rsi(data, window=14):
    """
    Calculate the Relative Strength Index (RSI) - a momentum indicator.
    RSI ranges from 0-100:
    - Above 70 = Overbought (might go down soon)
    - Below 30 = Oversold (might go up soon)
    
    Args:
        data: Pandas Series of closing prices
        window: Number of days to calculate over (default: 14)
    
    Returns:
        Pandas Series of RSI values
    """
    # Calculate the difference between consecutive prices
    delta = data.diff()
    
    # Separate gains (positive changes) and losses (negative changes)
    gain = (delta.where(delta > 0, 0)).rolling(window=window).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=window).mean()
    
    # Calculate Relative Strength (RS) = Average Gain / Average Loss
    rs = gain / loss
    
    # Convert RS to RSI using the standard formula
    return 100 - (100 / (1 + rs))

def calculate_moving_average(data, window=50):
    """
    Calculate Simple Moving Average (SMA) - the average price over a period.
    Used to identify trends:
    - Price above MA = Uptrend
    - Price below MA = Downtrend
    
    Args:
        data: Pandas Series of closing prices
        window: Number of days to average (default: 50)
    
    Returns:
        Pandas Series of moving average values
    """
    return data.rolling(window=window).mean()

def get_pro_analysis(ticker):
    """
    Perform comprehensive stock analysis using technical indicators and AI.
    
    Args:
        ticker: Stock symbol (e.g., "AAPL", "NVDA")
    
    Returns:
        Tuple: (ai_analysis_dict, current_price, rsi, moving_average_50)
    
    Raises:
        ValueError: If the ticker symbol is invalid or no data found
    """
    # Fetch stock data from Yahoo Finance
    stock = yf.Ticker(ticker)
    hist = stock.history(period="6mo")  # Get 6 months of price history (needed for 50-day MA)
    
    # Check if we got valid data
    if hist.empty:
        raise ValueError(f"No data found for '{ticker}'. Please check the ticker symbol (e.g., Apple is AAPL).")
    
    # 1. Calculate Technical Indicators
    # RSI: Measures momentum (is it overbought or oversold?)
    current_rsi = calculate_rsi(hist['Close']).iloc[-1]
    
    # 50-Day Moving Average: Shows the trend direction
    ma_50 = calculate_moving_average(hist['Close'], window=50).iloc[-1]
    
    # Current Price: Try multiple sources to get the most recent price
    price = stock.info.get('currentPrice') or stock.info.get('regularMarketPrice') or hist['Close'].iloc[-1]
    
    # 2. Gather Recent News Headlines for Sentiment Analysis
    news_headlines = [n.get('title', 'No Title Available') for n in stock.news[:10]]
    
    # 3. Create AI Analysis Prompt
    # We give the AI all the technical data and news, and ask it to analyze
    prompt = f"""
    Analyze {ticker} using this data: RSI: {current_rsi:.2f}, Price: {price}, 50-Day MA: {ma_50:.2f}, News: {news_headlines}.
    You MUST return a JSON object with these exact keys:
    {{
        "long_term_returns": "Detailed 3 sentence answer to: Is the stock giving returns long term?",
        "profitability": "Detailed 3 sentence answer to: Are they profitable?",
        "growth": "Detailed 3 sentence answer to: Are they growing?",
        "cash_position": "Detailed 3 sentence answer to: Do they have cash?",
        "earnings_report": "Detailed 3 sentence answer to: Earnings Hit or Miss?",
        "sentiment_score": 0.0,
        "summary": "Detailed 3 sentence summary of the stock"
    }}
    """
    
    # Send the prompt to Google's Gemini AI model
    model = genai.GenerativeModel('gemini-2.0-flash')
    response = model.generate_content(prompt)
    
    # Clean up the AI response (remove markdown formatting if present)
    import json
    clean_json = response.text.replace('```json', '').replace('```', '').strip()
    
    # Parse the JSON and return all the analysis data
    return json.loads(clean_json), price, current_rsi, ma_50