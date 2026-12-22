#!/usr/bin/env python3
"""
Test script to verify NIFTY50 Strategy Tester setup
Run this to check if all dependencies and credentials are configured
"""

import os
import sys
from pathlib import Path

def test_imports():
    """Test if all required packages are installed"""
    print("[*] Testing imports...")

    packages = [
        ("pandas", "Data analysis"),
        ("numpy", "Numerical computing"),
        ("requests", "HTTP requests"),
        ("dotenv", "Environment variables"),
        ("kiteconnect", "Zerodha API"),
    ]

    all_ok = True
    for package, description in packages:
        try:
            __import__(package)
            print(f"  [+] {package:20} ({description})")
        except ImportError:
            print(f"  [-] {package:20} - NOT INSTALLED")
            all_ok = False

    return all_ok


def test_environment():
    """Test if environment variables are configured"""
    print("\n[*] Testing environment configuration...")

    from dotenv import load_dotenv
    load_dotenv()

    required_vars = [
        ("ZERODHA_API_KEY", "Zerodha API Key"),
        ("ZERODHA_ACCESS_TOKEN", "Zerodha Access Token"),
        ("DISCORD_WEBHOOK_URL", "Discord Webhook URL"),
    ]

    missing = []
    for var, description in required_vars:
        value = os.getenv(var)
        if value and value != f"your_{var.lower()}_here":
            print(f"  [+] {description:30} configured")
        else:
            print(f"  [-] {description:30} NOT configured")
            missing.append(var)

    return len(missing) == 0, missing


def test_project_structure():
    """Test if all required files exist"""
    print("\n[*] Testing project structure...")

    required_files = [
        "config.py",
        "data_fetcher.py",
        "strategies.py",
        "backtester.py",
        "notifier.py",
        "main.py",
        "requirements.txt",
        ".env",
    ]

    base_dir = Path(__file__).parent
    all_ok = True

    for file in required_files:
        file_path = base_dir / file
        if file_path.exists():
            print(f"  [+] {file}")
        else:
            print(f"  [-] {file:30} - MISSING")
            if file == ".env":
                print(f"      → Copy .env.example to .env and fill in your credentials")
            all_ok = False

    return all_ok


def test_zerodha_connection():
    """Test connection to Zerodha API"""
    print("\n[*] Testing Zerodha connection...")

    try:
        from kiteconnect import KiteConnect
        from dotenv import load_dotenv

        load_dotenv()

        api_key = os.getenv("ZERODHA_API_KEY")
        access_token = os.getenv("ZERODHA_ACCESS_TOKEN")

        if not api_key or api_key == "your_api_key_here":
            print("  [!] Zerodha API Key not configured")
            return False

        try:
            kite = KiteConnect(api_key=api_key)
            kite.set_access_token(access_token)

            # Try to get profile (simple test)
            profile = kite.profile()
            print(f"  [+] Connected to Zerodha as {profile['user_id']}")
            return True
        except Exception as e:
            print(f"  [-] Connection failed: {str(e)[:60]}...")
            return False

    except Exception as e:
        print(f"  [-] Error: {e}")
        return False


def test_discord_webhook():
    """Test Discord webhook"""
    print("\n[*] Testing Discord webhook...")

    try:
        import requests
        from dotenv import load_dotenv

        load_dotenv()

        webhook_url = os.getenv("DISCORD_WEBHOOK_URL")

        if not webhook_url or webhook_url == "your_webhook_url_here":
            print("  [!] Discord webhook URL not configured")
            return False

        # Send test message
        payload = {
            "embeds": [{
                "title": "🧪 Test Message",
                "description": "NIFTY50 Strategy Tester is configured correctly!",
                "color": 0x00FF00,
            }]
        }

        response = requests.post(webhook_url, json=payload, timeout=5)

        if response.status_code == 204:
            print("  [+] Discord webhook working - test message sent!")
            return True
        else:
            print(f"  [-] Discord webhook returned {response.status_code}")
            return False

    except Exception as e:
        print(f"  [-] Error: {e}")
        return False


def test_strategies():
    """Test if strategies can be initialized"""
    print("\n[*] Testing strategies...")

    try:
        from strategies import MovingAverageCrossover, RSIStrategy

        strategies_to_test = [
            ("MovingAverageCrossover", MovingAverageCrossover(20, 50)),
            ("RSIStrategy", RSIStrategy(14, 70, 30)),
        ]

        for name, strategy in strategies_to_test:
            print(f"  [+] {name} initialized")

        return True
    except Exception as e:
        print(f"  [-] Error: {e}")
        return False


def main():
    """Run all tests"""
    print("\n" + "=" * 60)
    print("NIFTY50 STRATEGY TESTER - SETUP VERIFICATION")
    print("=" * 60)

    results = {
        "Dependencies": test_imports(),
        "Project Structure": test_project_structure(),
        "Strategies": test_strategies(),
        "Environment": test_environment()[0],
        "Zerodha Connection": test_zerodha_connection(),
        "Discord Webhook": test_discord_webhook(),
    }

    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)

    for test_name, passed in results.items():
        status = "[PASS]" if passed else "[FAIL]"
        print(f"{test_name:30} {status}")

    all_passed = all(results.values())

    print("=" * 60)
    if all_passed:
        print("[+] All checks passed! You're ready to run: python main.py")
    else:
        print("[-] Some checks failed. See above for details.")
        print("\nNext steps:")
        print("  1. Install missing packages: pip install -r requirements.txt")
        print("  2. Copy .env.example to .env: cp .env.example .env")
        print("  3. Edit .env with your Zerodha and Discord credentials")
        print("  4. Run this test again to verify")
        sys.exit(1)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nTest interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n[ERROR] Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
