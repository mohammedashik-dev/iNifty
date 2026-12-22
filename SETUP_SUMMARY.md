# NIFTY50 Strategy Tester - Setup Summary

## 🎯 What You Now Have

A complete Python framework for backtesting and live trading strategies on NIFTY50 with real-time data from Zerodha and Discord notifications.

## 📁 Project Structure

```
iNifty/
├── config.py              # ⚙️  Configuration settings
├── data_fetcher.py        # 📊 Zerodha API integration
├── strategies.py          # 📈 Trading strategies (MA, RSI, Custom)
├── backtester.py          # 🧪 Backtesting engine
├── notifier.py            # 🔔 Discord notifications
├── live_trader.py         # 💱 Live trading engine (paper + real)
├── main.py                # 🚀 Backtest entry point
├── examples.py            # 📚 Usage examples
├── test_setup.py          # ✓ Setup verification
├── requirements.txt       # 📦 Python dependencies
├── .env.example          # 🔑 Credentials template
├── .gitignore            # 🚫 Git ignore file
├── README.md             # 📖 Full documentation
├── QUICKSTART.md         # ⚡ Quick setup guide
└── SETUP_SUMMARY.md      # This file
```

## 🚀 Quick Start (3 Steps)

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Configure Credentials
```bash
cp .env.example .env
# Edit .env with your Zerodha and Discord credentials
```

### Step 3: Run First Backtest
```bash
python main.py
```

## 🛠️ Core Components

### 1. **config.py** - Configuration Hub
- Zerodha API credentials
- Discord webhook URL
- Strategy parameters
- Backtest period settings
- Position sizing

### 2. **data_fetcher.py** - Data Integration
- **DataFetcher**: Connects to Zerodha KiteConnect API
- **DataCleaner**: Cleans and prepares OHLC data
- Methods:
  - `fetch_historical_data()` - Get historical candles
  - `get_live_quote()` - Get real-time price
  - `get_multiple_quotes()` - Batch quote fetching

### 3. **strategies.py** - Trading Strategies

#### MovingAverageCrossover
```python
strategy = MovingAverageCrossover(fast_period=20, slow_period=50)
# Buy: fast MA crosses above slow MA
# Sell: fast MA crosses below slow MA
```

#### RSIStrategy
```python
strategy = RSIStrategy(period=14, overbought=70, oversold=30)
# Buy: RSI crosses above oversold (30)
# Sell: RSI crosses below overbought (70)
```

#### CombinedStrategy (Consensus Voting)
```python
strategies = [MovingAverageCrossover(), RSIStrategy()]
combined = CombinedStrategy(strategies, consensus_threshold=2)
# Requires 2+ strategies to agree on signal
```

### 4. **backtester.py** - Simulation Engine
- **Trade**: Represents a single trade with entry/exit
- **Portfolio**: Manages cash and positions
- **Backtester**: Runs strategy simulation

Key metrics:
- Win Rate %
- Profit Factor
- Sharpe Ratio
- P&L (Profit/Loss)
- Drawdown analysis

### 5. **notifier.py** - Discord Integration
Sends formatted embed messages for:
- 📊 Trade signals (Buy/Sell)
- 💰 Trade execution (Open/Close)
- 📈 Backtest summaries
- ⚠️ Alerts and errors

### 6. **live_trader.py** - Real Trading (Future)
- **PaperTrader**: Simulates trades (safe)
- **LiveTrader**: Real order execution (⚠️ use with caution)

### 7. **main.py** - Backtest Runner
Entry point that:
1. Fetches historical data
2. Runs multiple strategies
3. Generates performance reports
4. Sends Discord notifications
5. Compares strategy performance

## 📊 Backtest Report Example

```
============================================================
BACKTEST REPORT - MA Crossover
============================================================
Initial Capital: ₹100,000.00
Final Capital: ₹125,500.00
Total P&L: ₹25,500.00
Total Return: 25.50%

Total Trades: 42
Winning Trades: 28
Losing Trades: 14
Win Rate: 66.67%
Avg Win: ₹1,250.00
Avg Loss: -₹500.00
Profit Factor: 2.50
Sharpe Ratio: 1.85
============================================================
```

## 🔧 Verification

Run the setup verification script:
```bash
python test_setup.py
```

This checks:
- ✓ All Python packages installed
- ✓ Credentials configured
- ✓ Project structure complete
- ✓ Zerodha connection working
- ✓ Discord webhook working
- ✓ Strategies initialized

## 📚 Usage Examples

### Run Examples
```bash
python examples.py
```

Demonstrates:
1. Single strategy backtest
2. Multiple strategy comparison
3. Combined strategy (consensus)
4. Position sizing impact
5. Discord notifications
6. Parameter optimization
7. Custom strategy creation
8. Trade analysis

### Create Custom Strategy

```python
from strategies import Strategy

class YourStrategy(Strategy):
    def __init__(self):
        super().__init__("Your Strategy Name")
    
    def generate_signals(self, df):
        df = df.copy()
        df["signal"] = 0
        
        # Your logic here
        # df.loc[buy_condition, "signal"] = 1
        # df.loc[sell_condition, "signal"] = -1
        
        self.signals = df[df["signal"] != 0].copy()
        return df
```

