# NIFTY50 Strategy Tester - Architecture

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    NIFTY50 Strategy Tester                      │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  DATA LAYER                STRATEGY LAYER      NOTIFICATION     │
│  ───────────                ──────────────      ────────────    │
│                                                                  │
│  ┌─────────────┐           ┌──────────────┐    ┌────────────┐  │
│  │ Zerodha API │           │ MA Crossover │    │  Discord   │  │
│  │  KiteConn   │──────────▶│  Strategy    │───▶│  Webhook   │  │
│  │             │           │              │    │            │  │
│  └─────────────┘           └──────────────┘    └────────────┘  │
│       │                            │                              │
│       │                    ┌──────────────┐                      │
│       │                    │ RSI Strategy │                      │
│       │                    │              │                      │
│       │                    └──────────────┘                      │
│       │                            │                              │
│       ▼                            ▼                              │
│  ┌─────────────┐           ┌──────────────┐                     │
│  │Data Fetcher │           │  Combined    │                     │
│  │             │           │  Strategy    │                     │
│  │ • OHLC Data │           │  (Consensus) │                     │
│  │ • Quotes    │           │              │                     │
│  │ • Volume    │           └──────────────┘                     │
│  └─────────────┘                   │                             │
│       │                            │                              │
│       │                            ▼                              │
│  ┌─────────────┐           ┌──────────────┐    ┌────────────┐  │
│  │Data Cleaner │           │  Backtester  │───▶│  Reports   │  │
│  │             │───────────▶│              │    │ • Metrics  │  │
│  │ • Normalize │           │ • Simulation │    │ • Trades   │  │
│  │ • Fill gaps │           │ • P&L Track  │    │ • Equity   │  │
│  └─────────────┘           └──────────────┘    └────────────┘  │
│                                    │                              │
│                                    ▼                              │
│                            ┌──────────────┐                      │
│                            │ Live Trader  │                      │
│                            │              │                      │
│                            │ • Paper Mode │                      │
│                            │ • Live Mode  │                      │
│                            └──────────────┘                      │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

## 📊 Data Flow

### Backtesting Flow
```
START
  ↓
Load Config (.env, config.py)
  ↓
Fetch Historical Data (DataFetcher)
  ↓
Clean Data (DataCleaner)
  ↓
Initialize Strategies
  ├─ MA Crossover
  ├─ RSI Strategy
  └─ Combined
  ↓
Run Backtest (Backtester)
  ├─ For each candle:
  │  ├─ Generate signals
  │  ├─ Execute trades
  │  └─ Track P&L
  ↓
Generate Reports
  ├─ Statistics
  ├─ Equity curve
  └─ Trade list
  ↓
Send Discord Notification (Notifier)
  ↓
Display Results
  ↓
END
```

### Live Trading Flow
```
START
  ↓
Load Config & Connect to Zerodha
  ↓
Initialize Strategy & Notifier
  ↓
Main Loop (every N seconds)
  ├─ Get Live Quote
  ├─ Fetch Recent Candles
  ├─ Generate Signals
  ├─ Check Open Positions
  ├─ Execute New Trades
  ├─ Update Position Status
  └─ Send Notifications
  ↓
On Signal:
  ├─ Paper Mode: Simulate
  └─ Live Mode: Place Real Order
  ↓
On Stop Signal:
  ├─ Record P&L
  └─ Send Alert
  ↓
END (Ctrl+C or Manual)
```

## 🔄 Component Interactions

### 1. Config ↔ All Modules
```python
# config.py provides settings to all modules
from config import ZERODHA_API_KEY, DISCORD_WEBHOOK_URL, STRATEGIES

# Used by:
# - data_fetcher.py
# - strategies.py
# - notifier.py
# - backtester.py
```

### 2. DataFetcher ↔ Strategies
```python
# DataFetcher provides data to Strategies
df = fetcher.fetch_historical_data(...)
df = strategy.generate_signals(df)
```

### 3. Backtester ↔ Strategies
```python
# Backtester uses Strategy to generate signals
for strategy in strategies:
    report = backtester.run(df, strategy)
```

### 4. Notifier ↔ Backtester & LiveTrader
```python
# Notifier sends alerts to Discord
notifier.notify_backtest_summary(report)
notifier.notify_trade_signal(strategy_name, signal)
notifier.notify_trade_execution(side, entry_price, exit_price, pnl)
```

## 🧩 Module Responsibilities

| Module | Responsibility | Key Classes |
|--------|-----------------|-------------|
| **config.py** | Store all configuration | Settings (read from .env) |
| **data_fetcher.py** | Fetch and clean data | DataFetcher, DataCleaner |
| **strategies.py** | Generate trading signals | Strategy, MA, RSI, Combined |
| **backtester.py** | Simulate trades | Trade, Portfolio, Backtester |
| **notifier.py** | Send Discord messages | DiscordNotifier |
| **live_trader.py** | Execute real/paper trades | LiveTrader, PaperTrader |
| **main.py** | Orchestrate backtest | Main function |
| **test_setup.py** | Verify installation | Validation functions |
| **examples.py** | Show usage patterns | Example functions |

## 🔑 Key Classes

