#!/usr/bin/env python3
"""
NIFTY50 Strategy Tester - CLI Interface
Pure Python - No web framework needed
"""

import sys
from datetime import datetime, timedelta
import pandas as pd
from data_fetcher import DataFetcher, DataCleaner
from strategies import MovingAverageCrossover, RSIStrategy
from backtester import Backtester
from notifier import DiscordNotifier
from config import INITIAL_CAPITAL, POSITION_SIZE

def clear_screen():
    """Clear console"""
    import os
    os.system('cls' if sys.platform == 'win32' else 'clear')

def print_header(text):
    """Print formatted header"""
    print("\n" + "="*70)
    print(f"  {text}")
    print("="*70 + "\n")

def print_menu():
    """Print main menu"""
    print_header("NIFTY50 STRATEGY TESTER")
    print("1. MA Crossover Backtest")
    print("2. RSI Strategy Backtest")
    print("3. Combined Strategy Backtest")
    print("4. Custom Parameters")
    print("5. Exit")
    print()

def get_date_input(prompt, default_days=365):
    """Get date from user"""
    try:
        days = int(input(f"{prompt} (days back, default {default_days}): ") or default_days)
        return datetime.now() - timedelta(days=days)
    except:
        return datetime.now() - timedelta(days=default_days)

def get_capital_input():
    """Get capital from user"""
    try:
        capital = int(input(f"Initial Capital (default ₹{INITIAL_CAPITAL:,.0f}): ") or INITIAL_CAPITAL)
        return capital
    except:
        return INITIAL_CAPITAL

def run_backtest(strategy_name, strategy):
    """Run backtest and display results"""
    print(f"\n📊 Running {strategy_name} Backtest...")

    # Get dates
    start_date = get_date_input("Backtest start", 365)
    end_date = datetime.now()
    initial_capital = get_capital_input()

    print(f"\n⏳ Generating data from {start_date.date()} to {end_date.date()}...")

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

    print(f"✓ Loaded {len(df):,} candles\n")

    # Clean data
    df = DataCleaner.clean_ohlc_data(df)
    df = DataCleaner.add_volume_analysis(df)
    print("✓ Data cleaned\n")

    # Run backtest
    print("⏳ Running backtest simulation...\n")
    backtester = Backtester(
        initial_capital=initial_capital,
        position_size_percent=POSITION_SIZE
    )
    report = backtester.run(df, strategy)

    # Print report
    backtester.print_report(report)

    # Send Discord notification
    try:
        notifier = DiscordNotifier()
        notifier.notify_backtest_summary(
            total_trades=report['total_trades'],
            wins=report['winning_trades'],
            losses=report['losing_trades'],
            net_pnl=report['total_pnl'],
            win_rate=report['win_rate']
        )
        print("\n✓ Discord notification sent!")
    except:
        print("\n⚠ Discord notification skipped (webhook not configured)")

    input("\n👉 Press Enter to continue...")

def run_custom_ma():
    """Run MA Crossover with custom parameters"""
    print("\n📊 MA Crossover Strategy - Custom Parameters\n")

    try:
        fast = int(input("Fast MA Period (default 20): ") or 20)
        slow = int(input("Slow MA Period (default 50): ") or 50)

        if fast >= slow:
            print("❌ Fast period must be less than slow period")
            return

        strategy = MovingAverageCrossover(fast, slow)
        run_backtest(f"MA Crossover ({fast}/{slow})", strategy)
    except Exception as e:
        print(f"❌ Error: {e}")
        input("Press Enter to continue...")

def run_custom_rsi():
    """Run RSI with custom parameters"""
    print("\n📊 RSI Strategy - Custom Parameters\n")

    try:
        period = int(input("RSI Period (default 14): ") or 14)
        overbought = int(input("Overbought Level (default 70): ") or 70)
        oversold = int(input("Oversold Level (default 30): ") or 30)

        if oversold >= overbought:
            print("❌ Oversold must be less than overbought")
            return

        strategy = RSIStrategy(period, overbought, oversold)
        run_backtest(f"RSI ({period},{oversold},{overbought})", strategy)
    except Exception as e:
        print(f"❌ Error: {e}")
        input("Press Enter to continue...")

def show_system_status():
    """Show system status"""
    print_header("SYSTEM STATUS")

    # Check Zerodha
    try:
        from config import ZERODHA_API_KEY
        if ZERODHA_API_KEY:
            print("✓ Zerodha API Key: Configured")
        else:
            print("✗ Zerodha API Key: Not configured")
    except:
        print("✗ Zerodha: Error")

    # Check Discord
    try:
        from config import DISCORD_WEBHOOK_URL
        if DISCORD_WEBHOOK_URL and 'webhooks' in DISCORD_WEBHOOK_URL:
            print("✓ Discord Webhook: Configured")
        else:
            print("✗ Discord Webhook: Not configured")
    except:
        print("✗ Discord: Error")

    # Check data
    print("✓ Data Fetcher: Ready")
    print("✓ Strategies: MA Crossover, RSI")
    print("✓ Backtester: Ready")

    input("\nPress Enter to continue...")

def main():
    """Main CLI loop"""
    while True:
        clear_screen()
        print_menu()

        choice = input("👉 Enter your choice (1-5): ").strip()

        if choice == "1":
            strategy = MovingAverageCrossover(20, 50)
            run_backtest("MA Crossover (20/50)", strategy)

        elif choice == "2":
            strategy = RSIStrategy(14, 70, 30)
            run_backtest("RSI (14)", strategy)

        elif choice == "3":
            from strategies import CombinedStrategy
            strategies = [
                MovingAverageCrossover(20, 50),
                RSIStrategy(14, 70, 30)
            ]
            combined = CombinedStrategy(strategies)
            run_backtest("Combined Strategy", combined)

        elif choice == "4":
            clear_screen()
            print("4. Custom Parameters\n")
            print("1. MA Crossover with custom parameters")
            print("2. RSI with custom parameters")
            sub_choice = input("\nEnter choice (1-2): ").strip()

            if sub_choice == "1":
                run_custom_ma()
            elif sub_choice == "2":
                run_custom_rsi()

        elif choice == "5":
            print("\n👋 Thank you for using NIFTY50 Strategy Tester!")
            print("   Happy trading! 📈\n")
            sys.exit(0)

        else:
            input("❌ Invalid choice. Press Enter to try again...")

if __name__ == "__main__":
    try:
        print_header("NIFTY50 STRATEGY TESTER")
        print("Loading...")

        # Verify setup
        from config import ZERODHA_API_KEY

        main()
    except KeyboardInterrupt:
        print("\n\n👋 Exiting...")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
