import pandas as pd
import numpy as np
from typing import List, Dict
from datetime import datetime


class Trade:
    """Represents a single trade"""

    def __init__(self, entry_date, entry_price, side, quantity):
        self.entry_date = entry_date
        self.entry_price = entry_price
        self.side = side  # 'BUY' or 'SELL'
        self.quantity = quantity
        self.exit_date = None
        self.exit_price = None
        self.pnl = 0
        self.pnl_percent = 0

    def close(self, exit_date, exit_price):
        """Close the trade"""
        self.exit_date = exit_date
        self.exit_price = exit_price

        if self.side == "BUY":
            self.pnl = (exit_price - self.entry_price) * self.quantity
        else:  # SELL
            self.pnl = (self.entry_price - exit_price) * self.quantity

        self.pnl_percent = (self.pnl / (self.entry_price * self.quantity)) * 100

    def is_open(self):
        """Check if trade is still open"""
        return self.exit_date is None

    def __repr__(self):
        status = "OPEN" if self.is_open() else "CLOSED"
        return f"Trade({self.side} {self.quantity} @ ₹{self.entry_price:.2f} [{status}])"


class Portfolio:
    """Manages portfolio state during backtesting"""

    def __init__(self, initial_capital):
        self.initial_capital = initial_capital
        self.cash = initial_capital
        self.positions = {}  # {strategy_name: Trade}
        self.closed_trades = []
        self.equity_curve = []

    def add_cash(self, amount):
        """Add or remove cash"""
        self.cash += amount

    def get_total_value(self, current_price):
        """Get total portfolio value including open positions"""
        open_position_value = 0
        for trade in self.positions.values():
            if trade.side == "BUY":
                open_position_value += trade.quantity * current_price
            else:  # SELL
                open_position_value += trade.quantity * trade.entry_price

        return self.cash + open_position_value

    def get_pnl(self):
        """Get total realized + unrealized P&L"""
        realized_pnl = sum(t.pnl for t in self.closed_trades)
        unrealized_pnl = sum(t.pnl for t in self.positions.values())
        return realized_pnl + unrealized_pnl

    def get_returns_percent(self):
        """Get total returns percentage"""
        total_pnl = self.get_pnl()
        return (total_pnl / self.initial_capital) * 100


