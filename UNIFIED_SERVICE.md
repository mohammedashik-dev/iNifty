# 🚀 NIFTY50 Strategy Tester - Unified Service Ready!

## ✅ Your Complete Setup

You now have a **fully integrated trading strategy testing platform** with everything in ONE service!

---

## 🎯 START HERE

### Three Ways to Launch:

#### 🖱️ **Easiest: Double-Click**
```
f:\iNifty\START.bat
```
This automatically:
1. Activates virtual environment
2. Checks dependencies
3. Verifies configuration
4. Opens web dashboard
5. Opens browser to http://localhost:8501

#### ⚡ **PowerShell**
```powershell
cd f:\iNifty
.\START.ps1
```

#### 💻 **Command Line**
```powershell
cd f:\iNifty
python launcher.py
```

---

## 📊 What You Get

### Single Unified Dashboard at http://localhost:8501

**Tab 1: 📊 Dashboard**
- Select strategy (MA Crossover, RSI, Combined)
- Configure parameters with sliders
- Set backtest period
- Set initial capital
- **One-click backtest**
- Real-time equity curve
- Performance metrics

**Tab 2: 📈 Strategy Analysis**
- Price chart with Buy/Sell signals
- Detailed statistics table
- Win/Loss distribution
- Average win vs loss

**Tab 3: 💹 Live Data**
- Real-time NIFTY50 quote
- Market status
- Bid-ask spread

**Tab 4: ℹ️ About**
- System documentation
- Feature list
- Status indicators

---

## 🎯 Your First Test

1. **Double-click `START.bat`** or run `python launcher.py`

2. **Browser opens automatically** to http://localhost:8501

3. **Configure Strategy**:
   - Select: MA Crossover
   - Fast MA: 20 (default)
   - Slow MA: 50 (default)
   - Start Date: 1 year ago
   - Initial Capital: ₹100,000

4. **Click 🚀 Run Backtest**

5. **View Results**:
   - Equity curve
   - Win rate
   - Total return
   - Trade statistics
   - Performance metrics

6. **Discord Alert** (if webhook configured)
   - Automatic notification sent
   - Summary of results

---

## 🔧 Components

### Core Services:
1. **Web Dashboard** (Streamlit)
   - Interactive UI
   - Real-time parameter adjustment
   - Live charting
   - One-click backtests

2. **Backtest Engine**
   - Full trade simulation
   - Realistic costs
   - Position sizing
   - P&L tracking

3. **Strategy Library**
   - MA Crossover
   - RSI-based
   - Combined (consensus)
   - Extensible framework

4. **Data Integration**
   - Zerodha KiteConnect
   - Real-time quotes
   - Historical data
   - Fallback sample data

5. **Notifications**
   - Discord webhooks
   - Trade alerts
   - Backtest summaries
   - System notifications

---

## 📈 Supported Strategies

### 1. MA Crossover
```
Buy: Fast MA crosses above Slow MA
Sell: Fast MA crosses below Slow MA
```
- Fast Period: 5-50 (default: 20)
- Slow Period: 20-200 (default: 50)
- Best for: Trend following

### 2. RSI Strategy
```
Buy: RSI crosses above Oversold level
Sell: RSI crosses below Overbought level
```
- Period: 7-21 (default: 14)
- Overbought: 50-100 (default: 70)
- Oversold: 0-50 (default: 30)
- Best for: Mean reversion

### 3. Combined
```
Requires consensus from multiple strategies
More robust, fewer false signals
```

---

## ⚙️ Configuration

### Web UI Configuration (Easiest)
- Use left sidebar sliders
- Adjust in real-time
- Changes apply immediately

### .env File Configuration
Edit `f:\iNifty\.env`:

```env
# Zerodha API (from developers.kite.trade)
ZERODHA_API_KEY=your_api_key
ZERODHA_API_SECRET=your_api_secret
ZERODHA_ACCESS_TOKEN=your_access_token
ZERODHA_USER_ID=your_user_id

# Discord (optional but recommended)
DISCORD_WEBHOOK_URL=https://discord.com/api/webhooks/...

# Trading Settings
INITIAL_CAPITAL=100000
POSITION_SIZE=0.02
```

---

## 🚀 Usage Workflow

```
START.bat
    ↓
Launcher starts
    ↓
Dependencies checked ✓
    ↓
Configuration verified ✓
    ↓
Web service starts at localhost:8501
    ↓
Browser opens automatically
    ↓
Choose strategy
    ↓
Adjust parameters
    ↓
Click Run Backtest
    ↓
Results displayed in real-time
    ↓
Discord notification sent ✓
```

---

## 📊 Performance Metrics

Your dashboard displays:

