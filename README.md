# 📈 Stock Market Analyzer

A real-time, browser-based stock analysis dashboard built entirely in Python. Pulls live market data from Yahoo Finance and presents it through professional-grade interactive charts with technical indicators — all running locally in your browser with a single command.

---

## 🖥️ Live Demo

> _Deploy your own instance — see [Deployment](#-deployment) section below_

---

## ✨ Features

### Three Powerful Modes

**📊 Full Dashboard**
- Live candlestick chart with real-time OHLCV data
- Bollinger Bands (20-period, ±2σ volatility envelope)
- SMA 20 and SMA 50 moving average overlays
- Volume bar chart with 20-day moving average
- RSI (14-period) with overbought/oversold zones
- MACD with signal line and histogram
- Live metric cards — current price, 52W high/low, market cap, P/E ratio

**🗓 Multi-Range View**
- 2×2 grid showing 1 Day, 1 Week, 1 Month and 1 Year simultaneously
- Percentage return displayed for each time frame
- SMA 20 overlay on each panel

**⚖️ Comparison Mode**
- Compare multiple stocks on a single normalized chart
- All stocks start at 0% so performance is fairly comparable regardless of price
- Supports any combination of Indian, US or global stocks

---

### Smart Sidebar
- Searchable watchlist dropdowns organized by category — Indian Stocks, US Tech, Indices
- Multi-select picker in Comparison mode
- Dropdowns reset automatically when a new selection is made

---

## 📊 Technical Indicators

| Indicator | Periods | What it shows |
|-----------|---------|---------------|
| SMA | 20, 50 | Trend direction |
| Bollinger Bands | 20, ±2σ | Volatility envelope |
| RSI | 14 | Momentum — overbought/oversold |
| MACD | 12/26/9 | Trend reversal signals |
| Volume MA | 20 | Volume trend confirmation |

---

## ⏱ Supported Time Ranges

| Range | Interval | Best for |
|-------|----------|----------|
| 1D | 5 minutes | Intraday trading |
| 5D | 15 minutes | Short term |
| 1W | 1 hour | Weekly trend |
| 1M | Daily | Monthly trend |
| 3M | Daily | Quarterly analysis |
| 6M | Weekly | Medium term |
| 1Y | Weekly | Annual performance |
| 5Y | Monthly | Long term investing |

---

## 🛠 Tech Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| Language | Python 3.8+ | Core logic |
| Data | yfinance | Yahoo Finance API wrapper |
| Charts | Plotly | Interactive visualizations |
| Web App | Streamlit | Browser-based UI framework |
| Data Processing | Pandas | DataFrame operations |
| Styling | Custom CSS | Dark theme, typography, layout |

---

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- pip

### Installation

**1. Clone the repository**
```bash
git clone https://github.com/yourusername/stock-analyzer.git
cd stock-analyzer
```

**2. Install dependencies**
```bash
pip install -r requirements.txt
```

**3. Run the app**
```bash
streamlit run stock_analyzer_app.py
```

**4. Open your browser**
```
http://localhost:8501
```

---

## 📦 Requirements

```
streamlit>=1.28.0
yfinance>=0.2.28
plotly>=5.17.0
pandas>=2.0.0
```

Or install directly:
```bash
pip install streamlit yfinance plotly pandas
```

---

## 📁 Project Structure

```
stock-analyzer/
│
├── stock_analyzer_app.py   # Main application
├── requirements.txt        # Python dependencies
├── README.md               # Project documentation
└── .gitignore              # Git ignore rules
```

---

## 🌐 Deployment

### Streamlit Community Cloud (Free, Recommended)

1. Push this repository to GitHub
2. Go to share.streamlit.io
3. Sign in with GitHub
4. Click New app and select your repository
5. Set Main file path to stock_analyzer_app.py
6. Click Deploy

Your app will be live at:
```
https://yourusername-stock-analyzer.streamlit.app
```

---

## 📈 Supported Stock Formats

| Market | Format | Example |
|--------|--------|---------|
| US Stocks | Ticker symbol | AAPL, TSLA, NVDA |
| NSE India | Ticker + .NS | TCS.NS, RELIANCE.NS |
| BSE India | Ticker + .BO | TCS.BO |
| Indian Indices | ^ prefix | ^NSEI, ^BSESN |
| US Indices | ^ prefix | ^GSPC, ^DJI |

---

## 🔮 Roadmap

- [ ] Price alerts — notify when RSI crosses thresholds
- [ ] Portfolio tracker — track multiple holdings with P&L
- [ ] Backtesting engine — test indicator-based strategies historically
- [ ] AI-powered chart summary — plain English explanation of what the chart shows
- [ ] Export charts as PNG/PDF
- [ ] Dark/light theme toggle

---

## ⚠️ Disclaimer

This tool is built for educational and informational purposes only. Nothing in this application constitutes financial advice. Always do your own research before making investment decisions.

---

## 🙋 Author

**[Your Name]**
- GitHub: @yourusername
- LinkedIn: Your LinkedIn

---

## 📄 License

This project is open source and available under the MIT License.

---

_Built with Python 🐍 • Data by Yahoo Finance 📡 • Charts by Plotly 📊_
