#!/usr/bin/env python3
"""
Example usages and extensions for NIFTY50 Strategy Tester
"""

import pandas as pd
from datetime import datetime, timedelta
from strategies import (
    MovingAverageCrossover,
    RSIStrategy,
    CombinedStrategy,
    create_strategy,
)
from backtester import Backtester
from notifier import DiscordNotifier
from data_fetcher import DataFetcher, DataCleaner


# Example 1: Backtest a Single Strategy
def example_single_strategy():
    """Run a backtest on a single strategy"""
    print("Example 1: Single Strategy Backtest")
    print("-" * 40)

    # Create strategy
    strategy = MovingAverageCrossover(fast_period=10, slow_period=30)

    # Create sample data (replace with real data)
    df = generate_sample_data()

    # Run backtest
    backtester = Backtester(initial_capital=100000)
    report = backtester.run(df, strategy)

    # Print results
    backtester.print_report(report)
    return report


# Example 2: Compare Multiple Strategies
def example_multiple_strategies():
    """Compare performance of different strategies"""
    print("\nExample 2: Multiple Strategy Comparison")
    print("-" * 40)

    strategies = [
        MovingAverageCrossover(20, 50),
        MovingAverageCrossover(10, 30),
        RSIStrategy(14, 70, 30),
        RSIStrategy(14, 65, 35),
    ]

    df = generate_sample_data()
    backtester = Backtester(initial_capital=100000)

    results = []
    for strategy in strategies:
        report = backtester.run(df, strategy)
        results.append({
            "Strategy": report["strategy_name"],
            "Return %": report["total_returns_percent"],
            "Win Rate %": report["win_rate"],
            "Sharpe": report["sharpe_ratio"],
        })

    comparison = pd.DataFrame(results)
    print(comparison.to_string(index=False))
    return comparison


# Example 3: Combined Strategy with Consensus
def example_combined_strategy():
    """Use multiple strategies with consensus voting"""
    print("\nExample 3: Combined Strategy (Consensus)")
    print("-" * 40)

    strategies = [
        MovingAverageCrossover(20, 50),
        RSIStrategy(14, 70, 30),
    ]

    combined = CombinedStrategy(strategies, consensus_threshold=2)

    df = generate_sample_data()
    backtester = Backtester(initial_capital=100000)
    report = backtester.run(df, combined)

    backtester.print_report(report)
    return report


# Example 4: Different Position Sizes
def example_position_sizing():
    """Test different position sizes"""
    print("\nExample 4: Position Sizing Impact")
    print("-" * 40)

    position_sizes = [0.01, 0.02, 0.05, 0.10]
    df = generate_sample_data()

    results = []
    for pos_size in position_sizes:
        backtester = Backtester(
            initial_capital=100000,
            position_size_percent=pos_size,
        )
        strategy = MovingAverageCrossover()
        report = backtester.run(df, strategy)

        results.append({
            "Position Size %": pos_size * 100,
            "Total Return %": report["total_returns_percent"],
            "Max Trade Value": int(100000 * pos_size),
            "Sharpe": report["sharpe_ratio"],
        })

    comparison = pd.DataFrame(results)
    print(comparison.to_string(index=False))


# Example 5: Send Notifications
def example_discord_notifications():
    """Send various types of notifications"""
    print("\nExample 5: Discord Notifications")
    print("-" * 40)

    try:
        notifier = DiscordNotifier()

        # Send a trade signal notification
        notifier.notify_trade_signal(
            strategy_name="MA Crossover",
            signal_type="BUY",
            price=22500.50,
            indicators={
                "Fast MA": 22450.00,
                "Slow MA": 22400.00,
                "RSI": 55.00,
            },
        )
        print("✓ Trade signal notification sent")

        # Send trade execution notification
        notifier.notify_trade_execution(
            side="BUY",
            quantity=5,
            entry_price=22500.00,
        )
        print("✓ Trade execution notification sent")

        # Send trade closing notification
        notifier.notify_trade_execution(
            side="BUY",
            quantity=5,
            entry_price=22500.00,
            exit_price=22750.00,
            pnl=1250.00,
        )
        print("✓ Trade closing notification sent")

    except ValueError as e:
        print(f"⚠ Discord not configured: {e}")