### Run Backtest Programmatically

```python
from strategies import MovingAverageCrossover
from backtester import Backtester
from data_fetcher import DataFetcher, DataCleaner

# Fetch data
fetcher = DataFetcher()
df = fetcher.fetch_nifty_index_data("2024-01-01", "2024-12-31", "15minute")
df = DataCleaner.clean_ohlc_data(df)

# Run backtest
strategy = MovingAverageCrossover(20, 50)
backtester = Backtester(initial_capital=100000)
report = backtester.run(df, strategy)

# Print results
backtester.print_report(report)
```

## 🔑 Zerodha Setup

### Get API Key
1. Visit https://developers.kite.trade
2. Sign in with Zerodha account
3. Create App → Choose "Collect key from browser"
4. Copy API Key

### Get Access Token
1. Visit https://kite.zerodha.com
2. Open Browser Console (F12)
3. Run: `console.log(localStorage.getItem('access_token'))`
4. Copy the token

### NIFTY50 Token
- Instrument Token: `256265099`
- Exchange: `NSE`

## 🔔 Discord Setup

### Create Webhook
1. Server Settings → Integrations → Webhooks
2. New Webhook
3. Name: "NIFTY Strategy Alerts"
4. Copy webhook URL

### Webhook Message Format
```json
{
  "embeds": [{
    "title": "📊 BUY Signal - MA Crossover",
    "description": "NIFTY50 is at ₹22,500.00",
    "color": 65280,
    "fields": [...]
  }]
}
```

## 📈 Next Steps

### Phase 1: Testing (Current)
- ✅ Run backtests on historical data
- ✅ Compare strategy performance
- ✅ Optimize parameters
- ✅ Verify Discord integration

### Phase 2: Paper Trading
```python
from live_trader import PaperTrader
from strategies import MovingAverageCrossover

strategy = MovingAverageCrossover()
trader = PaperTrader(strategy)
trader.run(interval_seconds=300)  # Check every 5 min
```

### Phase 3: Live Trading (Advanced)
```python
from live_trader import LiveTrader

strategy = MovingAverageCrossover()
trader = LiveTrader(strategy, paper_trading=False)
# ⚠️ Real money at risk - verify thoroughly first!
```

## 🎯 Configuration Examples

### Conservative Strategy
```python
# .env
INITIAL_CAPITAL=50000
POSITION_SIZE=0.01      # 1% per trade

# config.py
"ma_crossover": {
    "fast_period": 30,
    "slow_period": 100,
}
```

### Aggressive Strategy
```python
# .env
INITIAL_CAPITAL=500000
POSITION_SIZE=0.10      # 10% per trade

# config.py
"ma_crossover": {
    "fast_period": 10,
    "slow_period": 30,
}
```

### Balanced Strategy (Recommended)
```python
# .env
INITIAL_CAPITAL=100000
POSITION_SIZE=0.02      # 2% per trade (default)

# config.py
"ma_crossover": {
    "fast_period": 20,
    "slow_period": 50,
}
"rsi": {
    "period": 14,
    "overbought": 70,
    "oversold": 30,
}
```

## 🐛 Troubleshooting

| Problem | Solution |
|---------|----------|
| "No module named 'kiteconnect'" | Run `pip install -r requirements.txt` |
| "Discord webhook URL not configured" | Add to `.env` and copy from Discord |
| "KiteConnect not initialized" | Verify API key and access token are correct |
| No signals generated | Check strategy parameters and data quality |
| Connection timeout | Verify market hours (9:15 AM - 3:30 PM IST) |

## 📊 Key Metrics Explained

- **Win Rate**: % of profitable trades
- **Profit Factor**: Total wins ÷ Total losses (>1.5 is good)
- **Sharpe Ratio**: Risk-adjusted returns (>1.0 is good)
- **Drawdown**: Maximum peak-to-trough decline
- **Return**: % gain/loss on initial capital

## 🔐 Security Notes

1. Never commit `.env` file to Git
2. Use `.env.local` for local secrets
3. Rotate API tokens regularly
4. Use read-only API keys if available
5. Test on paper trading first
6. Start with small position sizes
7. Monitor Discord notifications regularly

## 📞 Support

1. Check error messages in console
2. Run `python test_setup.py` to verify setup
3. Review backtest parameters
4. Check Zerodha API status: https://status.zerodha.com
5. Test Discord webhook manually

## 🎓 Learning Resources

- [Zerodha KiteConnect Docs](https://kite.zerodha.com/docs/connect/python/)
- [Moving Average Strategy](https://www.investopedia.com/terms/m/moving-average-convergence-divergence-macd.asp)
- [RSI Indicator](https://www.investopedia.com/terms/r/rsi.asp)
- [Backtesting Best Practices](https://www.investopedia.com/terms/b/backtesting.asp)

---

**You're all set! 🚀 Run `python main.py` to start backtesting.**

For detailed documentation, see [README.md](README.md)
For quick setup, see [QUICKSTART.md](QUICKSTART.md)
For examples, run `python examples.py`
