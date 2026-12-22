# NIFTY50 Strategy Tester

A Python-based backtesting framework for NIFTY50 trading strategies with real-time data fetching from Zerodha and Discord notifications.

## Features

- 📊 **Multiple Strategies**: Moving Average Crossover, RSI-based, and extensible framework
- 🔄 **Real-time Data**: Integration with Zerodha KiteConnect API
- 💰 **Backtesting Engine**: Full trade simulation with realistic costs
- 📈 **Performance Metrics**: Win rate, Sharpe ratio, profit factor, and more
- 🔔 **Discord Notifications**: Get alerts for signals and trade results
- 📉 **Equity Curve Tracking**: Monitor portfolio performance over time

## Project Structure

```
iNifty/
├── main.py              # Entry point
├── config.py            # Configuration settings
├── data_fetcher.py      # Zerodha API integration
├── strategies.py        # Trading strategies
├── backtester.py        # Backtesting engine
├── notifier.py          # Discord notifications
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Zerodha Credentials

#### Get your API credentials:
1. Go to [Zerodha Kite](https://kite.zerodha.com)
2. Create an API app in [Developers Console](https://developers.kite.trade)
3. Get your API Key
4. Generate an access token from your Kite session

#### Create `.env` file:

```bash
cp .env.example .env
```

Edit `.env` and add:

```env
ZERODHA_API_KEY=your_api_key
ZERODHA_ACCESS_TOKEN=your_access_token
ZERODHA_USER_ID=your_user_id
DISCORD_WEBHOOK_URL=https://discordapp.com/api/webhooks/YOUR_WEBHOOK_ID/YOUR_TOKEN
INITIAL_CAPITAL=100000
POSITION_SIZE=0.02
```

### 3. Set up Discord Webhook

#### Create a Discord webhook:
1. Open your Discord server
2. Go to Server Settings → Integrations → Webhooks
3. Click "New Webhook"
4. Copy the webhook URL
5. Add it to your `.env` file

## Usage

### Run Backtest

```bash
python main.py
```

This will:
- Fetch historical NIFTY50 data
- Run MA Crossover and RSI strategies
- Generate backtest reports
- Send summary to Discord
- Display strategy comparison

### Example Output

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

## Strategies

### 1. Moving Average Crossover
- **Concept**: Buy when fast MA crosses above slow MA, sell on crossover below
- **Parameters**: fast_period (default: 20), slow_period (default: 50)
- **Best for**: Trend-following

### 2. RSI Strategy
- **Concept**: Buy when RSI crosses above oversold level, sell on overbought cross
- **Parameters**: period (14), overbought (70), oversold (30)
- **Best for**: Mean reversion

## Configuration

Edit `config.py` to customize:

```python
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
```

## Discord Notifications

The system sends notifications for:
- ✅ Backtest summaries
- 📊 Trade signals (Buy/Sell)
- 💰 Trade executions (closed positions)
- 📈 Strategy performance updates

Each notification includes:
- Strategy name
- Signal type (BUY/SELL)
- Entry/Exit prices
- P&L and percentage
- Key indicators

## Performance Metrics Explained

| Metric | Definition |
|--------|-----------|
| **Win Rate** | % of trades that ended profitably |
| **Profit Factor** | Gross profit / Gross loss (>1.5 is good) |
| **Sharpe Ratio** | Risk-adjusted returns (>1.0 is good) |
| **Avg Win/Loss** | Average profit/loss per trade |
| **Total Return** | % gain/loss on initial capital |

## Next Steps

1. **Add more strategies**: Create new strategy classes in `strategies.py`
2. **Live trading**: Create `live_trader.py` for real trades
3. **Multi-symbol**: Backtest across multiple NIFTY50 stocks
4. **Parameter optimization**: Automate parameter tuning
5. **Risk management**: Add stop-loss and take-profit levels

## Troubleshooting

### "KiteConnect not initialized"
- Check ZERODHA_API_KEY and ZERODHA_ACCESS_TOKEN in `.env`
- Ensure your access token is still valid

### "Discord webhook URL not configured"
- Add DISCORD_WEBHOOK_URL to `.env`
- Test webhook URL by visiting it in browser

### No data returned
- Check date range in `config.py`
- Verify Zerodha credentials have market data access

## License

MIT License - Feel free to modify and use!

## Support

For issues or questions:
1. Check the console output for error messages
2. Review backtest parameters
3. Verify API credentials
4. Check Discord webhook connectivity

---

Happy trading! 📈
