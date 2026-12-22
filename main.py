#!/usr/bin/env python3
"""
NIFTY50 Strategy Tester - Main Entry Point
Backtests trading strategies on NIFTY50 data
"""

from datetime import datetime, timedelta
import pandas as pd
from data_fetcher import DataFetcher, DataCleaner
from strategies import MovingAverageCrossover, RSIStrategy
from backtester import Backtester
from notifier import DiscordNotifier
from config import (
    INITIAL_CAPITAL,
    POSITION_SIZE,
    BACKTEST_START_DATE,
    BACKTEST_END_DATE,
    DISCORD_WEBHOOK_URL,
)


def main():
    print("\n" + "=" * 60)
    print("NIFTY50 STRATEGY TESTER")
    print("=" * 60)

    # Initialize Discord notifier
    try:
        notifier = DiscordNotifier()
        print("✓ Discord notifier initialized")
    except ValueError:
        print("⚠ Discord webhook not configured - notifications disabled")
        notifier = None

    # Initialize data fetcher
    fetcher = DataFetcher()
    print("✓ Data fetcher initialized")

    # Fetch historical data
    print(f"\nFetching historical data from {BACKTEST_START_DATE} to {BACKTEST_END_DATE}...")

    # For demo, let's create sample data
    # In production, replace with actual Zerodha API call
    df = generate_sample_data(BACKTEST_START_DATE, BACKTEST_END_DATE)

    if df is None or df.empty:
        print("❌ Failed to fetch data")
        return

    print(f"✓ Loaded {len(df)} candles")

    # Clean data
    df = DataCleaner.clean_ohlc_data(df)
    df = DataCleaner.add_volume_analysis(df)
    print("✓ Data cleaned and prepared")

    # Initialize strategies
    strategies = {
        "MA Crossover": MovingAverageCrossover(fast_period=20, slow_period=50),
        "RSI": RSIStrategy(period=14, overbought=70, oversold=30),
    }

    # Run backtests
    backtester = Backtester(
        initial_capital=INITIAL_CAPITAL,
        position_size_percent=POSITION_SIZE,
        transaction_cost_percent=0.001,
    )

    all_reports = {}

    for strategy_name, strategy in strategies.items():
        print(f"\n📊 Backtesting {strategy_name}...")
        report = backtester.run(df, strategy)
        all_reports[strategy_name] = report

        backtester.print_report(report)

        # Send notification
        if notifier:
            notifier.notify_backtest_summary(
                total_trades=report["total_trades"],
                wins=report["winning_trades"],
                losses=report["losing_trades"],
                net_pnl=report["total_pnl"],
                win_rate=report["win_rate"],
            )

    # Generate comparison
    print("\n" + "=" * 60)
    print("STRATEGY COMPARISON")
    print("=" * 60)

    comparison_data = []
    for strategy_name, report in all_reports.items():
        comparison_data.append({
            "Strategy": strategy_name,
            "Total Return %": report["total_returns_percent"],
            "Total P&L": report["total_pnl"],
            "Win Rate %": report["win_rate"],
            "Profit Factor": report["profit_factor"],
            "Sharpe Ratio": report["sharpe_ratio"],
            "Total Trades": report["total_trades"],
        })

    comparison_df = pd.DataFrame(comparison_data)
    print(comparison_df.to_string(index=False))

    # Find best strategy
    best_strategy = comparison_df.loc[
        comparison_df["Total Return %"].idxmax()
    ]
    print(f"\n✓ Best performing strategy: {best_strategy['Strategy']}")
    print(f"  Return: {best_strategy['Total Return %']:.2f}%")

    return all_reports


def generate_sample_data(start_date_str, end_date_str):
    """
    Generate sample OHLC data for demonstration
    Replace this with actual Zerodha API call in production
    """
    start_date = pd.to_datetime(start_date_str)
    end_date = pd.to_datetime(end_date_str)

    # Create date range
    dates = pd.date_range(start=start_date, end=end_date, freq="15min")

    # Generate realistic OHLC data with trend
    close_prices = [75000]  # Starting NIFTY price
    for i in range(1, len(dates)):
        # Random walk with slight uptrend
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

    # Add some variation
    df["high"] = df["close"] + (df["close"] * 0.002)
    df["low"] = df["close"] - (df["close"] * 0.002)
    df["open"] = df["close"].shift(1).fillna(df["close"])

    return df


if __name__ == "__main__":
    try:
        main()
        print("\n✓ Backtest completed successfully!")
    except KeyboardInterrupt:
        print("\n⚠ Backtest interrupted by user")
    except Exception as e:
        print(f"\n❌ Error during backtest: {e}")
        import traceback
        traceback.print_exc()
