# 🚀 Live Paper Trading Guide

**Real-time trading simulation with Discord alerts!**

## What You Get

✅ **5-minute candle analysis** (not 15-min)  
✅ **Real-time NIFTY50 data** from Zerodha  
✅ **3 Strategies**: MA Crossover, RSI, Combined  
✅ **Simulated trades** (no real money, paper trading)  
✅ **Discord webhook alerts** for every signal  
✅ **Real-time P&L tracking**  
✅ **Market hours aware** (9:15 AM - 3:30 PM IST)  

---

## 🚀 Start Now

```powershell
python paper_trader.py
```

Then select your strategy:
```
1. MA Crossover (20/50)
2. RSI Strategy (14)
3. Combined Strategy
```

---

## 📊 How It Works

### Every 30 seconds:
1. **Fetch** current NIFTY50 price
2. **Build** 5-minute candles
3. **Analyze** with your strategy
4. **Generate** BUY/SELL signals
5. **Execute** simulated trades
6. **Alert** to Discord webhook
7. **Track** P&L in real-time

---

## 🎯 Strategies

### MA Crossover (20/50)
- Fast MA: 20 period
- Slow MA: 50 period
- **Signal**: Fast > Slow = BUY, Fast < Slow = SELL

### RSI (14)
- Period: 14
- Overbought: 70
- Oversold: 30
- **Signal**: RSI > 30 = BUY, RSI < 70 = SELL

### Combined
- Uses both MA Crossover AND RSI
- **Signal**: Both agree = BUY/SELL

---

## 📋 Live Trading Flow

```
START
  ↓
Check if market open (9:15 AM - 3:30 PM)
  ↓
Get NIFTY50 price (every 30 sec)
  ↓
Build 5-minute candle
  ↓
Generate signal
  ↓
If BUY: Open long position
If SELL: Close position, record P&L
  ↓
Send Discord alert
  ↓
Print status
  ↓
Wait 30 seconds
  ↓
Repeat until market close
```

---

## 🔔 Discord Alerts

You'll receive webhook messages like:

**BUY Signal:**
```
🟢 BUY 10 @ ₹22,500.00 | MA Crossover
Time: 10:30:45
Strategy: MA Crossover (20/50)
Action: BUY
Price: ₹22,500.00
Quantity: 10
Capital Used: ₹225,000.00
```

**SELL Signal:**
```
🔴 SELL 10 @ ₹22,750.00 | MA Crossover
Time: 11:15:30
Strategy: MA Crossover (20/50)
Action: SELL
Price: ₹22,750.00
Quantity: 10
P&L: ₹2,500.00
Return %: 1.11%
```

---

## 📊 Real-Time Status

Every 30 seconds you'll see:
```
[10:30:45] NIFTY: ₹22,500.00
  Portfolio: ₹102,500.00 (+2.50%)
  Cash: ₹77,500.00
  Trades: 2
  Open: BUY 10 @ ₹22,400.00 (₹1,000.00)
```

---

## 🛑 Session Summary

When you stop (Ctrl+C), you get:

```
======================================================================
📊 SESSION SUMMARY
======================================================================
Initial Capital: ₹100,000.00
Final Value: ₹102,500.00
Total P&L: ₹2,500.00 (+2.50%)

Trades Completed: 2
Winning Trades: 1/2
Win Rate: 50.00%
Total Wins: ₹3,000.00
Total Losses: ₹500.00
Avg Win: ₹3,000.00
Avg Loss: ₹500.00
======================================================================
```

---

## ⚙️ Configuration

Uses same `.env` file:

```env
ZERODHA_API_KEY=your_key
ZERODHA_ACCESS_TOKEN=your_token
ZERODHA_USER_ID=your_user_id
DISCORD_WEBHOOK_URL=your_webhook

INITIAL_CAPITAL=100000
POSITION_SIZE=0.02
```

---

## 🎯 Trading Parameters

| Setting | Value |
|---------|-------|
| **Candle Size** | 5 minutes |
| **Initial Capital** | ₹100,000 (configurable) |
| **Position Size** | 2% (configurable) |
| **Market Hours** | 9:15 AM - 3:30 PM IST |
| **Data Source** | Zerodha (live) |
| **Check Interval** | 30 seconds |
| **Transaction Cost** | 0.1% per trade |

---

## 📈 Use Cases

### Test Strategy Before Going Live
1. Run paper trading for 1-2 weeks
2. Verify strategy works in real market
3. Check Discord alerts are correct
4. Then go live with real money

### Monitor Multiple Strategies
```powershell
# Terminal 1: MA Crossover
python paper_trader.py  # Choose 1

# Terminal 2: RSI
python paper_trader.py  # Choose 2

# Terminal 3: Combined
python paper_trader.py  # Choose 3
```

### Backtest vs Live Compare
- **Backtest**: Past performance (`python main.py`)
- **Paper Trade**: Real-time simulation (`python paper_trader.py`)
- **Live Trade**: Real money (when confident)

---

## ✅ Verification Checklist

Before running paper trader:

- [ ] Zerodha API key configured in `.env`
- [ ] Zerodha access token is fresh (< 1 hour old)
- [ ] Discord webhook URL added to `.env`
- [ ] Market is open (9:15 AM - 3:30 PM IST)
- [ ] Internet connection stable
- [ ] Python environment activated

---

## 🐛 Troubleshooting

### "Could not fetch price"
- Check Zerodha credentials
- Verify access token not expired
- Check internet connection

### No Discord alerts
- Verify webhook URL in `.env`
- Test webhook manually
- Check webhook permissions

### No signals generated
- Need at least 20 candles (100 seconds for 5-min)
- Wait 5+ minutes for strategy to stabilize
- Check if market is open

### Wrong P&L calculation
- P&L includes 0.1% transaction costs
- Position size is 2% of portfolio
- Quantity rounded down

---

## 🚀 Next Steps

1. **Day 1**: Run paper trading for 1 hour
2. **Day 2**: Run for full market day
3. **Day 3-5**: Test all 3 strategies
4. **Week 2+**: Monitor performance
5. **When confident**: Switch to live trading

---

## ⚠️ Important Notes

**Paper Trading is Simulation:**
- No real money involved
- Uses real market prices
- Simulates order execution instantly
- Good for testing strategy logic

**Before Live Trading:**
- Paper trade for at least 1 week
- Verify strategy on real market data
- Test with small position size first
- Monitor closely during first trades

---

## 📞 Support

**Run into issues?**

1. Check terminal output for errors
2. Verify `.env` configuration
3. Test backtest first (`python main.py`)
4. Check market hours (9:15 AM - 3:30 PM IST)
5. Verify Zerodha credentials fresh

---

## 🎉 You're Ready!

```powershell
python paper_trader.py
```

Then:
1. Choose strategy (1-3)
2. Watch real-time trading
3. Get Discord alerts
4. Monitor P&L
5. Stop with Ctrl+C when done

**Happy trading!** 📈