class Backtester:
    """Backtesting engine for trading strategies"""

    def __init__(
        self,
        initial_capital=100000,
        position_size_percent=0.02,
        transaction_cost_percent=0.001,
    ):
        self.initial_capital = initial_capital
        self.position_size_percent = position_size_percent
        self.transaction_cost_percent = transaction_cost_percent
        self.portfolio = Portfolio(initial_capital)

    def _calculate_position_size(self, current_price):
        """Calculate position size based on percentage of portfolio"""
        available_capital = self.portfolio.cash
        position_value = available_capital * self.position_size_percent
        quantity = int(position_value / current_price)
        return max(1, quantity)  # Minimum 1 unit

    def _apply_transaction_cost(self, amount):
        """Apply transaction costs"""
        return amount * (1 + self.transaction_cost_percent)

    def run(self, df, strategy):
        """
        Run backtest on a strategy
        df: DataFrame with OHLC data and signals
        strategy: Strategy object
        """
        df = df.copy()
        df = strategy.generate_signals(df)

        self.portfolio = Portfolio(self.initial_capital)
        equity_history = []

        for i, (idx, row) in enumerate(df.iterrows()):
            current_price = row["close"]
            signal = row["signal"]
            current_time = row["date"]

            # Update equity
            equity = self.portfolio.get_total_value(current_price)
            equity_history.append(
                {
                    "date": current_time,
                    "equity": equity,
                    "cash": self.portfolio.cash,
                    "returns_percent": self.portfolio.get_returns_percent(),
                }
            )

            # Process signals
            if signal == 1 and "long" not in self.portfolio.positions:
                # BUY signal
                quantity = self._calculate_position_size(current_price)
                cost = self._apply_transaction_cost(quantity * current_price)

                if cost <= self.portfolio.cash:
                    trade = Trade(current_time, current_price, "BUY", quantity)
                    self.portfolio.positions["long"] = trade
                    self.portfolio.cash -= cost

            elif signal == -1 and "long" in self.portfolio.positions:
                # SELL signal - close long position
                trade = self.portfolio.positions["long"]
                revenue = self._apply_transaction_cost(
                    trade.quantity * current_price
                )
                trade.close(current_time, current_price)
                self.portfolio.closed_trades.append(trade)
                del self.portfolio.positions["long"]
                self.portfolio.cash += revenue

        # Close any remaining open positions at the end
        last_price = df.iloc[-1]["close"]
        for trade in list(self.portfolio.positions.values()):
            revenue = self._apply_transaction_cost(
                trade.quantity * last_price
            )
            trade.close(df.iloc[-1]["date"], last_price)
            self.portfolio.closed_trades.append(trade)
            self.portfolio.cash += revenue

        return self._generate_report(equity_history, strategy.name)

    def _generate_report(self, equity_history, strategy_name):
        """Generate backtest report"""
        equity_df = pd.DataFrame(equity_history)

        total_trades = len(self.portfolio.closed_trades)
        winning_trades = [t for t in self.portfolio.closed_trades if t.pnl > 0]
        losing_trades = [t for t in self.portfolio.closed_trades if t.pnl < 0]

        wins = len(winning_trades)
        losses = len(losing_trades)
        win_rate = (wins / total_trades * 100) if total_trades > 0 else 0

        total_pnl = sum(t.pnl for t in self.portfolio.closed_trades)
        avg_win = sum(t.pnl for t in winning_trades) / wins if wins > 0 else 0
        avg_loss = sum(t.pnl for t in losing_trades) / losses if losses > 0 else 0
        profit_factor = (
            abs(sum(t.pnl for t in winning_trades))
            / abs(sum(t.pnl for t in losing_trades))
            if losing_trades
            else 0
        )

        # Calculate Sharpe ratio (simplified)
        returns = equity_df["returns_percent"].pct_change().dropna()
        sharpe_ratio = returns.mean() / returns.std() * np.sqrt(252) if len(returns) > 0 else 0

        report = {
            "strategy_name": strategy_name,
            "initial_capital": self.initial_capital,
            "final_capital": self.portfolio.cash,
            "total_pnl": total_pnl,
            "total_returns_percent": self.portfolio.get_returns_percent(),
            "total_trades": total_trades,
            "winning_trades": wins,
            "losing_trades": losses,
            "win_rate": win_rate,
            "avg_win": avg_win,
            "avg_loss": avg_loss,
            "profit_factor": profit_factor,
            "sharpe_ratio": sharpe_ratio,
            "equity_curve": equity_df,
            "trades": self.portfolio.closed_trades,
        }

        return report

    def print_report(self, report):
        """Print formatted backtest report"""
        print("\n" + "=" * 60)
        print(f"BACKTEST REPORT - {report['strategy_name']}")
        print("=" * 60)
        print(f"Initial Capital: ₹{report['initial_capital']:,.2f}")
        print(f"Final Capital: ₹{report['final_capital']:,.2f}")
        print(f"Total P&L: ₹{report['total_pnl']:,.2f}")
        print(f"Total Return: {report['total_returns_percent']:.2f}%")
        print()
        print(f"Total Trades: {report['total_trades']}")
        print(f"Winning Trades: {report['winning_trades']}")
        print(f"Losing Trades: {report['losing_trades']}")
        print(f"Win Rate: {report['win_rate']:.2f}%")
        print(f"Avg Win: ₹{report['avg_win']:,.2f}")
        print(f"Avg Loss: ₹{report['avg_loss']:,.2f}")
        print(f"Profit Factor: {report['profit_factor']:.2f}")
        print(f"Sharpe Ratio: {report['sharpe_ratio']:.2f}")
        print("=" * 60)