### Strategy (Base Class)
```python
class Strategy(ABC):
    def generate_signals(self, df: pd.DataFrame) -> pd.DataFrame:
        # Must return df with 'signal' column
        # signal: 1 (BUY), -1 (SELL), 0 (HOLD)
        pass
```

### Trade
```python
class Trade:
    - entry_date, entry_price
    - side: 'BUY' or 'SELL'
    - quantity
    - exit_date, exit_price (after close)
    - pnl, pnl_percent
```

### Portfolio
```python
class Portfolio:
    - cash balance
    - open positions
    - closed trades
    - equity_curve
```

### Backtester
```python
class Backtester:
    - initial_capital
    - position_size_percent
    - transaction_cost_percent
    
    def run(df, strategy) -> report
```

## 🔌 Extension Points

### Add New Strategy
```python
# In strategies.py
class MyStrategy(Strategy):
    def __init__(self, param1, param2):
        super().__init__("My Strategy")
        self.param1 = param1
    
    def generate_signals(self, df):
        df = df.copy()
        df["signal"] = 0
        # Your logic here
        return df
```

### Add Custom Notification Type
```python
# In notifier.py
def notify_custom_event(self, title, data):
    fields = [{"name": k, "value": str(v)} for k, v in data.items()]
    return self.send_message(title, "Custom Event", fields=fields)
```

### Add New Data Source
```python
# In data_fetcher.py
def fetch_from_csv(self, filepath):
    df = pd.read_csv(filepath)
    return DataCleaner.clean_ohlc_data(df)
```

## 📈 Execution Paths

### Path 1: Run Backtest
```
python main.py
  → load_config()
  → fetch_data()
  → initialize_strategies()
  → run_backtest()
  → send_discord_notification()
  → print_report()
```

### Path 2: Run Examples
```
python examples.py
  → example_single_strategy()
  → example_multiple_strategies()
  → example_parameter_optimization()
  → etc.
```

### Path 3: Verify Setup
```
python test_setup.py
  → test_imports()
  → test_environment()
  → test_project_structure()
  → test_zerodha_connection()
  → test_discord_webhook()
```

### Path 4: Live Trading
```
python -c "from live_trader import PaperTrader; from strategies import ...;
           trader = PaperTrader(strategy); trader.run()"
```

## 🗂️ File Dependencies

```
main.py
├── config.py
├── data_fetcher.py
│   └── pandas, requests, kiteconnect
├── strategies.py
│   └── pandas, numpy
├── backtester.py
│   └── pandas, numpy
└── notifier.py
    └── requests

live_trader.py
├── data_fetcher.py
├── strategies.py
└── notifier.py

test_setup.py
├── config.py
├── data_fetcher.py
├── strategies.py
└── requirements.txt

examples.py
├── config.py
├── data_fetcher.py
├── strategies.py
├── backtester.py
└── notifier.py
```

## 🔄 Data Types Through Pipeline

```
Raw Data (from Zerodha)
  ↓
  {date, open, high, low, close, volume}
  ↓
Cleaned Data (DataCleaner)
  ↓
  {date, open, high, low, close, volume, 
   volume_sma, volume_ratio, ...}
  ↓
Strategy Analysis
  ↓
  {..., fast_ma, slow_ma, rsi, signal, ...}
  ↓
Backtest Simulation
  ↓
  Trade objects: {entry, exit, pnl, ...}
  ↓
Report Generation
  ↓
  {total_trades, wins, losses, pnl, win_rate,
   sharpe_ratio, equity_curve, ...}
  ↓
Discord Notification
  ↓
Discord Embed Message
```

## ⚙️ Configuration Hierarchy

```
Defaults (Hard-coded)
  ↓
config.py (Python settings)
  ↓
.env.example (Documentation)
  ↓
.env (Runtime - Your actual credentials)
  ↓
Used by all modules
```

## 🎯 Optimization Opportunities

### Current Limitations
- Single symbol (NIFTY50)
- 15-minute candles
- Simple strategy combinations
- No ML/AI optimization

### Future Enhancements
1. **Multi-asset**: Track multiple stocks
2. **Timeframe flexibility**: 1m, 5m, hourly, daily
3. **Advanced combos**: Genetic algorithms, neural networks
4. **Risk management**: Stop-loss, take-profit
5. **Portfolio optimization**: Kelly Criterion, Sharpe ratio
6. **Real-time metrics**: Live dashboard (Streamlit/Dash)
7. **Alert system**: SMS, Telegram, Email

## 📚 Code Organization Best Practices

### Separation of Concerns
- **Data**: data_fetcher.py handles all data operations
- **Logic**: strategies.py contains all strategy logic
- **Simulation**: backtester.py isolates simulation
- **Communication**: notifier.py handles all external messaging

### Modularity
- Each class has single responsibility
- Functions are small and focused
- Easy to test and extend

### Configuration
- All settings in one place (config.py)
- Credentials in .env (never committed)
- Constants in CAPITALS

### Error Handling
- Try-catch in external API calls
- Graceful degradation
- User-friendly error messages

---

This architecture is designed to be:
- **Extensible**: Easy to add new strategies or data sources
- **Maintainable**: Clear separation of concerns
- **Testable**: Each component can be tested independently
- **Scalable**: Can be extended to multiple symbols/timeframes
