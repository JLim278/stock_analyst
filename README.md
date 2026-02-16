# AlphaStock AI 📈

A professional stock analysis dashboard powered by AI that provides real-time technical analysis, price data, and AI-generated insights for any stock ticker.

![Homepage](screenshots/alpha_stock_1.png)
![Chart](screenshots/alpha_stock_2.png)
![Analysis](screenshots/alpha_stock_3.png)

## ✨ Features

- **Real-time Stock Data**: Fetches current prices and historical data using Yahoo Finance
- **Technical Analysis**: 
  - 50-day Moving Average
  - RSI (Relative Strength Index)
  - Analyst Rating (BUY/SELL/NEUTRAL)
- **AI-Powered Insights**: Uses Google Gemini AI to analyze:
  - Long-term returns potential
  - Company profitability
  - Growth prospects
  - Cash position
  - Earnings performance
- **Interactive UI**: 
  - Centered search that transitions to top-right after first search
  - Collapsible accordion sections for detailed analysis
  - Price action chart visualization
- **Search History**: SQLite database stores all analyses

## 🛠️ Tech Stack

**Backend:**
- FastAPI (Python web framework)
- yfinance (Stock data)
- Google Gemini AI (Analysis)
- SQLite (Database)
- Pydantic (Data validation)

**Frontend:**
- Vanilla JavaScript
- Chart.js (Visualization)
- CSS3 (Styling & animations)

## 📋 Prerequisites

- Python 3.8 or higher
- Google Gemini API key ([Get one here](https://ai.google.dev/))
- pip (Python package manager)

## 🚀 Installation

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/stock_analyst.git
cd stock_analyst
```

### 2. Set up Python virtual environment
```bash
python -m venv .venv

# On macOS/Linux:
source .venv/bin/activate

# On Windows:
.venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r backend/requirements.txt
```

### 4. Configure environment variables
```bash
# Copy the example file
cp .env.example .env

# Edit .env and add your Gemini API key
# GEMINI_API_KEY=your_actual_api_key_here
```

### 5. Run the backend server
```bash
cd backend
uvicorn main:app --reload --port 8000
```

The API will be available at `http://127.0.0.1:8000`

### 6. Open the frontend
Simply open `frontend/index.html` in your web browser, or use a local server:

```bash
cd frontend
python -m http.server 8080
```

Then visit `http://127.0.0.1:8080`

## 📖 Usage

1. Enter a stock ticker symbol (e.g., AAPL, NVDA, TSLA)
2. Click "Analyze" or press Enter
3. View real-time price, technical indicators, and AI analysis
4. Click on any section to expand and read detailed insights

## 🏗️ Project Structure

```
stock_analyst/
├── backend/
│   ├── database.py      # SQLite database functions
│   ├── engine.py        # Stock analysis & AI logic
│   ├── main.py          # FastAPI application
│   ├── schemas.py       # Pydantic data models
│   └── requirements.txt # Python dependencies
├── frontend/
│   ├── index.html       # Main HTML page
│   ├── script.js        # JavaScript logic
│   └── style.css        # Styling & animations
├── .env.example         # Environment variables template
├── .gitignore           # Git ignore rules
└── README.md            # This file
```

## 🔧 API Endpoints

### `GET /analyze/{ticker}`
Analyzes a stock and returns comprehensive data.

**Example:**
```bash
curl http://127.0.0.1:8000/analyze/AAPL
```

**Response:**
```json
{
  "ticker": "AAPL",
  "current_price": 182.50,
  "rsi_14": 58.32,
  "moving_average_50": 178.45,
  "sentiment_score": 0.0,
  "long_term_returns": "Apple has historically...",
  "profitability": "Apple is highly profitable...",
  "growth": "Growth prospects remain strong...",
  "cash_position": "Apple maintains a massive cash reserve...",
  "earnings_report": "Recent earnings exceeded expectations...",
  "ai_report": "Summary of overall analysis..."
}
```

### `GET /`
Health check endpoint.

### `GET /docs`
Interactive API documentation (Swagger UI).

## 🎨 Customization

### Change Analyst Rating Logic
Edit the `determineRating()` function in `frontend/script.js`:
```javascript
function determineRating(price, ma50, rsi) {
    // Customize your rating criteria here
    if (price > ma50 && rsi < 70) {
        return 'BUY';
    }
    // ... your logic
}
```

### Modify AI Prompt
Edit the prompt in `backend/engine.py` to change what the AI analyzes.

### Style Changes
All styling is in `frontend/style.css` - modify colors, animations, etc.

## ⚠️ Disclaimer

This tool is for educational and informational purposes only. It is not financial advice. Always do your own research and consult with a qualified financial advisor before making investment decisions.