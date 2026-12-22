import os
from dotenv import load_dotenv

load_dotenv()

# Zerodha API Configuration (Optional - not required)
ZERODHA_API_KEY = os.getenv("ZERODHA_API_KEY", "")
ZERODHA_API_SECRET = os.getenv("ZERODHA_API_SECRET", "")
ZERODHA_ACCESS_TOKEN = os.getenv("ZERODHA_ACCESS_TOKEN", "")
ZERODHA_USER_ID = os.getenv("ZERODHA_USER_ID", "")

# Discord Configuration (Optional - not required)
DISCORD_WEBHOOK_URL = os.getenv("DISCORD_WEBHOOK_URL", "")

# Trading Configuration
NIFTY_SYMBOL = os.getenv("NIFTY_SYMBOL", "NIFTY50")
INITIAL_CAPITAL = float(os.getenv("INITIAL_CAPITAL", 100000))
POSITION_SIZE = float(os.getenv("POSITION_SIZE", 0.02))

# Strategy Configuration
STRATEGIES = {
    "ma_crossover": {
        "fast_period": 20,
        "slow_period": 50,
        "enabled": True,
    },
    "rsi": {
        "period": 14,
        "overbought": 70,
        "oversold": 30,
        "enabled": True,
    },
}

# Backtesting Configuration
BACKTEST_START_DATE = "2024-01-01"
BACKTEST_END_DATE = "2024-12-31"
TIMEFRAME = "15"  # in minutes
