import requests
import json
from datetime import datetime
from config import DISCORD_WEBHOOK_URL


class DiscordNotifier:
    def __init__(self, webhook_url=None):
        self.webhook_url = webhook_url or DISCORD_WEBHOOK_URL
        self.enabled = bool(self.webhook_url and 'webhooks' in self.webhook_url)

    def send_message(self, title, description, color=0x0099FF, fields=None):
        """Send an embed message to Discord"""
        if not self.enabled:
            return True  # Silent success if Discord not configured

        embed = {
            "title": title,
            "description": description,
            "color": color,
            "timestamp": datetime.utcnow().isoformat(),
        }

        if fields:
            embed["fields"] = fields

        payload = {"embeds": [embed]}

        try:
            response = requests.post(self.webhook_url, json=payload, timeout=10)
            response.raise_for_status()
            return True
        except Exception as e:
            print(f"⚠ Discord notification skipped: {e}")
            return False

    def notify_trade_signal(self, strategy_name, signal_type, price, indicators):
        """Notify about a buy/sell signal"""
        color = 0x00FF00 if signal_type == "BUY" else 0xFF0000
        fields = [
            {"name": "Strategy", "value": strategy_name, "inline": True},
            {"name": "Signal", "value": signal_type, "inline": True},
            {"name": "Price", "value": f"₹{price:.2f}", "inline": True},
        ]

        for key, value in indicators.items():
            fields.append(
                {"name": key, "value": f"{value:.2f}", "inline": True}
            )

        return self.send_message(
            title=f"📊 {signal_type} Signal - {strategy_name}",
            description=f"NIFTY50 is at ₹{price:.2f}",
            color=color,
            fields=fields,
        )

    def notify_trade_execution(self, side, quantity, entry_price, exit_price=None, pnl=None):
        """Notify about executed trade"""
        if exit_price:
            color = 0x00FF00 if pnl >= 0 else 0xFF0000
            status = "CLOSED"
        else:
            color = 0xFFFF00
            status = f"{side} POSITION OPENED"

        fields = [
            {"name": "Side", "value": side, "inline": True},
            {"name": "Quantity", "value": str(quantity), "inline": True},
            {"name": "Entry Price", "value": f"₹{entry_price:.2f}", "inline": True},
        ]

        if exit_price:
            fields.append(
                {"name": "Exit Price", "value": f"₹{exit_price:.2f}", "inline": True}
            )
            fields.append(
                {"name": "P&L", "value": f"₹{pnl:.2f}", "inline": True}
            )

        return self.send_message(
            title=f"💰 Trade {status}",
            description=f"Trade execution at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            color=color,
            fields=fields,
        )

    def notify_backtest_summary(self, total_trades, wins, losses, net_pnl, win_rate):
        """Notify about backtest results"""
        fields = [
            {"name": "Total Trades", "value": str(total_trades), "inline": True},
            {"name": "Wins", "value": str(wins), "inline": True},
            {"name": "Losses", "value": str(losses), "inline": True},
            {"name": "Win Rate", "value": f"{win_rate:.2f}%", "inline": True},
            {"name": "Net P&L", "value": f"₹{net_pnl:.2f}", "inline": True},
        ]

        color = 0x00FF00 if net_pnl >= 0 else 0xFF0000

        return self.send_message(
            title="📈 Backtest Summary",
            description="Backtest completed successfully",
            color=color,
            fields=fields,
        )
