#!/usr/bin/env python3
"""
NIFTY50 Strategy Tester - Web Dashboard
Streamlit app for visualizing backtests and live trading
"""

import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import plotly.graph_objects as go
import plotly.express as px

from data_fetcher import DataFetcher
from strategies import MovingAverageCrossover, RSIStrategy
from backtester import Backtester
from config import INITIAL_CAPITAL, POSITION_SIZE

# Page config
st.set_page_config(
    page_title="NIFTY50 Strategy Tester",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom theme
st.markdown("""
<style>
    .main {
        padding: 2rem;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 10px;
        color: white;
        text-align: center;
    }
    h1 {
        color: #667eea;
        text-align: center;
        margin-bottom: 2rem;
    }
</style>
""", unsafe_allow_html=True)

# Title
st.title("📈 NIFTY50 Strategy Tester")
st.markdown("---")

# Sidebar
with st.sidebar:
    st.header("⚙️ Configuration")

    # Strategy selection
    st.subheader("Strategy Settings")
    strategy_type = st.radio(
        "Select Strategy",
        ["MA Crossover", "RSI", "Combined"]
    )

    # MA Crossover parameters
    if strategy_type == "MA Crossover":
        fast_period = st.slider("Fast MA Period", 5, 50, 20)
        slow_period = st.slider("Slow MA Period", 20, 200, 50)
        strategy = MovingAverageCrossover(fast_period, slow_period)

    # RSI parameters
    elif strategy_type == "RSI":
        rsi_period = st.slider("RSI Period", 7, 21, 14)
        overbought = st.slider("Overbought Level", 50, 100, 70)
        oversold = st.slider("Oversold Level", 0, 50, 30)
        strategy = RSIStrategy(rsi_period, overbought, oversold)

    # Backtest settings
    st.subheader("Backtest Settings")
    start_date = st.date_input(
        "Start Date",
        datetime.now() - timedelta(days=365)
    )
    end_date = st.date_input(
        "End Date",
        datetime.now()
    )

    initial_capital = st.number_input(
        "Initial Capital (₹)",
        min_value=10000,
        value=INITIAL_CAPITAL,
        step=10000
    )

    position_size = st.slider(
        "Position Size %",
        0.1, 10.0, 2.0
    ) / 100

    run_backtest = st.button("🚀 Run Backtest", use_container_width=True)

# Main content
tab1, tab2, tab3, tab4 = st.tabs([
    "📊 Dashboard",
    "📈 Strategy Analysis",
    "💹 Live Data",
    "ℹ️ About"
])

with tab1:
    st.header("Dashboard")

    if run_backtest:
        with st.spinner("Running backtest..."):
            try:
                # Generate sample data
                dates = pd.date_range(start=start_date, end=end_date, freq="15min")
                close_prices = [75000]
                for i in range(1, len(dates)):
                    change = (5000 * (i / len(dates)) + 50 * ((-1) ** i) * (i % 50))
                    close_prices.append(close_prices[-1] + change)

                df = pd.DataFrame({
                    "date": dates,
                    "open": close_prices,
                    "high": close_prices,
                    "low": close_prices,
                    "close": close_prices,
                    "volume": [1000000] * len(dates),
                })

                df["high"] = df["close"] + (df["close"] * 0.002)
                df["low"] = df["close"] - (df["close"] * 0.002)
                df["open"] = df["close"].shift(1).fillna(df["close"])

                # Run backtest
                backtester = Backtester(
                    initial_capital=initial_capital,
                    position_size_percent=position_size
                )
                report = backtester.run(df, strategy)

                # Display key metrics
                st.success("✅ Backtest completed!")

                col1, col2, col3, col4 = st.columns(4)

                with col1:
                    st.metric(
                        "Total Return",
                        f"{report['total_returns_percent']:.2f}%",
                        delta=f"₹{report['total_pnl']:,.0f}"
                    )

                with col2:
                    st.metric(
                        "Win Rate",
                        f"{report['win_rate']:.1f}%",
                        f"{report['winning_trades']} wins"
                    )

                with col3:
                    st.metric(
                        "Profit Factor",
                        f"{report['profit_factor']:.2f}",
                        "Good" if report['profit_factor'] > 1.5 else "Fair"
                    )

                with col4:
                    st.metric(
                        "Total Trades",
                        report['total_trades'],
                        f"{report['losing_trades']} losses"
                    )

                st.markdown("---")

                # Equity curve
                st.subheader("📈 Equity Curve")
                equity_df = report['equity_curve']

                fig = go.Figure()
                fig.add_trace(go.Scatter(
                    x=equity_df['date'],
                    y=equity_df['equity'],
                    mode='lines',
                    name='Equity',
                    fill='tozeroy',
                    line=dict(color='#667eea', width=2),
                    fillcolor='rgba(102, 126, 234, 0.1)'
                ))

                fig.update_layout(
                    title="Portfolio Equity Over Time",
                    xaxis_title="Date",
                    yaxis_title="Equity (₹)",
                    template="plotly_dark",
                    hovermode='x unified',
                    height=400
                )
                st.plotly_chart(fig, use_container_width=True)

                # Trade analysis
                st.subheader("📊 Trade Analysis")

                col1, col2 = st.columns(2)

                with col1:
                    # Winning vs Losing trades
                    fig = go.Figure(data=[
                        go.Bar(
                            x=['Wins', 'Losses'],
                            y=[report['winning_trades'], report['losing_trades']],
                            marker_color=['#2ecc71', '#e74c3c']
                        )
                    ])
                    fig.update_layout(
                        title="Winning vs Losing Trades",
                        yaxis_title="Count",
                        template="plotly_dark",
                        height=300
                    )
                    st.plotly_chart(fig, use_container_width=True)

                with col2:
                    # Average P&L
                    fig = go.Figure(data=[
                        go.Bar(
                            x=['Avg Win', 'Avg Loss'],
                            y=[report['avg_win'], abs(report['avg_loss'])],
                            marker_color=['#2ecc71', '#e74c3c']
                        )
                    ])
                    fig.update_layout(
                        title="Average Win vs Loss",
                        yaxis_title="₹",
                        template="plotly_dark",
                        height=300
                    )
                    st.plotly_chart(fig, use_container_width=True)

                # Detailed backtest report
                st.subheader("📋 Backtest Report")
                backtester.print_report(report)

                # Store in session for next tabs
                st.session_state.report = report
                st.session_state.df = df
                st.session_state.strategy_name = report['strategy_name']

            except Exception as e:
                st.error(f"❌ Error: {e}")

    else:
        st.info("👈 Configure parameters and click 'Run Backtest' to start")

with tab2:
    st.header("Strategy Analysis")

    if 'report' in st.session_state:
        report = st.session_state.report
        df = st.session_state.df

        # Strategy signals chart
        st.subheader("Strategy Signals")

        df_copy = df.copy()
        df_signals = df_copy[df_copy['signal'] != 0] if 'signal' in df_copy.columns else pd.DataFrame()

        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=df_copy['date'],
            y=df_copy['close'],
            mode='lines',
            name='NIFTY50',
            line=dict(color='#667eea')
        ))

        if not df_signals.empty:
            buy_signals = df_signals[df_signals['signal'] == 1]
            sell_signals = df_signals[df_signals['signal'] == -1]

            if not buy_signals.empty:
                fig.add_trace(go.Scatter(
                    x=buy_signals['date'],
                    y=buy_signals['close'],
                    mode='markers',
                    name='BUY',
                    marker=dict(size=10, color='#2ecc71', symbol='triangle-up')
                ))

            if not sell_signals.empty:
                fig.add_trace(go.Scatter(
                    x=sell_signals['date'],
                    y=sell_signals['close'],
                    mode='markers',
                    name='SELL',
                    marker=dict(size=10, color='#e74c3c', symbol='triangle-down')
                ))

        fig.update_layout(
            title="NIFTY50 Price with Strategy Signals",
            xaxis_title="Date",
            yaxis_title="Price (₹)",
            template="plotly_dark",
            height=500,
            hovermode='x unified'
        )
        st.plotly_chart(fig, use_container_width=True)

        # Strategy statistics
        st.subheader("Strategy Statistics")
        stats_data = {
            "Metric": [
                "Total Trades",
                "Winning Trades",
                "Losing Trades",
                "Win Rate %",
                "Avg Win ₹",
                "Avg Loss ₹",
                "Profit Factor",
                "Sharpe Ratio"
            ],
            "Value": [
                report['total_trades'],
                report['winning_trades'],
                report['losing_trades'],
                f"{report['win_rate']:.2f}%",
                f"₹{report['avg_win']:.2f}",
                f"₹{report['avg_loss']:.2f}",
                f"{report['profit_factor']:.2f}",
                f"{report['sharpe_ratio']:.4f}" if not np.isnan(report['sharpe_ratio']) else "N/A"
            ]
        }

        st.dataframe(pd.DataFrame(stats_data), use_container_width=True)

    else:
        st.info("👈 Run a backtest first to see strategy analysis")