# Example 6: Parameter Optimization
def example_parameter_optimization():
    """Find optimal parameters for a strategy"""
    print("\nExample 6: Parameter Optimization")
    print("-" * 40)

    df = generate_sample_data()
    backtester = Backtester(initial_capital=100000)

    fast_periods = [10, 15, 20]
    slow_periods = [40, 50, 60]

    best_return = -float('inf')
    best_params = None

    results = []
    for fast in fast_periods:
        for slow in slow_periods:
            if fast >= slow:  # Skip invalid combinations
                continue

            strategy = MovingAverageCrossover(fast, slow)
            report = backtester.run(df, strategy)

            if report["total_returns_percent"] > best_return:
                best_return = report["total_returns_percent"]
                best_params = (fast, slow)

            results.append({
                "Fast": fast,
                "Slow": slow,
                "Return %": report["total_returns_percent"],
                "Win Rate %": report["win_rate"],
            })

    df_results = pd.DataFrame(results)
    print(df_results.to_string(index=False))
    print(f"\n✓ Best parameters: Fast={best_params[0]}, Slow={best_params[1]}")
    print(f"  Return: {best_return:.2f}%")


# Example 7: Create a Custom Strategy
def example_custom_strategy():
    """Example of how to create a custom strategy"""
    print("\nExample 7: Custom Strategy (Template)")
    print("-" * 40)

    # Create custom strategy class
    from strategies import Strategy

    class BollingerBandsStrategy(Strategy):
        """Example custom strategy using Bollinger Bands"""

        def __init__(self, period=20, std_dev=2):
            super().__init__("Bollinger Bands")
            self.period = period
            self.std_dev = std_dev

        def generate_signals(self, df):
            df = df.copy()

            # Calculate Bollinger Bands
            df["sma"] = df["close"].rolling(window=self.period).mean()
            df["std"] = df["close"].rolling(window=self.period).std()
            df["upper_band"] = df["sma"] + (df["std"] * self.std_dev)
            df["lower_band"] = df["sma"] - (df["std"] * self.std_dev)

            # Generate signals
            df["signal"] = 0

            # Buy when price touches lower band
            df.loc[df["close"] <= df["lower_band"], "signal"] = 1
            # Sell when price touches upper band
            df.loc[df["close"] >= df["upper_band"], "signal"] = -1

            self.signals = df[df["signal"] != 0].copy()
            return df

    # Test the custom strategy
    strategy = BollingerBandsStrategy()
    df = generate_sample_data()

    backtester = Backtester()
    report = backtester.run(df, strategy)
    backtester.print_report(report)


# Example 8: Analyze Trade Statistics
def example_trade_analysis():
    """Analyze trade statistics in detail"""
    print("\nExample 8: Trade Analysis")
    print("-" * 40)

    strategy = MovingAverageCrossover()
    df = generate_sample_data()

    backtester = Backtester()
    report = backtester.run(df, strategy)

    trades = report["trades"]

    print(f"Total Trades: {len(trades)}")
    print(f"\nTrade Details:")

    for i, trade in enumerate(trades[:5], 1):  # Show first 5 trades
        print(f"\nTrade {i}:")
        print(f"  Entry:  {trade.entry_date} @ ₹{trade.entry_price:.2f}")
        print(f"  Exit:   {trade.exit_date} @ ₹{trade.exit_price:.2f}")
        print(f"  P&L:    ₹{trade.pnl:.2f} ({trade.pnl_percent:.2f}%)")


def generate_sample_data():
    """Generate sample OHLC data"""
    dates = pd.date_range("2024-01-01", periods=1000, freq="15T")
    close = 22000 + (pd.Series(range(1000)) * 2.5)

    df = pd.DataFrame({
        "date": dates,
        "open": close - 50,
        "high": close + 100,
        "low": close - 100,
        "close": close,
        "volume": 1000000,
    })
    return df


def run_all_examples():
    """Run all examples"""
    print("\n" + "=" * 60)
    print("NIFTY50 STRATEGY TESTER - EXAMPLES")
    print("=" * 60)

    try:
        example_single_strategy()
        example_multiple_strategies()
        example_combined_strategy()
        example_position_sizing()
        example_discord_notifications()
        example_parameter_optimization()
        example_custom_strategy()
        example_trade_analysis()

        print("\n" + "=" * 60)
        print("✓ All examples completed!")
        print("=" * 60)

    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    run_all_examples()
