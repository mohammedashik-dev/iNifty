# NIFTY50 Strategy Tester - Dual Mode Guide

You now have **TWO ways** to use your strategy tester:

## 🖥️ Mode 1: CLI (Command Line)

### Start CLI
```powershell
python cli.py
```

### Features:
- Interactive terminal menu
- 5 options to choose from
- Run backtests directly
- View results in terminal
- No web browser needed
- Pure Python

### Menu Options:
```
1. MA Crossover Backtest (20/50)
2. RSI Strategy Backtest (14)
3. Combined Strategy Backtest
4. Custom Parameters (adjust MA/RSI params)
5. Exit
```

---

## 🌐 Mode 2: Web Portal

### Start Web Portal
```powershell
python -m pip install flask
python web.py
```

Then open your browser:
```
http://localhost:5000
```

### Features:
- Beautiful web interface
- Real-time charts
- Adjust parameters with sliders
- Live equity curve visualization
- Performance metrics dashboard
- System status display
- One-click backtesting

### Web Interface Has:
- 📊 Strategy selector
- ⚙️ Parameter configuration
- 📈 Equity curve chart
- 💹 Performance metrics
- 🔧 System status

---

## 📋 Quick Comparison

| Feature | CLI | Web |
|---------|-----|-----|
| **Ease of Use** | Menu-driven | Graphical |
| **Visuals** | Text-based | Charts & graphs |
| **Configuration** | Input prompts | Web form |
| **Speed** | Instant | Loads in browser |
| **Charts** | None | Real-time |
| **Mobile** | No | Yes |
| **Dependencies** | Minimal | Flask |

---

## 🚀 Usage Workflow

### CLI Workflow:
```
1. python cli.py
2. Choose strategy (1-3)
3. Enter date range
4. Enter capital
5. View results in terminal
6. Discord notification sent
```

### Web Workflow:
```
1. python web.py
2. Browser opens to localhost:5000
3. Select strategy from dropdown
4. Adjust sliders for parameters
5. Click "Run Backtest"
6. View charts and metrics
7. Discord notification sent
```

---

## ⚙️ Strategies Available

### MA Crossover
- **CLI**: Option 1 or 4 (custom)
- **Web**: Select from dropdown
- **Parameters**:
  - Fast MA: 5-50 (default: 20)
  - Slow MA: 20-200 (default: 50)

### RSI Strategy
- **CLI**: Option 2 or 4 (custom)
- **Web**: Select from dropdown
- **Parameters**:
  - Period: 7-21 (default: 14)
  - Overbought: 50-100 (default: 70)
  - Oversold: 0-50 (default: 30)

### Combined Strategy
- **CLI**: Option 3
- **Web**: Select from dropdown
- Uses multiple strategies with consensus voting

---

## 📊 Results Display

### CLI Results:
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
...
============================================================
```

### Web Results:
- Equity curve chart
- Metric cards showing:
  - Total Return %
  - Win Rate %
  - Profit Factor
  - Total Trades
- Detailed metrics in dashboard

---

## 🔧 Configuration

### Both Modes Use Same .env File

```env
# Zerodha (optional for backtesting)
ZERODHA_API_KEY=your_key
ZERODHA_API_SECRET=your_secret
ZERODHA_ACCESS_TOKEN=your_token
ZERODHA_USER_ID=your_user_id

# Discord (optional but recommended)
DISCORD_WEBHOOK_URL=your_webhook

# Trading Settings
INITIAL_CAPITAL=100000
POSITION_SIZE=0.02
```

---

## 🎯 Choose Your Mode

### Use CLI If You:
- Prefer terminal-based interface
- Want minimal dependencies
- Don't need charts
- Like keyboard navigation
- Want fast execution

### Use Web If You:
- Want visual interface
- Like seeing charts
- Need to share results
- Want to adjust parameters easily
- Prefer mouse clicks
- Want to access from phone

---

## 🚀 Run Both Simultaneously

You can run **both at the same time** in different terminals:

**Terminal 1** (CLI):
```powershell
python cli.py
```

**Terminal 2** (Web):
```powershell
python web.py
```

Then:
- Use CLI for quick backtests
- Use Web for detailed analysis
- Both send Discord notifications
- Both access same .env config

---

## 📋 Installation

### Install Flask for Web Mode:
```powershell
python -m pip install flask
```

### Or Install All Dependencies:
```powershell
python -m pip install -r requirements.txt
```

---

## 🎓 Learning Path

1. **Day 1**: Try CLI with default strategies
2. **Day 2**: Try Web portal with same strategies
3. **Day 3**: Use CLI for custom parameters
4. **Day 4**: Use Web for visualization
5. **Day 5**: Compare both modes

---

## 📞 Troubleshooting

### CLI Issues:
- **Menu not showing**: Activate virtual environment
- **Import errors**: Run `pip install -r requirements.txt`
- **No results**: Check .env configuration

### Web Issues:
- **Port 5000 in use**: 
  ```powershell
  netstat -ano | findstr :5000
  taskkill /PID <pid> /F
  ```
- **Page not loading**: Wait 10 seconds for Flask to start
- **Charts not showing**: Check browser console (F12)

---

## ✅ Recommended Setup

1. **Have Flask installed**:
   ```powershell
   python -m pip install flask
   ```

2. **Keep both modes ready**:
   - `python cli.py` for quick testing
   - `python web.py` for detailed analysis

3. **Use Web for sharing results**:
   - Screenshot charts
   - Share with team
   - Generate reports

4. **Use CLI for rapid iteration**:
   - Test multiple parameters quickly
   - Run overnight backtests
   - Script multiple runs

---

## 🎯 Your Setup Now Includes:

✅ Pure Python CLI  
✅ Beautiful Web Portal  
✅ Shared Configuration  
✅ Discord Integration  
✅ Full Backtesting  
✅ Performance Analytics  

---

## 📈 Start Now!

### Quick Start CLI:
```powershell
python cli.py
# Choose option 1
# Enter dates and capital
# View results
```

### Quick Start Web:
```powershell
python web.py
# Browser opens to localhost:5000
# Configure strategy
# Click Run Backtest
# View charts
```

---

**Choose your preferred mode and start backtesting!** 🚀📊

For questions, check README.md or run your favorite mode!
