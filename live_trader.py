#!/usr/bin/env python3
"""
Live Trading Engine for NIFTY50
This module handles real-time trading with Zerodha KiteConnect
⚠️ WARNING: Use with caution - real money is at risk
"""

import time
from datetime import datetime, timedelta
from typing import Optional
from data_fetcher import DataFetcher
from strategies import Strategy
from notifier import DiscordNotifier
from config import INITIAL_CAPITAL, POSITION_SIZE


class LiveTrade:
    """Represents a live trade with real execution"""

    def __init__(self, trade_id, side, quantity, entry_price, entry_time):
        self.trade_id = trade_id
        self.side = side
        self.quantity = quantity
        self.entry_price = entry_price
        self.entry_time = entry_time
        self.exit_price = None
        self.exit_time = None
        self.status = "OPEN"
        self.order_id = None
        self.pnl = 0


class LiveTrader:
    """Live trading engine - executes real trades"""

    def __init__(self, strategy: Strategy, paper_trading=True):
        """
        Initialize live trader

        Args:
            strategy: Strategy to use
            paper_trading: If True, simulate trades without real orders (default: True)
        """
        self.strategy = strategy
        self.paper_trading = paper_trading
        self.fetcher = DataFetcher()
        self.notifier = DiscordNotifier()
        self.portfolio_cash = INITIAL_CAPITAL
        self.open_trades = {}
        self.closed_trades = []
        self.trade_counter = 0

        if not paper_trading:
            print("⚠️  LIVE TRADING MODE - REAL MONEY AT RISK")
            print("⚠️  Please verify strategy thoroughly before using")
            response = input("Type 'CONFIRM' to proceed: ")
            if response != "CONFIRM":
                raise Exception("Live trading cancelled")

    def run(self, interval_seconds=900):
        """
        Run live trading loop

        Args:
            interval_seconds: Check for signals every N seconds (default: 15 min)
        """
        print(f"\n{'=' * 60}")
        print(f"LIVE TRADING SESSION STARTED")
        print(f"Strategy: {self.strategy.name}")
        print(f"Mode: {'PAPER TRADING' if self.paper_trading else '⚠️ LIVE TRADING'}")
        print(f"Update interval: {interval_seconds} seconds")
        print(f"{'=' * 60}\n")

        try:
            while True:
                self._trading_step()
                time.sleep(interval_seconds)
        except KeyboardInterrupt:
            print("\n\nTrading session stopped by user")
            self._close_session()

    def _trading_step(self):
        """Execute one trading step (get data, generate signals, execute trades)"""
        try:
            # Get current price data
            current_time = datetime.now()
            quote = self.fetcher.get_live_quote(256265099)  # NIFTY50

            if not quote:
                print(f"[{current_time.strftime('%H:%M:%S')}] ⚠ Failed to get quote")
                return

            current_price = quote.get('last_price', 0)
            print(f"\n[{current_time.strftime('%H:%M:%S')}] NIFTY50: ₹{current_price:.2f}")

            # TODO: Implement signal generation from recent data
            # For now, this is a skeleton

            # Check for existing positions to close
            self._check_exit_signals()

        except Exception as e:
            print(f"Error in trading step: {e}")
            self.notifier.send_message(
                title="⚠️ Error in Live Trading",
                description=str(e),
                color=0xFF0000,
            )

    def _check_exit_signals(self):
        """Check if any open positions should be closed"""
        if not self.open_trades:
            return

        # TODO: Implement exit signal logic
        pass

    def _place_order(self, side: str, quantity: int, current_price: float):
        """
        Place an order (paper or real)

        Args:
            side: 'BUY' or 'SELL'
            quantity: Number of shares
            current_price: Current market price
        """
        self.trade_counter += 1
        trade = LiveTrade(
            trade_id=self.trade_counter,
            side=side,
            quantity=quantity,
            entry_price=current_price,
            entry_time=datetime.now(),
        )

        if not self.paper_trading:
            # Execute real order through KiteConnect
            # order_id = self.fetcher.kite.place_order(...)
            # trade.order_id = order_id
            pass

        self.open_trades[self.trade_counter] = trade

        self.notifier.notify_trade_signal(
            strategy_name=self.strategy.name,
            signal_type=side,
            price=current_price,
            indicators={"Quantity": quantity},
        )

        print(f"  → Order placed: {side} {quantity} @ ₹{current_price:.2f}")

    def _close_position(self, trade_id: int, current_price: float):
        """Close an open position"""
        if trade_id not in self.open_trades:
            return

        trade = self.open_trades[trade_id]
        trade.exit_price = current_price
        trade.exit_time = datetime.now()

        if trade.side == "BUY":
            trade.pnl = (current_price - trade.entry_price) * trade.quantity
        else:
            trade.pnl = (trade.entry_price - current_price) * trade.quantity

        trade.status = "CLOSED"

        if not self.paper_trading:
            # Execute real close order through KiteConnect
            # self.fetcher.kite.place_order(...)
            pass

        self.closed_trades.append(trade)
        del self.open_trades[trade_id]

        self.notifier.notify_trade_execution(
            side=trade.side,
            quantity=trade.quantity,
            entry_price=trade.entry_price,
            exit_price=current_price,
            pnl=trade.pnl,
        )

        print(f"  → Position closed: {trade.side} {trade.quantity} @ ₹{current_price:.2f}")
        print(f"    P&L: ₹{trade.pnl:.2f}")

    def _close_session(self):
        """Close any remaining positions and end session"""
        print("\nClosing session...")

        # Close all open positions
        # TODO: Implement logic to close at market

        # Print session summary
        self._print_session_summary()

    def _print_session_summary(self):
        """Print session statistics"""
        print("\n" + "=" * 60)
        print("SESSION SUMMARY")
        print("=" * 60)

        total_trades = len(self.closed_trades)
        winning_trades = [t for t in self.closed_trades if t.pnl > 0]
        total_pnl = sum(t.pnl for t in self.closed_trades)

        print(f"Total Trades: {total_trades}")
        print(f"Winning Trades: {len(winning_trades)}")
        print(f"Total P&L: ₹{total_pnl:.2f}")

        if total_trades > 0:
            win_rate = len(winning_trades) / total_trades * 100
            print(f"Win Rate: {win_rate:.2f}%")

        print("=" * 60)


class PaperTrader(LiveTrader):
    """Paper trading mode - simulates trades without real orders"""

    def __init__(self, strategy: Strategy):
        super().__init__(strategy, paper_trading=True)
        print("✓ Paper trading mode - trades are simulated")


# Example usage
if __name__ == "__main__":
    from strategies import MovingAverageCrossover

    # Create strategy
    strategy = MovingAverageCrossover(fast_period=20, slow_period=50)

    # Initialize paper trader (safe for testing)
    trader = PaperTrader(strategy)

    # Uncomment below for live trading (use with caution!)
    # trader = LiveTrader(strategy, paper_trading=False)

    # Run trading session (press Ctrl+C to stop)
    try:
        trader.run(interval_seconds=300)  # Check every 5 minutes
    except KeyboardInterrupt:
        print("\nTrading stopped")
