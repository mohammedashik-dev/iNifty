# NIFTY50 Strategy Tester - Simple Version

**Strategy tester with sample data only - No external dependencies!**

---

## ✨ What You Have

✅ **Backtest any strategy** on historical data  
✅ **3 Built-in strategies**: MA Crossover, RSI, Combined  
✅ **CLI interface** for easy testing  
✅ **Web dashboard** for visualization  
✅ **100% self-contained** - no APIs needed  
✅ **Fast** - generates sample data instantly  

---

## 🚀 Quick Start

### CLI Version
```powershell
python cli.py
```
Choose strategy → Enter date range → View results

### Web Dashboard
```powershell
python web.py
# Then visit: http://localhost:5000
```

### Backtest
```powershell
python main.py
```
Runs all strategies and compares

---

## 📊 Strategies Included

### 1. MA Crossover (20/50)
- Fast MA: 20 periods
- Slow MA: 50 periods
- Signal: Buy when fast > slow, Sell when fast < slow

### 2. RSI Strategy (14)
- Period: 14
- Overbought: 70
- Oversold: 30
- Signal: Buy at oversold, Sell at overbought

### 3. Combined Strategy
- Uses both MA Crossover AND RSI
- Requires consensus for signals
- More reliable than single strategy

---

## 📈 Sample Output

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
Avg Loss: ₹500.00
Profit Factor: 2.50
============================================================
```

---

## 🎯 Features

| Feature | Included |
|---------|----------|
| Backtest | ✓ |
| CLI | ✓ |
| Web Dashboard | ✓ |
| Sample Data | ✓ |
| Multiple Strategies | ✓ |
| Performance Analytics | ✓ |
| Zerodha Integration | ✗ (optional) |
| Discord Alerts | ✗ (optional) |
| Live Trading | ✗ (optional) |

---

## 📋 Setup

### 1. Install Dependencies
```powershell
pip install -r requirements.txt
```

### 2. No Configuration Needed!
- No .env file required
- No API keys needed
- Just run and test

### 3. (Optional) Add Zerodha/Discord
If you want real-time data or alerts later:
```powershell
# Edit .env with your credentials
ZERODHA_API_KEY=your_key
ZERODHA_ACCESS_TOKEN=your_token
DISCORD_WEBHOOK_URL=your_webhook
```

---

## 🎓 Usage Examples

### Run MA Crossover Backtest
```powershell
python cli.py
# Choose: 1
# Enter: Date range and capital
# View: Results instantly
```

### Test RSI with Custom Parameters
```powershell
python cli.py
# Choose: 4 (Custom)
# Choose: 2 (RSI)
# Adjust: Period, overbought, oversold
```

### Compare All Strategies
```powershell
python main.py
```

### Visual Dashboard
```powershell
python web.py
# Visit: http://localhost:5000
# Configure parameters
# Run backtests
# View charts
```

---

## 🔄 Data Flow

```
1. Generate Sample Data (NIFTY50 historical-like data)
   ↓
2. Select Strategy (MA Crossover, RSI, Combined)
   ↓
3. Configure Parameters (MA periods, RSI levels, etc)
   ↓
4. Run Backtest (simulate trades)
   ↓
5. View Results (metrics, charts, trades)
   ↓
6. Export/Share (copy results)
```

---

## 📊 Performance Metrics

Your backtests show:

- **Total Return %** - Overall profit/loss
- **Win Rate** - % of profitable trades
- **Profit Factor** - Quality of strategy
- **Avg Win/Loss** - Trade statistics
- **Sharpe Ratio** - Risk-adjusted returns
- **Total Trades** - Number of trades
- **P&L** - Profit and loss in rupees

---

## 🛠️ Customization

### Change Initial Capital
Edit `main.py` line:
```python
df = generate_sample_data(BACKTEST_START_DATE, BACKTEST_END_DATE)
# Change this in backtester.run()
```

### Add Custom Strategy
Edit `strategies.py`:
```python
class YourStrategy(Strategy):
    def generate_signals(self, df):
        # Your logic here
        return df
```

### Adjust Candle Size
Edit `config.py`:
```python
TIMEFRAME = "5"  # 5-minute candles
```

---

## 💡 Tips

1. **Backtest first** before going live
2. **Test multiple strategies** to find best one
3. **Optimize parameters** to improve returns
4. **Monitor win rate** - should be > 50%
5. **Check profit factor** - should be > 1.5

---

## 🚀 When You're Ready

### Add Real Data
```python
# Update config.py
ZERODHA_API_KEY=your_key
# Then system uses live data
```

### Add Live Trading
```python
# Run paper trader
python paper_trader.py
```

### Deploy to Cloud
```bash
# Push to GitHub (already done)
# Deploy on Render.com
# Access from anywhere
```

---

## 📁 Project Structure

```
iNifty/
├── cli.py              ← Terminal interface
├── web.py              ← Web dashboard
├── main.py             ← Backtest runner
├── strategies.py       ← Strategy definitions
├── backtester.py       ← Simulation engine
├── config.py           ← Settings
├── requirements.txt    ← Dependencies
└── templates/          ← Web UI
```

---

## ✅ Ready to Test?

```powershell
# Option 1: CLI
python cli.py

# Option 2: Web
python web.py

# Option 3: Backtest All
python main.py
```

---

## 📞 Troubleshooting

### "Module not found"
```powershell
pip install -r requirements.txt
```

### "No signals generated"
- Wait for enough candles (20+)
- Try different parameters
- Check strategy logic

### Web dashboard not loading
- Make sure Flask installed: `pip install flask`
- Try different port: Edit `web.py` line `port=5000`

---

## 🎉 You're Ready!

No setup needed. Just run and test your strategies!

```powershell
python cli.py
```

Happy trading! 📈
