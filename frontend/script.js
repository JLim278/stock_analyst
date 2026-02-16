// Global variables
let currentChart;           // Stores the Chart.js chart instance
let hasSearched = false;    // Tracks if user has searched (for UI transition)

async function getAnalysis() {
    // Get the ticker symbol from whichever search box is currently visible
    const ticker = (document.getElementById('tickerInputCenter')?.value || 
                   document.getElementById('tickerInput')?.value).toUpperCase();
    
    // Validate that user entered something
    if (!ticker) return alert("Please enter a ticker!");

    // Show loading spinner, hide results
    document.getElementById('loader').style.display = 'block';
    document.getElementById('mainDisplay').style.display = 'none';

    try {
        // Step 1: Send request to Python backend
        console.log("1. Sending request to backend for:", ticker);
        const response = await fetch(`http://127.0.0.1:8000/analyze/${ticker}`);
        
        console.log("2. Backend responded with status:", response.status);
        
        // Check if backend returned an error
        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.detail || 'Backend error');
        }
        
        // Step 2: Parse the JSON data from backend
        const data = await response.json();
        console.log("3. Data received from Python:", data);
        
        // Step 3: If this is the first search, move search bar to top right
        if (!hasSearched) {
            document.getElementById('centerSearch').style.display = 'none';
            document.getElementById('topHeader').style.display = 'flex';
            hasSearched = true;
        }
        
        // Step 4: Update the UI with the stock data
        updateUI(data);
        
        // Step 5: Hide loader and show results
        document.getElementById('loader').style.display = 'none';
        document.getElementById('mainDisplay').style.display = 'block';
        
    } catch (error) {
        // If anything goes wrong, show error message to user
        console.error("❌ ERROR:", error);
        document.getElementById('loader').style.display = 'none';
        document.getElementById('mainDisplay').style.display = 'block';
        
        // Display error in the conclusions section
        document.getElementById('conclusions').innerHTML = `
            <div style="background: #ffebee; color: #c62828; padding: 20px; border-radius: 8px; margin-top: 20px;">
                <h3>⚠️ Error</h3>
                <p><strong>Message:</strong> ${error.message}</p>
                <p>Check the console (F12) for more details.</p>
            </div>`;
    }
}

function updateUI(data) {
    console.log("4. Updating the UI text...");
    
    // Convert data to numbers safely (fallback to 0 if invalid)
    const safePrice = Number(data.current_price) || 0;
    const safeRsi = Number(data.rsi_14) || 0;
    const safeMA = Number(data.moving_average_50) || safePrice;

    // Update the stat cards with stock data
    document.getElementById('priceDisplay').innerText = `$${safePrice.toFixed(2)}`;
    document.getElementById('maDisplay').innerText = `$${safeMA.toFixed(2)}`;
    document.getElementById('rsiDisplay').innerText = safeRsi.toFixed(2);

    // Calculate and display the analyst rating (BUY/SELL/NEUTRAL)
    const rating = determineRating(safePrice, safeMA, safeRsi);
    const ratingElement = document.getElementById('analystRating');
    ratingElement.innerText = rating;
    
    // Apply color styling based on rating
    ratingElement.className = 'rating-badge';
    if (rating === 'BUY') {
        ratingElement.classList.add('rating-buy');      // Green
    } else if (rating === 'SELL') {
        ratingElement.classList.add('rating-sell');     // Red
    } else {
        ratingElement.classList.add('rating-neutral');  // Gray
    }

    // Build the accordion sections with AI-generated analysis
    const conclusions = document.getElementById('conclusions');
    const sections = [
        { title: "Is the stock giving returns long term?", content: data.long_term_returns || "N/A" },
        { title: "Are they profitable?", content: data.profitability || "N/A" },
        { title: "Are they growing?", content: data.growth || "N/A" },
        { title: "Do they have cash?", content: data.cash_position || "N/A" },
        { title: "Earnings Hit or Miss?", content: data.earnings_report || "N/A" }
    ];

    // Generate HTML for each accordion item
    conclusions.innerHTML = sections.map(sec => `
        <div class="accordion-item" onclick="this.classList.toggle('active')">
            <div class="accordion-header">
                <span>${sec.title}</span>
                <span>💰</span>
            </div>
            <div class="accordion-content">${sec.content}</div>
        </div>
    `).join('');

    // Render the price chart
    console.log("5. Rendering Chart...");
    renderChart(data.ticker);
    console.log("6. SUCCESS!");
}

function determineRating(price, ma50, rsi) {
    /**
     * Calculate analyst rating based on technical indicators.
     * 
     * Logic:
     * - BUY: Price is above 50-day MA (uptrend) AND RSI < 70 (not overbought)
     * - SELL: Price is below 50-day MA (downtrend) AND RSI > 30 (not oversold)
     * - NEUTRAL: Everything else (sideways or extreme RSI)
     */
    
    if (price > ma50 && rsi < 70) {
        return 'BUY';
    } else if (price < ma50 && rsi > 30) {
        return 'SELL';
    } else {
        return 'NEUTRAL';
    }
}

function renderChart(ticker) {
    // Get the canvas element where the chart will be drawn
    const canvas = document.getElementById('stockChart');
    if (!canvas) {
        console.error("❌ Could not find canvas element");
        return;
    }
    
    const ctx = canvas.getContext('2d');
    
    // Destroy the old chart if it exists (prevents overlapping charts)
    if (currentChart) {
        currentChart.destroy();
    }

    // Check if Chart.js library loaded successfully
    if (typeof Chart === 'undefined') {
        console.error("❌ Chart.js library not loaded!");
        canvas.parentElement.innerHTML = '<p style="text-align: center; color: #999;">Chart unavailable</p>';
        return;
    }

    // Create a new line chart with dummy data
    // TODO: Replace with real historical price data from backend
    currentChart = new Chart(ctx, {
        type: 'line',
        data: {
            labels: ['Week 1', 'Week 2', 'Week 3', 'Week 4'],
            datasets: [{
                label: `${ticker} Price Action`,
                data: [Math.random() * 100, Math.random() * 100, Math.random() * 100, 150],
                borderColor: '#2c3e50',
                backgroundColor: 'rgba(44, 62, 80, 0.1)',
                tension: 0.4,      // Smooth curve
                fill: true         // Fill area under line
            }]
        },
        options: {
            responsive: true,
            plugins: {
                legend: {
                    display: true,
                    position: 'top'
                }
            },
            scales: {
                y: {
                    beginAtZero: false  // Start Y-axis at lowest data point
                }
            }
        }
    });
}