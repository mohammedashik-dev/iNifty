#!/usr/bin/env python3
"""
NIFTY50 Strategy Tester - Flask Web Portal
Simple web interface for backtesting
"""

from flask import Flask, render_template, request, jsonify
from datetime import datetime, timedelta
import pandas as pd
import json
from data_fetcher import DataCleaner
from strategies import MovingAverageCrossover, RSIStrategy, CombinedStrategy
from backtester import Backtester
from notifier import DiscordNotifier
from config import INITIAL_CAPITAL, POSITION_SIZE

app = Flask(__name__)
app.config['JSON_SORT_KEYS'] = False

# Store results in session
results = {}

@app.route('/')
def index():
    """Main page"""
    return render_template('index.html')

@app.route('/api/backtest', methods=['POST'])
def backtest():
    """Run backtest"""
    try:
        data = request.json

        strategy_type = data.get('strategy', 'ma_crossover')
        days_back = int(data.get('days_back', 365))
        initial_capital = float(data.get('initial_capital', INITIAL_CAPITAL))

        start_date = datetime.now() - timedelta(days=days_back)
        end_date = datetime.now()

        # Generate sample data
        dates = pd.date_range(start=start_date, end=end_date, freq="15min")
        close_prices = [75000]
        for i in range(1, len(dates)):
            change = (5000 * (i / len(dates)) + 50 * ((-1) ** i) * (i % 50))
            close_prices.append(close_prices[-1] + change)

        df = pd.DataFrame({
            "date": dates,
            "open": close_prices,
            "high": close_prices,
            "low": close_prices,
            "close": close_prices,
            "volume": [1000000] * len(dates),
        })

        df["high"] = df["close"] + (df["close"] * 0.002)
        df["low"] = df["close"] - (df["close"] * 0.002)
        df["open"] = df["close"].shift(1).fillna(df["close"])

        # Clean data
        df = DataCleaner.clean_ohlc_data(df)
        df = DataCleaner.add_volume_analysis(df)

        # Create strategy
        if strategy_type == 'ma_crossover':
            fast = int(data.get('fast_period', 20))
            slow = int(data.get('slow_period', 50))
            strategy = MovingAverageCrossover(fast, slow)
        elif strategy_type == 'rsi':
            period = int(data.get('rsi_period', 14))
            overbought = int(data.get('overbought', 70))
            oversold = int(data.get('oversold', 30))
            strategy = RSIStrategy(period, overbought, oversold)
        else:  # combined
            strategies = [
                MovingAverageCrossover(20, 50),
                RSIStrategy(14, 70, 30)
            ]
            strategy = CombinedStrategy(strategies)

        # Run backtest
        backtester = Backtester(
            initial_capital=initial_capital,
            position_size_percent=POSITION_SIZE
        )
        report = backtester.run(df, strategy)

        # Prepare response
        equity_data = report['equity_curve'].to_dict('records')

        response = {
            'success': True,
            'strategy_name': report['strategy_name'],
            'initial_capital': report['initial_capital'],
            'final_capital': round(report['final_capital'], 2),
            'total_pnl': round(report['total_pnl'], 2),
            'total_returns_percent': round(report['total_returns_percent'], 2),
            'total_trades': report['total_trades'],
            'winning_trades': report['winning_trades'],
            'losing_trades': report['losing_trades'],
            'win_rate': round(report['win_rate'], 2),
            'avg_win': round(report['avg_win'], 2),
            'avg_loss': round(report['avg_loss'], 2),
            'profit_factor': round(report['profit_factor'], 2),
            'sharpe_ratio': round(report['sharpe_ratio'], 4) if not pd.isna(report['sharpe_ratio']) else 0,
            'equity_curve': equity_data
        }

        # Send Discord notification
        try:
            notifier = DiscordNotifier()
            notifier.notify_backtest_summary(
                total_trades=report['total_trades'],
                wins=report['winning_trades'],
                losses=report['losing_trades'],
                net_pnl=report['total_pnl'],
                win_rate=report['win_rate']
            )
        except:
            pass

        return jsonify(response)

    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/status')
def status():
    """Get system status"""
    try:
        from config import ZERODHA_API_KEY, DISCORD_WEBHOOK_URL

        zerodha_ok = bool(ZERODHA_API_KEY and ZERODHA_API_KEY != 'your_api_key')
        discord_ok = bool(DISCORD_WEBHOOK_URL and 'webhooks' in DISCORD_WEBHOOK_URL)

        return jsonify({
            'zerodha': 'Configured' if zerodha_ok else 'Not Configured',
            'discord': 'Configured' if discord_ok else 'Not Configured',
            'strategies': ['MA Crossover', 'RSI', 'Combined'],
            'status': 'Ready'
        })
    except:
        return jsonify({'error': 'Error checking status'}), 400

if __name__ == '__main__':
    print("\n" + "="*70)
    print("🌐 NIFTY50 STRATEGY TESTER - WEB PORTAL")
    print("="*70)
    print("\n🚀 Starting web server...")
    print("   URL: http://localhost:5000")
    print("\n   Open your browser and go to:")
    print("   http://localhost:5000")
    print("\n   Press Ctrl+C to stop\n")

    import os
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=False, host='0.0.0.0', port=port)
