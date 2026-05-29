"""
╔══════════════════════════════════════════════════════════════╗
║        STOCK MARKET ANALYZER — Streamlit Web App            ║
║    Powered by Yahoo Finance API  •  Charts via Plotly        ║
╚══════════════════════════════════════════════════════════════╝

Requirements (install once):
    pip install streamlit yfinance plotly pandas

Run:
    streamlit run stock_analyzer_app.py
"""

import streamlit as st
import yfinance as yf
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# ── Page config (must be first Streamlit call) ────────────────
st.set_page_config(
    page_title="Stock Analyzer",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Clear stored sidebar state so it always opens expanded
js = "<script>window.parent.localStorage.removeItem('streamlit:sidebarState');</script>"
st.markdown(js, unsafe_allow_html=True)


# ── CSS Styling ───────────────────────────────────────────────
st.markdown("""
<style>
    /* ── Google Fonts ── */
    @import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Syne:wght@400;600;800&display=swap');

    /* ── Root variables ── */
    :root {
        --bg:        #0a0e17;
        --surface:   #111827;
        --surface2:  #1a2235;
        --border:    #1f2d45;
        --text:      #e2e8f0;
        --subtext:   #64748b;
        --green:     #10d97e;
        --red:       #ff4d6d;
        --blue:      #38bdf8;
        --orange:    #fb923c;
        --purple:    #a78bfa;
        --yellow:    #fbbf24;
        --accent:    #0ea5e9;
    }

    /* ── Global background ── */
    .stApp {
        background-color: var(--bg) !important;
        font-family: 'Syne', sans-serif;
    }

    /* ── Sidebar ── */
    [data-testid="stSidebar"] {
        background-color: var(--surface) !important;
        border-right: 1px solid var(--border);
    }
    [data-testid="stSidebar"] * {
        color: var(--text) !important;
        font-family: 'Syne', sans-serif !important;
    }

    /* ── Main content text ── */
    .stApp, .stApp p, .stApp span, .stApp label {
        color: var(--text) !important;
    }

    /* ── Inputs & selects ── */
    .stTextInput input,
    .stSelectbox select,
    div[data-baseweb="select"] {
        background-color: var(--surface2) !important;
        border: 1px solid var(--border) !important;
        color: var(--text) !important;
        border-radius: 8px !important;
        font-family: 'Space Mono', monospace !important;
        cursor: pointer !important;
    }
    div[data-baseweb="select"] * {
        background-color: var(--surface2) !important;
        color: var(--text) !important;
        cursor: pointer !important;
    }

    /* ── Buttons ── */
    .stButton > button {
        background: linear-gradient(135deg, #0ea5e9, #6366f1) !important;
        color: white !important;
        border: none !important;
        border-radius: 8px !important;
        font-family: 'Space Mono', monospace !important;
        font-weight: 700 !important;
        font-size: 14px !important;
        padding: 10px 24px !important;
        transition: opacity 0.2s ease !important;
        width: 100%;
    }
    .stButton > button:hover {
        opacity: 0.85 !important;
    }

    /* ── Metric cards ── */
    [data-testid="stMetric"] {
        background-color: var(--surface2) !important;
        border: 1px solid var(--border) !important;
        border-radius: 12px !important;
        padding: 16px !important;
    }
    [data-testid="stMetricLabel"] {
        color: var(--subtext) !important;
        font-size: 12px !important;
        font-family: 'Space Mono', monospace !important;
        text-transform: uppercase;
        letter-spacing: 0.08em;
    }
    [data-testid="stMetricValue"] {
        color: var(--text) !important;
        font-family: 'Space Mono', monospace !important;
        font-size: 17px !important;
        font-weight: 600 !important;
    }
    [data-testid="stMetricDelta"] {
        font-family: 'Space Mono', monospace !important;
        font-size: 13px !important;
    }

    /* ── Tab styling ── */
    .stTabs [data-baseweb="tab-list"] {
        background-color: var(--surface) !important;
        border-bottom: 1px solid var(--border) !important;
        gap: 4px;
    }
    .stTabs [data-baseweb="tab"] {
        background-color: transparent !important;
        color: var(--subtext) !important;
        border-radius: 6px 6px 0 0 !important;
        font-family: 'Space Mono', monospace !important;
        font-size: 13px !important;
        padding: 10px 20px !important;
    }
    .stTabs [aria-selected="true"] {
        background-color: var(--surface2) !important;
        color: var(--accent) !important;
        border-bottom: 2px solid var(--accent) !important;
    }

    /* ── Divider ── */
    hr {
        border-color: var(--border) !important;
    }

    /* ── Header ── */
    .main-header {
        font-family: 'Syne', sans-serif;
        font-weight: 800;
        font-size: 2.1rem;
        background: linear-gradient(90deg, #38bdf8, #a78bfa);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0;
        line-height: 1.1;
    }
    .main-subheader {
        font-family: 'Space Mono', monospace;
        font-size: 0.78rem;
        color: #64748b;
        letter-spacing: 0.15em;
        text-transform: uppercase;
        margin-top: 4px;
        margin-bottom: 24px;
    }

    /* ── Company name pill ── */
    .company-pill {
        display: inline-block;
        background: var(--surface2);
        border: 1px solid var(--border);
        border-radius: 999px;
        padding: 4px 14px;
        font-family: 'Space Mono', monospace;
        font-size: 12px;
        color: var(--subtext);
        margin-bottom: 16px;
    }

    /* ── Watchlist quick-pick ── */
    .watchlist-label {
        font-family: 'Space Mono', monospace;
        font-size: 11px;
        color: var(--subtext);
        text-transform: uppercase;
        letter-spacing: 0.1em;
        margin-bottom: 8px;
    }

    /* ── Info box ── */
    .info-box {
        background: var(--surface2);
        border: 1px solid var(--border);
        border-radius: 10px;
        padding: 14px 18px;
        font-family: 'Space Mono', monospace;
        font-size: 12px;
        color: var(--subtext);
        margin-top: 12px;
        line-height: 1.8;
    }

    /* ── Hide Streamlit branding ── */
    #MainMenu, footer, header { visibility: hidden; }

    /* ── Main content margins ── */
    .block-container {
        padding-top: 2rem !important;
        padding-left: 5rem !important;
        padding-right: 5rem !important;
        max-width: 1400px !important;
    }

    /* ── Hide only the collapse (close) button inside sidebar ── */
    [data-testid="stSidebarCollapseButton"] { display: none !important; }

    /* ── Style the reopen tab (shown when sidebar is collapsed) ── */
    [data-testid="collapsedControl"] {
        display: flex !important;
        background-color: white !important;
        border-radius: 0 8px 8px 0 !important;
        width: 32px !important;
        height: 48px !important;
        align-items: center !important;
        justify-content: center !important;
        cursor: pointer !important;
        box-shadow: 2px 0 8px rgba(0,0,0,0.3) !important;
    }
    [data-testid="collapsedControl"] svg {
        fill: #0a0e17 !important;
        color: #0a0e17 !important;
    }
</style>
""", unsafe_allow_html=True)

# ── Color palette (for Plotly charts) ────────────────────────
THEME = {
    "bg":      "#0a0e17",
    "surface": "#111827",
    "border":  "#1f2d45",
    "text":    "#e2e8f0",
    "subtext": "#64748b",
    "green":   "#10d97e",
    "red":     "#ff4d6d",
    "blue":    "#38bdf8",
    "purple":  "#a78bfa",
    "orange":  "#fb923c",
    "yellow":  "#fbbf24",
    "grid":    "#1a2235",
}

MULTI_COLORS = [
    THEME["blue"], THEME["green"], THEME["orange"],
    THEME["purple"], THEME["yellow"], THEME["red"],
]

# ── Time range config ─────────────────────────────────────────
RANGES = {
    "1D":  {"period": "1d",  "interval": "5m",  "label": "1 Day"},
    "5D":  {"period": "5d",  "interval": "15m", "label": "5 Days"},
    "1W":  {"period": "5d",  "interval": "1h",  "label": "1 Week"},
    "1M":  {"period": "1mo", "interval": "1d",  "label": "1 Month"},
    "3M":  {"period": "3mo", "interval": "1d",  "label": "3 Months"},
    "6M":  {"period": "6mo", "interval": "1wk", "label": "6 Months"},
    "1Y":  {"period": "1y",  "interval": "1wk", "label": "1 Year"},
    "5Y":  {"period": "5y",  "interval": "1mo", "label": "5 Years"},
}

# ── Popular watchlist ─────────────────────────────────────────
WATCHLIST = {
    "Indian Stocks": ["TCS.NS", "RELIANCE.NS", "INFY.NS", "HDFCBANK.NS", "WIPRO.NS"],
    "US Tech":       ["AAPL", "MSFT", "GOOGL", "AMZN", "TSLA", "NVDA", "META"],
    "Indices":       ["^NSEI", "^BSESN", "^GSPC", "^DJI"],
}

# ── Data helpers ──────────────────────────────────────────────
@st.cache_data(ttl=300, show_spinner=False)
def fetch_data(ticker, period, interval):
    try:
        df = yf.Ticker(ticker).history(period=period, interval=interval)
        if df.empty:
            return pd.DataFrame()
        df.index = pd.to_datetime(df.index).tz_localize(None)
        return df
    except Exception:
        return pd.DataFrame()

@st.cache_data(ttl=300, show_spinner=False)
def fetch_info(ticker):
    try:
        info = yf.Ticker(ticker).info
        return {
            "name":     info.get("longName", ticker),
            "sector":   info.get("sector", "—"),
            "market_cap": info.get("marketCap"),
            "pe":       info.get("trailingPE"),
            "52w_high": info.get("fiftyTwoWeekHigh"),
            "52w_low":  info.get("fiftyTwoWeekLow"),
            "currency": info.get("currency", "USD"),
            "exchange": info.get("exchange", "—"),
        }
    except Exception:
        return {"name": ticker, "sector": "—", "currency": "USD", "exchange": "—"}

def add_indicators(df):
    close = df["Close"]
    df["SMA20"]     = close.rolling(20).mean()
    df["SMA50"]     = close.rolling(50).mean()
    std20           = close.rolling(20).std()
    df["BB_upper"]  = df["SMA20"] + 2 * std20
    df["BB_lower"]  = df["SMA20"] - 2 * std20
    delta           = close.diff()
    gain            = delta.clip(lower=0).rolling(14).mean()
    loss            = (-delta.clip(upper=0)).rolling(14).mean()
    rs              = gain / loss.replace(0, float("nan"))
    df["RSI"]       = 100 - (100 / (1 + rs))
    ema12           = close.ewm(span=12).mean()
    ema26           = close.ewm(span=26).mean()
    df["MACD"]      = ema12 - ema26
    df["MACD_sig"]  = df["MACD"].ewm(span=9).mean()
    df["MACD_hist"] = df["MACD"] - df["MACD_sig"]
    df["Vol_MA20"]  = df["Volume"].rolling(20).mean()
    return df

# ── Chart builders ────────────────────────────────────────────
def build_dashboard(df, ticker, info, range_label):
    latest    = df["Close"].iloc[-1]
    prev      = df["Close"].iloc[-2] if len(df) > 1 else latest
    pct       = (latest - prev) / prev * 100
    chg_color = THEME["green"] if pct >= 0 else THEME["red"]
    arrow     = "▲" if pct >= 0 else "▼"

    fig = make_subplots(
        rows=4, cols=1,
        shared_xaxes=True,
        row_heights=[0.50, 0.18, 0.16, 0.16],
        vertical_spacing=0.03,
        subplot_titles=("", "Volume", "RSI (14)", "MACD"),
    )

    # Candlestick
    fig.add_trace(go.Candlestick(
        x=df.index, open=df["Open"], high=df["High"],
        low=df["Low"], close=df["Close"], name="OHLC",
        increasing_line_color=THEME["green"],
        decreasing_line_color=THEME["red"],
        increasing_fillcolor=THEME["green"],
        decreasing_fillcolor=THEME["red"],
        line=dict(width=1),
    ), row=1, col=1)

    # Bollinger Bands
    fig.add_trace(go.Scatter(x=df.index, y=df["BB_upper"],
        line=dict(color=THEME["purple"], width=1, dash="dot"),
        name="BB Upper", legendgroup="bb"), row=1, col=1)
    fig.add_trace(go.Scatter(x=df.index, y=df["BB_lower"],
        line=dict(color=THEME["purple"], width=1, dash="dot"),
        fill="tonexty", fillcolor="rgba(167,139,250,0.06)",
        name="BB Lower", legendgroup="bb"), row=1, col=1)

    # SMAs
    if df["SMA20"].notna().sum() > 5:
        fig.add_trace(go.Scatter(x=df.index, y=df["SMA20"],
            line=dict(color=THEME["blue"], width=1.5), name="SMA 20"), row=1, col=1)
    if df["SMA50"].notna().sum() > 5:
        fig.add_trace(go.Scatter(x=df.index, y=df["SMA50"],
            line=dict(color=THEME["orange"], width=1.5), name="SMA 50"), row=1, col=1)

    # Volume (indices like ^NSEI have no volume data — skip gracefully)
    has_volume = df["Volume"].sum() > 0
    if has_volume:
        vol_colors = [THEME["green"] if c >= o else THEME["red"]
                      for c, o in zip(df["Close"], df["Open"])]
        fig.add_trace(go.Bar(x=df.index, y=df["Volume"],
            marker_color=vol_colors, name="Volume",
            marker_line_width=0, opacity=0.8), row=2, col=1)
        fig.add_trace(go.Scatter(x=df.index, y=df["Vol_MA20"],
            line=dict(color=THEME["yellow"], width=1.5), name="Vol MA20"), row=2, col=1)
    else:
        fig.add_annotation(text="Volume data not available for indices",
            xref="x2", yref="y2", x=0.5, y=0.5,
            xanchor="center", showarrow=False,
            font=dict(color=THEME["subtext"], size=12), row=2, col=1)

    # RSI
    fig.add_trace(go.Scatter(x=df.index, y=df["RSI"],
        line=dict(color=THEME["orange"], width=2), name="RSI"), row=3, col=1)
    for lvl, clr in [(70, THEME["red"]), (30, THEME["green"])]:
        fig.add_hline(y=lvl, line_color=clr, line_width=1,
                      line_dash="dash", row=3, col=1)

    # MACD
    hist_colors = [THEME["green"] if v >= 0 else THEME["red"]
                   for v in df["MACD_hist"].fillna(0)]
    fig.add_trace(go.Bar(x=df.index, y=df["MACD_hist"],
        marker_color=hist_colors, name="MACD Hist",
        marker_line_width=0), row=4, col=1)
    fig.add_trace(go.Scatter(x=df.index, y=df["MACD"],
        line=dict(color=THEME["blue"], width=1.5), name="MACD"), row=4, col=1)
    fig.add_trace(go.Scatter(x=df.index, y=df["MACD_sig"],
        line=dict(color=THEME["orange"], width=1.5), name="Signal"), row=4, col=1)

    axis_style = dict(
        gridcolor=THEME["grid"], gridwidth=1,
        showline=True, linecolor=THEME["border"],
        tickfont=dict(size=11), zerolinecolor=THEME["border"],
    )
    for i in range(1, 5):
        fig.update_xaxes(axis_style, row=i, col=1)
        fig.update_yaxes(axis_style, row=i, col=1)
    fig.update_yaxes(range=[0, 100], row=3, col=1)

    fig.update_layout(
        paper_bgcolor=THEME["bg"],
        plot_bgcolor=THEME["surface"],
        font=dict(color=THEME["text"], family="'Space Mono', monospace"),
        legend=dict(bgcolor=THEME["surface"], bordercolor=THEME["border"],
                    borderwidth=1, font=dict(size=11),
                    orientation="h", y=1.01, x=0.5, xanchor="center"),
        xaxis_rangeslider_visible=False,
        height=800,
        margin=dict(l=50, r=30, t=40, b=30),
        hovermode="x unified",
    )
    return fig


def build_multi_range(ticker, info):
    ranges = [("1D", "1 Day"), ("1W", "1 Week"), ("1M", "1 Month"), ("1Y", "1 Year")]
    fig = make_subplots(rows=2, cols=2,
        subplot_titles=[l for _, l in ranges],
        vertical_spacing=0.14, horizontal_spacing=0.06)
    positions = [(1,1),(1,2),(2,1),(2,2)]

    for (rk, label), (row, col) in zip(ranges, positions):
        cfg = RANGES[rk]
        df  = fetch_data(ticker, cfg["period"], cfg["interval"])
        if df.empty:
            continue
        df    = add_indicators(df)
        pct   = (df["Close"] - df["Close"].iloc[0]) / df["Close"].iloc[0] * 100
        color = THEME["green"] if pct.iloc[-1] >= 0 else THEME["red"]
        fill  = "rgba(16,217,126,0.10)" if pct.iloc[-1] >= 0 else "rgba(255,77,109,0.10)"

        fig.add_trace(go.Scatter(x=df.index, y=df["Close"],
            mode="lines", line=dict(color=color, width=2),
            fill="tozeroy", fillcolor=fill,
            name=label, showlegend=False), row=row, col=col)

        if df["SMA20"].notna().sum() > 3:
            fig.add_trace(go.Scatter(x=df.index, y=df["SMA20"],
                line=dict(color=THEME["blue"], width=1, dash="dot"),
                name="SMA20", showlegend=False), row=row, col=col)

    fig.update_layout(
        paper_bgcolor=THEME["bg"], plot_bgcolor=THEME["surface"],
        font=dict(color=THEME["text"], family="'Space Mono', monospace"),
        height=620, margin=dict(l=40, r=30, t=50, b=30),
    )
    axis_style = dict(gridcolor=THEME["grid"], showline=True,
                      linecolor=THEME["border"], tickfont=dict(size=10))
    fig.update_xaxes(axis_style)
    fig.update_yaxes(axis_style)
    return fig


def build_comparison(tickers, range_key):
    cfg = RANGES[range_key]
    fig = go.Figure()
    for i, ticker in enumerate(tickers):
        df = fetch_data(ticker, cfg["period"], cfg["interval"])
        if df.empty:
            continue
        color = MULTI_COLORS[i % len(MULTI_COLORS)]
        norm  = (df["Close"] / df["Close"].iloc[0] - 1) * 100
        sign  = "+" if norm.iloc[-1] >= 0 else ""
        fig.add_trace(go.Scatter(
            x=df.index, y=norm, mode="lines",
            line=dict(color=color, width=2.5),
            name=f"{ticker.upper()}  {sign}{norm.iloc[-1]:.1f}%",
        ))
    fig.add_hline(y=0, line_color=THEME["border"], line_width=1, line_dash="dash")
    fig.update_layout(
        paper_bgcolor=THEME["bg"], plot_bgcolor=THEME["surface"],
        font=dict(color=THEME["text"], family="'Space Mono', monospace"),
        yaxis=dict(ticksuffix="%", gridcolor=THEME["grid"],
                   showline=True, linecolor=THEME["border"]),
        xaxis=dict(gridcolor=THEME["grid"], showline=True, linecolor=THEME["border"]),
        legend=dict(bgcolor=THEME["surface"], bordercolor=THEME["border"],
                    borderwidth=1, font=dict(size=13)),
        height=500, margin=dict(l=50, r=30, t=30, b=40),
        hovermode="x unified",
    )
    return fig


# ══════════════════════════════════════════════════════════════
#  UI LAYOUT
# ══════════════════════════════════════════════════════════════

# ── Sidebar ───────────────────────────────────────────────────
with st.sidebar:
    st.markdown('<div class="main-header">📈 Stock<br>Analyzer</div>', unsafe_allow_html=True)
    st.markdown('<div class="main-subheader">Market Intelligence Tool</div>', unsafe_allow_html=True)
    st.divider()

    # Mode selector
    mode = st.selectbox("Mode", [
        "📊 Full Dashboard",
        "🗓 Multi-Range View",
        "⚖️ Compare Stocks",
    ])

    st.divider()

    # Quick watchlist — changes based on mode
    st.markdown('<div class="watchlist-label">Quick Pick</div>', unsafe_allow_html=True)

    # Flatten all tickers for multiselect
    all_tickers = [t for tickers in WATCHLIST.values() for t in tickers]

    if mode == "⚖️ Compare Stocks":
        # Multi-select for comparison mode
        st.markdown("<small style='color:#64748b;font-family:monospace'>Select stocks to compare</small>", unsafe_allow_html=True)
        selected_compare = st.multiselect(
            "Stocks",
            options=all_tickers,
            default=st.session_state.get("compare_picks", []),
            key="compare_multiselect",
            label_visibility="collapsed",
        )
        if selected_compare:
            st.session_state["compare_picks"] = selected_compare
            st.session_state["compare_input"] = " ".join(selected_compare)

    else:
        # Single select dropdowns for dashboard and multi-range modes
        def on_pick(group):
            selected = st.session_state[f"watchlist_{group}"]
            if selected != "— Select —":
                st.session_state["ticker_input"] = selected.strip()
                for other in WATCHLIST.keys():
                    if other != group:
                        st.session_state[f"watchlist_{other}"] = "— Select —"

        for group, tickers in WATCHLIST.items():
            options = ["— Select —"] + tickers
            if f"watchlist_{group}" not in st.session_state:
                st.session_state[f"watchlist_{group}"] = "— Select —"
            st.selectbox(
                group,
                options=options,
                key=f"watchlist_{group}",
                on_change=on_pick,
                args=(group,),
            )

    st.divider()
    st.markdown(
        '<div class="info-box">'
        '📡 Data via Yahoo Finance<br>'
        '🔄 Cached for 5 minutes<br>'
        '💡 Add .NS for NSE stocks<br>'
        '&nbsp;&nbsp;&nbsp;&nbsp;e.g. TCS.NS, INFY.NS'
        '</div>',
        unsafe_allow_html=True,
    )



# ── Main area ─────────────────────────────────────────────────

# ── MODE 1: Full Dashboard ────────────────────────────────────
if mode == "📊 Full Dashboard":
    col1, col2, col3 = st.columns([2, 1, 1])
    with col1:
        if "ticker_input" not in st.session_state:
            st.session_state["ticker_input"] = "AAPL"
        ticker = st.text_input(
            "Stock Ticker",
            placeholder="e.g. AAPL, TCS.NS, TSLA",
            key="ticker_input",
        ).strip().upper()
    with col2:
        range_key = st.selectbox("Time Range", list(RANGES.keys()), index=3)
    with col3:
        st.markdown("<br>", unsafe_allow_html=True)
        analyze = st.button("Analyze →")

    if ticker:
        cfg  = RANGES[range_key]
        info = fetch_info(ticker)
        df   = fetch_data(ticker, cfg["period"], cfg["interval"])

        if df.empty:
            st.error(f"❌ No data found for **{ticker}**. Check the ticker symbol.")
        else:
            df = add_indicators(df)

            # Drop NaN rows (incomplete weeks from Yahoo Finance) before reading price
            close_clean = df["Close"].dropna()
            latest = close_clean.iloc[-1]
            prev   = close_clean.iloc[-2] if len(close_clean) > 1 else latest
            pct    = (latest - prev) / prev * 100
            sign   = "+" if pct >= 0 else ""

            # Company name pill
            st.markdown(
                f'<div class="company-pill">🏢 {info["name"]}  •  {info["exchange"]}  •  {info["sector"]}</div>',
                unsafe_allow_html=True,
            )

            # Metric cards
            m1, m2, m3, m4, m5 = st.columns(5)
            m1.metric("Current Price", f"{info['currency']} {latest:,.2f}",
                      f"{sign}{pct:.2f}%")
            m2.metric("52W High",
                      f"{info['currency']} {info['52w_high']:,.2f}" if info.get("52w_high") else "—")
            m3.metric("52W Low",
                      f"{info['currency']} {info['52w_low']:,.2f}" if info.get("52w_low") else "—")
            m4.metric("Market Cap",
                      f"{info['market_cap']/1e9:.1f}B" if info.get("market_cap") else "—")
            m5.metric("P/E Ratio",
                      f"{info['pe']:.1f}" if info.get("pe") else "—")

            st.plotly_chart(
                build_dashboard(df, ticker, info, cfg["label"]),
                use_container_width=True,
            )


# ── MODE 2: Multi-Range View ──────────────────────────────────
elif mode == "🗓 Multi-Range View":
    col1, col2 = st.columns([3, 1])
    with col1:
        if "ticker_input" not in st.session_state:
            st.session_state["ticker_input"] = "TCS.NS"
        ticker = st.text_input(
            "Stock Ticker",
            placeholder="e.g. TCS.NS, AAPL",
            key="ticker_input",
        ).strip().upper()
    with col2:
        st.markdown("<br>", unsafe_allow_html=True)
        st.button("Load →")

    if ticker:
        info = fetch_info(ticker)
        st.markdown(
            f'<div class="company-pill">🏢 {info["name"]}  •  All Time Ranges</div>',
            unsafe_allow_html=True,
        )

        with st.spinner("Fetching all ranges..."):
            fig = build_multi_range(ticker, info)
        st.plotly_chart(fig, use_container_width=True)


# ── MODE 3: Compare Stocks ────────────────────────────────────
elif mode == "⚖️ Compare Stocks":
    col1, col2 = st.columns([3, 1])
    with col1:
        # Pre-fill from sidebar multiselect if available
        sidebar_picks = st.session_state.get("compare_input", "")
        default_val = sidebar_picks if sidebar_picks else "AAPL MSFT GOOGL"
        raw = st.text_input(
            "Tickers (space separated)",
            value=default_val,
            placeholder="e.g. AAPL MSFT TSLA NVDA",
            key="compare_input",
        )
    with col2:
        range_key = st.selectbox("Time Range", list(RANGES.keys()), index=3)

    tickers = [t.strip().upper() for t in raw.split() if t.strip()]

    if tickers:
        with st.spinner(f"Fetching {', '.join(tickers)}..."):
            fig = build_comparison(tickers, range_key)

        st.markdown(
            f'<div class="company-pill">⚖️ Comparing: {" · ".join(tickers)}  •  {RANGES[range_key]["label"]}  •  Normalized Returns</div>',
            unsafe_allow_html=True,
        )
        st.plotly_chart(fig, use_container_width=True)

        # Individual stats
        st.divider()
        st.markdown("##### Individual Stats")
        cols = st.columns(len(tickers))
        for i, (ticker, col) in enumerate(zip(tickers, cols)):
            info = fetch_info(ticker)
            df   = fetch_data(ticker, RANGES[range_key]["period"], RANGES[range_key]["interval"])
            if not df.empty:
                latest = df["Close"].iloc[-1]
                prev   = df["Close"].iloc[-2] if len(df) > 1 else latest
                pct    = (latest - prev) / prev * 100
                sign   = "+" if pct >= 0 else ""
                col.metric(
                    ticker,
                    f"{info['currency']} {latest:,.2f}",
                    f"{sign}{pct:.2f}%",
                )
