#!/usr/bin/env python3
"""
Get Zerodha Access Token using OAuth flow
Run this once to get access token, then add it to .env
"""

from kiteconnect import KiteConnect
from config import ZERODHA_API_KEY, ZERODHA_API_SECRET
import webbrowser

def get_access_token():
    """Get access token through OAuth flow"""

    if not ZERODHA_API_KEY:
        print("❌ ZERODHA_API_KEY not configured in .env")
        return

    if not ZERODHA_API_SECRET:
        print("❌ ZERODHA_API_SECRET not configured in .env")
        print("   Add it to .env from Zerodha developer portal")
        return

    kite = KiteConnect(api_key=ZERODHA_API_KEY)

    # Step 1: Get login URL
    login_url = kite.login_url()
    print("\n" + "="*60)
    print("ZERODHA ACCESS TOKEN GENERATOR")
    print("="*60)
    print("\n1. Opening Zerodha login page...")
    print(f"\n   URL: {login_url}")

    # Open browser
    webbrowser.open(login_url)

    print("\n2. After login, you'll be redirected to a URL like:")
    print("   https://127.0.0.1/?request_token=XXXXXX&action=login&status=success")

    request_token = input("\n3. Enter the REQUEST TOKEN from the URL (between '=' and '&'): ").strip()

    if not request_token:
        print("❌ No request token provided")
        return

    try:
        # Step 2: Get access token using request token and API secret
        data = kite.generate_session(request_token, api_secret=ZERODHA_API_SECRET)

        access_token = data["access_token"]
        user_id = data["user_id"]

        print("\n" + "="*60)
        print("✓ SUCCESS! Here are your tokens:")
        print("="*60)
        print(f"\nAccess Token: {access_token}")
        print(f"User ID: {user_id}")
        print(f"User Name: {data.get('user_name', 'N/A')}")

        print("\n" + "="*60)
        print("Add these to your .env file:")
        print("="*60)
        print(f"ZERODHA_ACCESS_TOKEN={access_token}")
        print(f"ZERODHA_USER_ID={user_id}")

        print("\n✓ Then run: python test_setup.py")

        return access_token

    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\nMake sure:")
        print("  1. API Key and API Secret are correct")
        print("  2. Request token is valid (they expire quickly)")
        print("  3. You copied the request token correctly")


if __name__ == "__main__":
    get_access_token()
