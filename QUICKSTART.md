# Quick Start Guide

Get your NIFTY50 strategy tester running in 5 minutes!

## Step 1: Install Python Dependencies

```bash
pip install -r requirements.txt
```

**Expected output:**
```
Successfully installed kiteconnect-4.9.3 pandas-2.0.3 numpy-1.24.3 ...
```

## Step 2: Get Zerodha API Key

1. Visit [Zerodha Developers Console](https://developers.kite.trade)
2. Sign in with your Zerodha account
3. Create a new app (choose "Collect key from browser")
4. Note your **API Key**
5. Go to [Zerodha Kite](https://kite.zerodha.com) and open Console (F12)
6. Run this code in console to get your Access Token:

```javascript
// Copy the access_token from your browser session
console.log(localStorage.getItem('access_token'))
```

## Step 3: Set Up Discord Webhook

1. Open your Discord server
2. Go to: **Server Settings → Integrations → Webhooks**
3. Click **New Webhook**
4. Name it "NIFTY Strategy Alerts"
5. Click **Copy Webhook URL**

## Step 4: Configure Environment

Create `.env` file in project root:

```bash
ZERODHA_API_KEY=your_api_key_from_step_2
ZERODHA_ACCESS_TOKEN=your_access_token_from_step_2
ZERODHA_USER_ID=your_zerodha_user_id
DISCORD_WEBHOOK_URL=your_webhook_url_from_step_3
INITIAL_CAPITAL=100000
POSITION_SIZE=0.02
```

## Step 5: Run Your First Backtest

```bash
python main.py
```

**Expected output:**
```
============================================================
NIFTY50 STRATEGY TESTER
============================================================
✓ Discord notifier initialized
✓ Data fetcher initialized

Fetching historical data from 2024-01-01 to 2024-12-31...
✓ Loaded 10512 candles
✓ Data cleaned and prepared

📊 Backtesting MA Crossover...
📊 Backtesting RSI...

============================================================
STRATEGY COMPARISON
============================================================
     Strategy  Total Return %  Total P&L  Win Rate %  ...
...
✓ Best performing strategy: MA Crossover
  Return: 25.50%

✓ Backtest completed successfully!
```

## Customization Examples

### Change Initial Capital and Position Size

Edit `.env`:
```env
INITIAL_CAPITAL=500000  # ₹5 lakhs
POSITION_SIZE=0.05      # 5% per trade
```

### Adjust Strategy Parameters

Edit `config.py`:
```python
STRATEGIES = {
    "ma_crossover": {
        "fast_period": 10,    # Changed from 20
        "slow_period": 30,    # Changed from 50
        "enabled": True,
    },
}
```

### Change Backtest Period

Edit `config.py`:
```python
BACKTEST_START_DATE = "2023-06-01"  # Last 6 months
BACKTEST_END_DATE = "2024-01-01"
TIMEFRAME = "5"  # 5-minute candles instead of 15
```

## Common Issues & Fixes

| Issue | Solution |
|-------|----------|
| "Discord webhook URL not configured" | Copy webhook URL from Discord and add to `.env` |
| "KiteConnect not initialized" | Check API key and access token are correct |
| "No data returned" | Verify market hours (9:15 AM - 3:30 PM IST) |
| "Permission denied" on .env | Use `.env.example` as template and copy manually |

## Next: Run Your First Live Trade

Once backtesting works, you can test with:
1. **Paper trading** (simulated with real prices)
2. **Live trading** (real money - be careful!)

See `README.md` for advanced features.

## Discord Notifications Preview

Your Discord will receive messages like:

```
📊 BUY Signal - MA Crossover
NIFTY50 is at ₹22,500.00

Strategy:    MA Crossover
Signal:      BUY
Price:       ₹22,500.00
Fast MA:     22,450.00
Slow MA:     22,400.00
```

## Need Help?

1. Check console output for detailed error messages
2. Verify `.env` file has correct credentials
3. Test webhook manually: `curl your_webhook_url`
4. Check Zerodha server status: https://status.zerodha.com

---

Good luck! 🚀
