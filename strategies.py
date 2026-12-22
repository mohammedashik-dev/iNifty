import pandas as pd
import numpy as np
from abc import ABC, abstractmethod


class Strategy(ABC):
    """Base strategy class"""

    def __init__(self, name):
        self.name = name
        self.signals = []

    @abstractmethod
    def generate_signals(self, df):
        """Generate buy/sell signals. Return df with 'signal' column (1=buy, -1=sell, 0=hold)"""
        pass

    def get_last_signal(self):
        """Get the most recent signal"""
        return self.signals[-1] if self.signals else None


class MovingAverageCrossover(Strategy):
    """Moving Average Crossover Strategy"""

    def __init__(self, fast_period=20, slow_period=50):
        super().__init__("MA Crossover")
        self.fast_period = fast_period
        self.slow_period = slow_period

    def generate_signals(self, df):
        """
        Generate signals based on MA crossover
        Buy when fast MA crosses above slow MA
        Sell when fast MA crosses below slow MA
        """
        df = df.copy()

        # Calculate moving averages
        df["fast_ma"] = df["close"].rolling(window=self.fast_period).mean()
        df["slow_ma"] = df["close"].rolling(window=self.slow_period).mean()

        # Initialize signal column
        df["signal"] = 0

        # Generate signals
        df["ma_diff"] = df["fast_ma"] - df["slow_ma"]
        df["ma_diff_prev"] = df["ma_diff"].shift(1)

        # Buy signal: fast MA crosses above slow MA
        buy_condition = (df["ma_diff"] > 0) & (df["ma_diff_prev"] <= 0)
        # Sell signal: fast MA crosses below slow MA
        sell_condition = (df["ma_diff"] < 0) & (df["ma_diff_prev"] >= 0)

        df.loc[buy_condition, "signal"] = 1
        df.loc[sell_condition, "signal"] = -1

        # Store signals
        self.signals = df[df["signal"] != 0].copy()

        return df

    def get_indicators(self, df, idx):
        """Get indicator values at a specific index"""
        return {
            "Fast MA": df.loc[idx, "fast_ma"],
            "Slow MA": df.loc[idx, "slow_ma"],
            "Price": df.loc[idx, "close"],
        }


class RSIStrategy(Strategy):
    """RSI (Relative Strength Index) Strategy"""

    def __init__(self, period=14, overbought=70, oversold=30):
        super().__init__("RSI Strategy")
        self.period = period
        self.overbought = overbought
        self.oversold = oversold

    def _calculate_rsi(self, df, period=14):
        """Calculate RSI"""
        df = df.copy()
        delta = df["close"].diff()

        # Separate gains and losses
        gains = delta.where(delta > 0, 0)
        losses = -delta.where(delta < 0, 0)

        # Calculate average gains and losses
        avg_gain = gains.rolling(window=period, min_periods=1).mean()
        avg_loss = losses.rolling(window=period, min_periods=1).mean()

        # Avoid division by zero
        avg_loss = avg_loss.replace(0, 0.0001)

        # Calculate RS and RSI
        rs = avg_gain / avg_loss
        rsi = 100 - (100 / (1 + rs))

        # Fill NaN values
        rsi = rsi.fillna(50)  # Default to neutral RSI if NaN

        return rsi

    def generate_signals(self, df):
        """
        Generate signals based on RSI
        Buy when RSI crosses above oversold level
        Sell when RSI crosses below overbought level
        """
        df = df.copy()

        # Calculate RSI
        df["rsi"] = self._calculate_rsi(df, self.period)

        # Initialize signal column
        df["signal"] = 0

        # Get previous RSI values
        df["rsi_prev"] = df["rsi"].shift(1)

        # Buy signal: RSI crosses above oversold (or is in oversold territory and starts rising)
        buy_condition = (
            ((df["rsi"] > self.oversold) & (df["rsi_prev"] <= self.oversold)) |  # Crossover
            ((df["rsi"] <= self.oversold) & (df["rsi"] > df["rsi_prev"]))  # Rising in oversold
        )

        # Sell signal: RSI crosses below overbought (or is in overbought territory and starts falling)
        sell_condition = (
            ((df["rsi"] < self.overbought) & (df["rsi_prev"] >= self.overbought)) |  # Crossover
            ((df["rsi"] >= self.overbought) & (df["rsi"] < df["rsi_prev"]))  # Falling in overbought
        )

        df.loc[buy_condition, "signal"] = 1
        df.loc[sell_condition, "signal"] = -1

        # Store signals
        self.signals = df[df["signal"] != 0].copy()

        return df

    def get_indicators(self, df, idx):
        """Get indicator values at a specific index"""
        return {
            "RSI": df.loc[idx, "rsi"],
            "Overbought": self.overbought,
            "Oversold": self.oversold,
            "Price": df.loc[idx, "close"],
        }


class CombinedStrategy(Strategy):
    """Combine multiple strategies with consensus"""

    def __init__(self, strategies, consensus_threshold=1):
        super().__init__("Combined Strategy")
        self.strategies = strategies
        self.consensus_threshold = consensus_threshold  # Number of strategies needed to agree

    def generate_signals(self, df):
        """Generate signals when multiple strategies agree"""
        df = df.copy()
        df["signal"] = 0

        # Generate signals for each strategy
        strategy_signals = {}
        for strategy in self.strategies:
            result = strategy.generate_signals(df)
            strategy_signals[strategy.name] = result["signal"]

        # Combine signals
        for i in range(len(df)):
            buy_votes = sum(
                1 for sig in strategy_signals.values() if sig.iloc[i] == 1
            )
            sell_votes = sum(
                1 for sig in strategy_signals.values() if sig.iloc[i] == -1
            )

            if buy_votes >= self.consensus_threshold and buy_votes > sell_votes:
                df.loc[i, "signal"] = 1
            elif sell_votes >= self.consensus_threshold and sell_votes > buy_votes:
                df.loc[i, "signal"] = -1

        self.signals = df[df["signal"] != 0].copy()
        return df


def create_strategy(strategy_name, **kwargs):
    """Factory function to create strategies"""
    strategies = {
        "ma_crossover": MovingAverageCrossover,
        "rsi": RSIStrategy,
        "combined": CombinedStrategy,
    }

    if strategy_name not in strategies:
        raise ValueError(f"Unknown strategy: {strategy_name}")

    return strategies[strategy_name](**kwargs)