| Metric | Interpretation |
|--------|-----------------|
| Total Return % | Overall profit/loss |
| Win Rate % | % profitable trades |
| Profit Factor | Quality of strategy |
| Avg Win/Loss | Trade statistics |
| Total Trades | Backtest coverage |
| Sharpe Ratio | Risk-adjusted returns |

---

## 🔔 Discord Notifications

### Automatic Alerts:
1. **Backtest Complete**
   - Strategy name
   - Total return
   - Win rate
   - P&L summary

2. **System Status**
   - Service started
   - Configuration verified
   - Errors/warnings

### Setup:
1. Create Discord server/channel
2. Create webhook (Server Settings → Integrations)
3. Add URL to `.env` file
4. Done! Alerts auto-enabled

---

## 📁 Project Files

```
f:\iNifty\
├── START.bat              ← Click this to run! 🎯
├── START.ps1              ← PowerShell launcher
├── launcher.py            ← Unified service
├── app.py                 ← Web dashboard
├── config.py              ← Settings
├── data_fetcher.py        ← Data fetching
├── strategies.py          ← Trading strategies
├── backtester.py          ← Simulation engine
├── notifier.py            ← Discord alerts
├── main.py                ← CLI backtest
├── live_trader.py         ← Live trading (future)
├── auto_auth.py           ← Token generator
├── get_access_token.py    ← OAuth helper
├── test_setup.py          ← Verification
├── examples.py            ← Usage examples
├── requirements.txt       ← Python packages
├── .env                   ← Your credentials
├── .gitignore            ← Git safety
└── docs/
    ├── README.md         ← Full documentation
    ├── QUICKSTART.md     ← Quick setup
    ├── ARCHITECTURE.md   ← System design
    ├── SERVICE.md        ← Service guide
    └── SETUP_SUMMARY.md  ← Setup reference
```

---

## ⚡ Quick Reference

### Start Service
```powershell
START.bat
# or
python launcher.py
```

### Stop Service
```
Press Ctrl+C in terminal
```

### Regenerate Access Token
```powershell
python auto_auth.py
```

### Run CLI Backtest
```powershell
python main.py
```

### View Examples
```powershell
python examples.py
```

### Verify Setup
```powershell
python test_setup.py
```

---

## 🎓 Learning Path

1. **Day 1**: Run backtest with default settings
2. **Day 2**: Try different strategies
3. **Day 3**: Adjust parameters
4. **Day 4**: Analyze results
5. **Day 5**: Create custom strategy

---

## 🔐 Security Checklist

- ✅ `.env` not committed to Git
- ✅ API keys stored locally only
- ✅ Access tokens regenerated regularly
- ✅ Discord webhook URL kept private
- ✅ No credentials in code
- ✅ Read-only API keys recommended

---

## 📞 Troubleshooting

### "Port 8501 in use"
```powershell
netstat -ano | findstr :8501
taskkill /PID <pid> /F
```

### "Module not found"
```powershell
python -m pip install -r requirements.txt
```

### "Zerodha connection failed"
1. Run `python auto_auth.py`
2. Check API key/secret
3. Verify access token not expired

### "Discord not working"
1. Check webhook URL in `.env`
2. Test webhook manually
3. Verify server permissions

---

## 🎉 You're Ready!

Your NIFTY50 Strategy Tester is **fully operational** with:

✅ Web dashboard  
✅ Backtest engine  
✅ Real-time data  
✅ Discord alerts  
✅ Performance analytics  
✅ Unified service  

---

## 🚀 Next Steps

1. **Double-click `START.bat`** ← DO THIS NOW!
2. Wait for browser to open
3. Configure strategy
4. Run backtest
5. Analyze results
6. Iterate and improve

---

## 📈 Expected Performance

**MA Crossover on sample data:**
- Return: ~50-200% (varies by params)
- Win Rate: 50-70%
- Profit Factor: 2-10

**Note:** Sample data is uptrending. Real-world results vary based on market conditions.

---

## 🏆 Tips for Success

1. **Start Conservative**: Begin with standard parameters
2. **Test Multiple Strategies**: Compare performance
3. **Optimize Parameters**: Use sliders to fine-tune
4. **Monitor Equity Curve**: Should be relatively smooth
5. **Check Discord Alerts**: Verify notifications work
6. **Keep Records**: Track your best configurations

---

## 📊 System Status: ✅ READY

- Dependencies: ✅ Installed
- Configuration: ✅ Verified
- Zerodha: ✅ Connected
- Discord: ✅ Ready
- Dashboard: ✅ Ready
- Service: ✅ Ready

---

**Happy Trading! 🚀📈**

Your NIFTY50 Strategy Tester is live and ready to use!

For more details, see [SERVICE.md](SERVICE.md)
