import sqlite3

def init_db():
    """
    Initialize the database and create the history table if it doesn't exist.
    This runs when the app starts up.
    """
    # Connect to the SQLite database file (creates it if it doesn't exist)
    conn = sqlite3.connect('market_intelligence.db')
    cursor = conn.cursor()
    
    # Create the history table to store stock analysis records
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,  -- Auto-incrementing ID for each record
            ticker TEXT,                            -- Stock ticker symbol (e.g., AAPL, NVDA)
            report TEXT,                            -- AI-generated analysis summary
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP  -- Auto-set to current time
        )
    ''')
    
    # Save changes and close the connection
    conn.commit()
    conn.close()

def log_analysis(ticker, report):
    """
    Save a stock analysis to the database.
    
    Args:
        ticker: Stock symbol (e.g., "AAPL")
        report: AI-generated summary text
    """
    # Connect to the database
    conn = sqlite3.connect('market_intelligence.db')
    cursor = conn.cursor()
    
    # Insert the new analysis record into the history table
    cursor.execute('INSERT INTO history (ticker, report) VALUES (?, ?)', (ticker, report))
    
    # Save changes and close the connection
    conn.commit()
    conn.close()