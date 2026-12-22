# NIFTY50 Strategy Tester - Unified Service

## 🚀 Quick Start

### Option 1: Windows Batch (Easiest)
Double-click:
```
START.bat
```

### Option 2: PowerShell
```powershell
.\START.ps1
```

### Option 3: Command Line
```powershell
python launcher.py
```

---

## 📊 Service Features

### Single Unified Dashboard
- **No multiple terminals needed**
- **One browser window** shows everything
- **Auto-starts** web service
- **One-click launcher**

### Complete Integration
- ✅ Backtest engine
- ✅ Strategy management
- ✅ Real-time data
- ✅ Performance analytics
- ✅ Discord notifications
- ✅ Configuration UI

---

## 🌐 Web Dashboard

Once started, your service runs at:
```
http://localhost:8501
```

### Tabs Available:

#### 📊 Dashboard
- Configure strategy parameters
- Run backtests instantly
- View equity curve
- Key performance metrics

#### 📈 Strategy Analysis
- Price chart with signals
- Detailed statistics
- Trade win/loss analysis
- Profit factor display

#### 💹 Live Data
- Real-time NIFTY50 quote
- Market status
- Bid-ask spread
- Last update time

#### ℹ️ About
- System documentation
- Feature overview
- Status indicators

---

## ⚙️ Configuration

### Via Web UI
1. Open dashboard (http://localhost:8501)
2. Use sidebar controls
3. Adjust parameters in real-time

### Via .env File
Edit `f:\iNifty\.env`:
```env
ZERODHA_API_KEY=your_key
ZERODHA_API_SECRET=your_secret
ZERODHA_ACCESS_TOKEN=your_token
ZERODHA_USER_ID=your_user_id
DISCORD_WEBHOOK_URL=your_webhook
INITIAL_CAPITAL=100000
POSITION_SIZE=0.02
```

---

## 📈 Supported Strategies

### MA Crossover
- **Fast MA**: Customizable (default: 20)
- **Slow MA**: Customizable (default: 50)
- Buy when fast > slow
- Sell when fast < slow

### RSI Strategy
- **Period**: Customizable (default: 14)
- **Overbought**: Customizable (default: 70)
- **Oversold**: Customizable (default: 30)
- Buy at oversold crossover
- Sell at overbought crossover

### Combined
- Multiple strategies voting
- Requires consensus
- Reduces false signals

---

## 🔧 Usage Workflow

### 1. Start Service
```powershell
START.bat
# OR
python launcher.py
```

### 2. Configure
- Select strategy type
- Adjust parameters
- Set date range
- Set initial capital

### 3. Run Backtest
- Click "🚀 Run Backtest"
- View results in real-time
- Analyze performance

### 4. Monitor
- Check equity curve
- View trade statistics
- Analyze winning patterns

### 5. Export/Share
- Screenshots from dashboard
- Discord notifications auto-sent
- Results saved in session

---

## 📊 Key Metrics Explained

| Metric | What It Means |
|--------|---------------|
| **Total Return %** | Overall profit/loss percentage |
| **Win Rate** | % of profitable trades |
| **Profit Factor** | Total wins ÷ Total losses |
| **Sharpe Ratio** | Risk-adjusted returns |
| **Avg Win/Loss** | Average profit/loss per trade |
| **Total Trades** | Number of trades executed |

---

## 🔔 Discord Integration

### Automatic Notifications
- Backtest completion
- Performance summaries
- Trade signals
- System status

### Configuration
1. Create Discord webhook
2. Add to `.env`
3. Notifications auto-enabled

---

## ⚡ Advanced Features

### Backtesting
- Full order simulation
- Realistic transaction costs
- Position sizing
- Risk analysis

### Live Data (Optional)
- Real-time NIFTY50 quotes
- Bid-ask spreads
- Volume analysis
- Market hours tracking

### Analytics
- Equity curve analysis
- Drawdown calculation
- Win/loss distribution
- Performance comparison

---

## 🐛 Troubleshooting

### "Port 8501 already in use"
```powershell
# Kill existing process
netstat -ano | findstr :8501
taskkill /PID <pid> /F
```

### "Module not found"
```powershell
# Install missing packages
python -m pip install -r requirements.txt
```

### "Zerodha connection failed"
1. Check API key and secret
2. Verify access token not expired
3. Check internet connection
4. Try `python auto_auth.py`

### "Discord notifications not working"
1. Check webhook URL in `.env`
2. Verify webhook exists
3. Test webhook manually

---

## 📁 Service Structure

```
iNifty/
├── launcher.py        ← Main service launcher
├── START.bat          ← Windows batch starter
├── START.ps1          ← PowerShell starter
├── app.py             ← Streamlit web dashboard
├── main.py            ← CLI backtest
├── auto_auth.py       ← Token generator
├── config.py          ← Settings
├── data_fetcher.py    ← Data integration
├── strategies.py      ← Strategy definitions
├── backtester.py      ← Simulation engine
├── notifier.py        ← Discord alerts
├── live_trader.py     ← Live trading (future)
└── .env               ← Your credentials
```

---

## 🚀 Pro Tips

1. **Multiple Backtests**: Run different parameters to find optimal settings
2. **Equity Curve**: Watch for consistent growth (better than spikes)
3. **Win Rate > 50%**: Essential for profitability
4. **Profit Factor > 1.5**: Good sign of strategy quality
5. **Small Position Sizes**: Start with 1-2% position size

---

## 🔒 Security

- Credentials stored locally in `.env`
- Never committed to Git (.gitignore)
- API tokens are sensitive
- Regenerate tokens periodically
- Use read-only API keys when possible

---

## 📞 Support

### Common Issues
1. Check terminal output for errors
2. Verify `.env` configuration
3. Run `python test_setup.py`
4. Check Discord notifications
5. Review backtest parameters

### Still Need Help?
- Check [README.md](README.md)
- Review [ARCHITECTURE.md](ARCHITECTURE.md)
- Run [examples.py](examples.py)

---

## 📊 Service Status

Your unified service includes:
- ✅ Web Dashboard (Streamlit)
- ✅ Backtest Engine
- ✅ Strategy Library
- ✅ Real-time Data
- ✅ Discord Alerts
- ✅ Performance Analytics

**Everything in one service!** 🚀

---

## 🎯 Next Steps

1. **Start Service**: Double-click `START.bat`
2. **Open Dashboard**: Browser opens automatically
3. **Configure**: Select strategy and parameters
4. **Run**: Click "Run Backtest"
5. **Analyze**: Review results

That's it! Your NIFTY50 Strategy Tester is live. 📈

---

Happy trading! 🚀
