#!/usr/bin/env python3
"""
NIFTY50 Strategy Tester - Unified Launcher
Runs the complete service: Web UI + Backtest + Live Trading
"""

import subprocess
import sys
import os
import webbrowser
import time
from pathlib import Path

def print_banner():
    """Print welcome banner"""
    print("\n" + "="*70)
    print("🚀 NIFTY50 STRATEGY TESTER - UNIFIED SERVICE")
    print("="*70)
    print()

def check_dependencies():
    """Verify all dependencies are installed"""
    print("[1/4] Checking dependencies...")

    required_packages = [
        'streamlit',
        'plotly',
        'kiteconnect',
        'pandas',
        'numpy',
        'requests',
        'dotenv'
    ]

    missing = []
    for package in required_packages:
        try:
            __import__(package)
            print(f"      ✓ {package}")
        except ImportError:
            print(f"      ✗ {package} - MISSING")
            missing.append(package)

    if missing:
        print(f"\n❌ Missing packages: {', '.join(missing)}")
        print(f"\nInstall with:")
        print(f"   python -m pip install {' '.join(missing)}")
        return False

    print("\n✓ All dependencies installed\n")
    return True

def verify_config():
    """Verify .env configuration"""
    print("[2/4] Verifying configuration...")

    env_file = Path(".env")
    if not env_file.exists():
        print("      ✗ .env file not found")
        return False

    try:
        from dotenv import load_dotenv
        load_dotenv()

        from config import ZERODHA_API_KEY, DISCORD_WEBHOOK_URL

        if ZERODHA_API_KEY and ZERODHA_API_KEY != 'your_api_key':
            print("      ✓ Zerodha API Key configured")
        else:
            print("      ⚠ Zerodha API Key not configured")

        if DISCORD_WEBHOOK_URL and 'webhooks' in DISCORD_WEBHOOK_URL:
            print("      ✓ Discord Webhook configured")
        else:
            print("      ⚠ Discord Webhook not configured")

        print("\n✓ Configuration verified\n")
        return True

    except Exception as e:
        print(f"      ✗ Error: {e}")
        return False

def start_web_service():
    """Start Streamlit web app"""
    print("[3/4] Starting web service...")
    print("      🌐 Launching at http://localhost:8501\n")

    try:
        # Set environment variables to skip Streamlit config
        env = os.environ.copy()
        env['STREAMLIT_BROWSER_GATHER_USAGE_STATS'] = 'false'
        env['STREAMLIT_SERVER_HEADLESS'] = 'true'

        # Start Streamlit
        subprocess.Popen([
            sys.executable,
            "-m",
            "streamlit",
            "run",
            "app.py",
            "--logger.level=warning",
            "--client.showErrorDetails=false"
        ], env=env)

        # Wait for app to start
        time.sleep(3)

        # Open browser
        try:
            webbrowser.open('http://localhost:8501')
        except:
            pass

        print("      ✓ Web service started")
        return True

    except Exception as e:
        print(f"      ✗ Error: {e}")
        return False

def print_welcome_message():
    """Print welcome and usage instructions"""
    print("\n" + "="*70)
    print("✅ NIFTY50 STRATEGY TESTER IS RUNNING")
    print("="*70)
    print()
    print("🌐 Web Dashboard: http://localhost:8501")
    print()
    print("📋 Available Features:")
    print("   • 📊 Backtest strategies")
    print("   • 📈 View performance metrics")
    print("   • 💹 Live market data")
    print("   • 🔔 Discord notifications")
    print("   • 📉 Equity curve analysis")
    print()
    print("🎯 Quick Start:")
    print("   1. Open http://localhost:8501 in your browser")
    print("   2. Select a strategy from the sidebar")
    print("   3. Configure backtest parameters")
    print("   4. Click 'Run Backtest'")
    print("   5. View results and analysis")
    print()
    print("💡 Tips:")
    print("   • Press Ctrl+C to stop the service")
    print("   • Check terminal for detailed logs")
    print("   • Discord alerts for completed backtests")
    print()
    print("="*70)
    print()

def main():
    """Main launcher"""
    try:
        print_banner()

        # Check dependencies
        if not check_dependencies():
            sys.exit(1)

        # Verify configuration
        if not verify_config():
            print("⚠️  Configuration incomplete but service can still run")
            print("   Add .env credentials for full functionality\n")

        # Start services
        print("[4/4] Starting services...")
        if not start_web_service():
            sys.exit(1)

        print_welcome_message()

        # Keep running
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print("\n" + "="*70)
            print("🛑 Service stopped by user")
            print("="*70 + "\n")
            sys.exit(0)

    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()
