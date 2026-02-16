from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware  
from database import init_db, log_analysis
from engine import get_pro_analysis
from schemas import StockAnalysisResponse

# Create the FastAPI application with a title
app = FastAPI(title="AlphaStock API")

# Add CORS middleware to allow frontend (browser) to communicate with backend
# CORS = Cross-Origin Resource Sharing (allows requests from different ports/domains)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],       # Allow requests from any origin (e.g., localhost:5500)
    allow_credentials=True,    # Allow cookies/authentication
    allow_methods=["*"],       # Allow all HTTP methods (GET, POST, etc.)
    allow_headers=["*"],       # Allow all headers in requests
)

# Initialize the database when the app starts
# This creates the history table if it doesn't exist yet
init_db()

@app.get("/analyze/{ticker}", response_model=StockAnalysisResponse)
async def analyze_stock(ticker: str):
    """
    Main API endpoint that analyzes a stock and returns comprehensive data.
    
    URL Example: GET http://127.0.0.1:8000/analyze/AAPL
    
    Args:
        ticker: Stock symbol from the URL path (e.g., "AAPL", "NVDA")
    
    Returns:
        JSON object with stock price, technical indicators, and AI analysis
    
    Raises:
        HTTPException: 500 error if analysis fails (invalid ticker, API error, etc.)
    """
    try:
        # Step 1: Run the full stock analysis
        # Returns: AI analysis dictionary, current price, RSI, and 50-day moving average
        ai_data, price, rsi, ma_50 = get_pro_analysis(ticker.upper())
        
        # Step 2: Save the analysis to the database for history tracking
        report_text = ai_data.get('summary', 'No summary available.')
        log_analysis(ticker.upper(), report_text)
        
        # Step 3: Return all the data in a structured format
        # The frontend (JavaScript) receives this JSON and displays it
        return {
            "ticker": ticker.upper(),                                      # Stock symbol (e.g., "AAPL")
            "current_price": price,                                        # Current stock price
            "rsi_14": rsi,                                                 # RSI momentum indicator
            "moving_average_50": ma_50,                                    # 50-day moving average
            "sentiment_score": ai_data.get('sentiment_score', 0.0),       # Market sentiment (-1 to 1)
            "long_term_returns": ai_data.get('long_term_returns', "N/A"), # Long-term performance analysis
            "profitability": ai_data.get('profitability', "N/A"),         # Company profitability
            "growth": ai_data.get('growth', "N/A"),                       # Growth prospects
            "cash_position": ai_data.get('cash_position', "N/A"),         # Cash reserves
            "earnings_report": ai_data.get('earnings_report', "N/A"),     # Recent earnings performance
            "ai_report": report_text                                       # Full AI-generated summary
        }
    except Exception as e:
        # If anything goes wrong, log the error and send a 500 error to the frontend
        print(f"🔥 BACKEND ERROR: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/")
async def root():
    """
    Root endpoint to check if the API is running.
    Visit http://127.0.0.1:8000/ to see this message.
    """
    return {"message": "AlphaStock API is running! Visit /docs for API documentation."}