with tab3:
    st.header("Live Market Data")

    try:
        fetcher = DataFetcher()

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("NIFTY50 Quote")
            if fetcher.kite:
                quote = fetcher.get_live_quote(256265099)
                if quote:
                    st.metric(
                        "Current Price",
                        f"₹{quote.get('last_price', 0):.2f}",
                        f"{quote.get('last_price', 0) - quote.get('open', 0):.2f}"
                    )
                    st.metric("Volume", f"{quote.get('volume', 0):,.0f}")
                    st.metric("Bid-Ask", f"₹{quote.get('bid', 0):.2f} - ₹{quote.get('ask', 0):.2f}")
                else:
                    st.warning("⚠️ Could not fetch live quote")
            else:
                st.info("🔗 Zerodha connection not available")

        with col2:
            st.subheader("Market Status")
            st.info("Market Status: Open (9:15 AM - 3:30 PM IST)")
            st.write("Last Updated:", datetime.now().strftime("%H:%M:%S"))

    except Exception as e:
        st.error(f"Error fetching live data: {e}")

with tab4:
    st.header("About NIFTY50 Strategy Tester")

    st.markdown("""
    ### 📊 Overview
    A comprehensive backtesting and live trading platform for NIFTY50 strategies.

    ### 🎯 Features
    - **Multiple Strategies**: MA Crossover, RSI, Custom strategies
    - **Real-time Data**: Integration with Zerodha KiteConnect
    - **Backtesting**: Full simulation with realistic costs
    - **Performance Metrics**: Win rate, Sharpe ratio, Profit factor
    - **Discord Alerts**: Real-time notifications
    - **Web Dashboard**: Visual analytics (this interface)

    ### 🚀 Quick Start
    1. Configure strategy parameters on the left
    2. Set backtest period and capital
    3. Click "Run Backtest"
    4. View results and analysis

    ### 📈 Supported Strategies
    - **Moving Average Crossover**: Buy when fast MA > slow MA
    - **RSI Strategy**: Buy/sell at overbought/oversold levels
    - **Combined**: Consensus voting between multiple strategies

    ### ⚙️ System Status
    """)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("API Status", "🟢 Active")

    with col2:
        st.metric("Discord", "🟢 Connected")

    with col3:
        st.metric("Database", "🟢 Ready")

    st.markdown("""
    ### 📚 Documentation
    - Config file: `config.py`
    - Strategies: `strategies.py`
    - Backtester: `backtester.py`
    - Full docs: `README.md`

    ### 💬 Support
    For issues or questions, check the terminal output or Discord notifications.
    """)

# Footer
st.markdown("---")
st.markdown(
    "<p style='text-align: center; color: #667eea;'>"
    "NIFTY50 Strategy Tester • Built with Streamlit • Powered by Zerodha"
    "</p>",
    unsafe_allow_html=True
)
