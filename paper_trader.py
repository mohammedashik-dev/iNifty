#!/usr/bin/env python3
"""
NIFTY50 Live Paper Trading Engine
Real-time trading simulation with 5-min candles
Supports: MA Crossover, RSI, Combined strategies
"""

import time
from datetime import datetime, timedelta
import pandas as pd
from collections import deque
from data_fetcher import DataFetcher
from strategies import MovingAverageCrossover, RSIStrategy, CombinedStrategy
from notifier import DiscordNotifier
from config import INITIAL_CAPITAL, POSITION_SIZE

class LivePaperTrader:
    """Live paper trading with real-time data"""

    def __init__(self, strategy, strategy_name="Strategy"):
        self.strategy = strategy
        self.strategy_name = strategy_name
        self.fetcher = DataFetcher()
        self.notifier = DiscordNotifier()

        # Paper trading state
        self.portfolio_value = INITIAL_CAPITAL
        self.cash = INITIAL_CAPITAL
        self.position = None  # {'type': 'BUY'/'SELL', 'price': 0.0, 'qty': 0}
        self.trades = []

        # Data collection (5-min candles)
        self.candle_data = deque(maxlen=200)  # Keep last 200 candles
        self.last_candle_time = None
        self.current_candle = None

        # Market hours (IST): 9:15 AM - 3:30 PM
        self.market_start = None
        self.market_end = None
        self.update_market_hours()

    def update_market_hours(self):
        """Set market hours for today"""
        today = datetime.now()
        self.market_start = today.replace(hour=9, minute=15, second=0, microsecond=0)
        self.market_end = today.replace(hour=15, minute=30, second=0, microsecond=0)

    def is_market_open(self):
        """Check if market is open"""
        now = datetime.now()
        # Market closed on weekends
        if now.weekday() >= 4:  # Friday=4, Saturday=5, Sunday=6
            return False
        return self.market_start <= now <= self.market_end

    def get_nifty_price(self):
        """Get current NIFTY50 price"""
        try:
            if not self.fetcher.kite:
                return None
            quote = self.fetcher.get_live_quote(256265099)  # NIFTY50
            if quote:
                return quote.get('last_price', None)
        except:
            pass
        return None

    def create_5min_candle(self, price):
        """Create 5-minute candle"""
        now = datetime.now()

        # Round down to 5-min boundary
        minute = (now.minute // 5) * 5
        candle_time = now.replace(minute=minute, second=0, microsecond=0)

        # If this is a new candle
        if self.last_candle_time != candle_time:
            # Save previous candle
            if self.current_candle:
                self.current_candle['close'] = price
                self.candle_data.append(self.current_candle.copy())

            # Start new candle
            self.current_candle = {
                'date': candle_time,
                'open': price,
                'high': price,
                'low': price,
                'close': price,
                'volume': 0
            }
            self.last_candle_time = candle_time
            return True  # New candle

        # Update current candle
        if self.current_candle:
            self.current_candle['high'] = max(self.current_candle['high'], price)
            self.current_candle['low'] = min(self.current_candle['low'], price)
            self.current_candle['close'] = price

        return False  # Same candle

    def get_dataframe(self):
        """Get DataFrame from collected candles"""
        if len(self.candle_data) < 2:
            return None

        df = pd.DataFrame(list(self.candle_data))
        return df

    def generate_signal(self):
        """Generate signal from current data"""
        df = self.get_dataframe()

        if df is None or len(df) < 20:
            return 0  # Not enough data

        # Generate signals
        df = self.strategy.generate_signals(df)

        # Get last signal
        last_signal = df.iloc[-1]['signal']
        return int(last_signal)

    def execute_trade(self, signal, price):
        """Execute simulated trade"""

        if signal == 1 and not self.position:  # BUY
            qty = int(self.cash * POSITION_SIZE / price)
            if qty > 0:
                cost = qty * price * 1.001  # 0.1% transaction cost
                if cost <= self.cash:
                    self.position = {
                        'type': 'BUY',
                        'entry_price': price,
                        'qty': qty,
                        'entry_time': datetime.now()
                    }
                    self.cash -= cost

                    self.send_alert(
                        "BUY_SIGNAL",
                        f"🟢 BUY {qty} @ ₹{price:.2f}",
                        {
                            "Strategy": self.strategy_name,
                            "Action": "BUY",
                            "Price": f"₹{price:.2f}",
                            "Quantity": qty,
                            "Capital Used": f"₹{cost:,.2f}"
                        }
                    )

        elif signal == -1 and self.position and self.position['type'] == 'BUY':  # SELL
            entry_price = self.position['entry_price']
            qty = self.position['qty']

            pnl = (price - entry_price) * qty
            pnl_pct = (pnl / (entry_price * qty)) * 100
            revenue = qty * price * 0.999  # 0.1% transaction cost

            self.cash += revenue
            self.position = None

            trade = {
                'entry_price': entry_price,
                'exit_price': price,
                'qty': qty,
                'pnl': pnl,
                'pnl_pct': pnl_pct,
                'entry_time': datetime.now()
            }
            self.trades.append(trade)

            self.send_alert(
                "SELL_SIGNAL",
                f"🔴 SELL {qty} @ ₹{price:.2f}",
                {
                    "Strategy": self.strategy_name,
                    "Action": "SELL",
                    "Price": f"₹{price:.2f}",
                    "Quantity": qty,
                    "P&L": f"₹{pnl:,.2f}",
                    "Return %": f"{pnl_pct:.2f}%"
                }
            )

    def send_alert(self, alert_type, title, fields):
        """Send Discord webhook alert"""
        try:
            if alert_type == "BUY_SIGNAL":
                color = 0x00FF00  # Green
            elif alert_type == "SELL_SIGNAL":
                color = 0xFF0000  # Red
            else:
                color = 0x0099FF  # Blue

            embed_fields = [
                {"name": k, "value": str(v), "inline": True}
                for k, v in fields.items()
            ]

            self.notifier.send_message(
                title=f"{title} | {self.strategy_name}",
                description=f"Time: {datetime.now().strftime('%H:%M:%S')}",
                color=color,
                fields=embed_fields
            )
        except:
            pass  # Silently fail if webhook not configured

    def print_status(self, price):
        """Print current status"""
        total_value = self.cash
        if self.position:
            total_value += self.position['qty'] * price

        pnl = total_value - INITIAL_CAPITAL
        pnl_pct = (pnl / INITIAL_CAPITAL) * 100

        print(f"\n[{datetime.now().strftime('%H:%M:%S')}] NIFTY: ₹{price:.2f}")
        print(f"  Portfolio: ₹{total_value:,.2f} ({pnl_pct:+.2f}%)")
        print(f"  Cash: ₹{self.cash:,.2f}")
        print(f"  Trades: {len(self.trades)}")

        if self.position:
            unrealized = (price - self.position['entry_price']) * self.position['qty']
            print(f"  Open: {self.position['type']} {self.position['qty']} @ ₹{self.position['entry_price']:.2f} (₹{unrealized:+,.2f})")

    def run(self, check_interval=30):
        """Run live paper trading"""
        print(f"\n{'='*70}")
        print(f"🚀 LIVE PAPER TRADING - {self.strategy_name}")
        print(f"{'='*70}")
        print(f"Initial Capital: ₹{INITIAL_CAPITAL:,.0f}")
        print(f"Position Size: {POSITION_SIZE*100:.1f}%")
        print(f"Candle: 5 minutes")
        print(f"Status: Waiting for market open...")
        print(f"{'='*70}\n")

        self.update_market_hours()

        try:
            while True:
                if not self.is_market_open():
                    print("Market closed. Waiting for open...")
                    time.sleep(60)
                    self.update_market_hours()
                    continue

                # Get price
                price = self.get_nifty_price()
                if not price:
                    print("⚠ Could not fetch price. Retrying...")
                    time.sleep(10)
                    continue

                # Create candle
                new_candle = self.create_5min_candle(price)

                # Generate signal if new candle
                if new_candle and len(self.candle_data) >= 20:
                    signal = self.generate_signal()

                    if signal != 0:
                        self.execute_trade(signal, price)

                # Print status
                self.print_status(price)

                time.sleep(check_interval)

        except KeyboardInterrupt:
            self.print_session_summary()
            print("\n✓ Paper trading session ended\n")

    def print_session_summary(self):
        """Print session summary"""
        print(f"\n{'='*70}")
        print("📊 SESSION SUMMARY")
        print(f"{'='*70}")

        total_value = self.cash
        if self.position:
            # Close position at market price
            price = self.get_nifty_price() or 75000
            total_value += self.position['qty'] * price

        total_pnl = total_value - INITIAL_CAPITAL
        total_pnl_pct = (total_pnl / INITIAL_CAPITAL) * 100

        print(f"Initial Capital: ₹{INITIAL_CAPITAL:,.0f}")
        print(f"Final Value: ₹{total_value:,.0f}")
        print(f"Total P&L: ₹{total_pnl:,.0f} ({total_pnl_pct:+.2f}%)")
        print(f"\nTrades Completed: {len(self.trades)}")

        if self.trades:
            winning = sum(1 for t in self.trades if t['pnl'] > 0)
            total_win = sum(t['pnl'] for t in self.trades if t['pnl'] > 0)
            total_loss = sum(t['pnl'] for t in self.trades if t['pnl'] < 0)

            print(f"Winning Trades: {winning}/{len(self.trades)}")
            print(f"Win Rate: {(winning/len(self.trades)*100):.2f}%")
            print(f"Total Wins: ₹{total_win:,.0f}")
            print(f"Total Losses: ₹{total_loss:,.0f}")

            avg_win = total_win / winning if winning > 0 else 0
            avg_loss = total_loss / (len(self.trades) - winning) if (len(self.trades) - winning) > 0 else 0
            print(f"Avg Win: ₹{avg_win:,.0f}")
            print(f"Avg Loss: ₹{avg_loss:,.0f}")

        print(f"{'='*70}\n")

def main():
    """Main entry point"""
    print("\n📈 NIFTY50 LIVE PAPER TRADER\n")
    print("1. MA Crossover (20/50)")
    print("2. RSI Strategy (14)")
    print("3. Combined Strategy")
    print("4. Exit\n")

    choice = input("👉 Enter choice (1-3): ").strip()

    if choice == "1":
        strategy = MovingAverageCrossover(20, 50)
        trader = LivePaperTrader(strategy, "MA Crossover (20/50)")
    elif choice == "2":
        strategy = RSIStrategy(14, 70, 30)
        trader = LivePaperTrader(strategy, "RSI (14)")
    elif choice == "3":
        strategies = [
            MovingAverageCrossover(20, 50),
            RSIStrategy(14, 70, 30)
        ]
        strategy = CombinedStrategy(strategies)
        trader = LivePaperTrader(strategy, "Combined Strategy")
    else:
        print("Exiting...")
        return

    trader.run(check_interval=30)  # Check every 30 seconds

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
