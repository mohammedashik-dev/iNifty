#!/usr/bin/env python3
"""
Automated Zerodha authentication - generates and saves access token
"""

from kiteconnect import KiteConnect
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import webbrowser
import threading
import time
from config import ZERODHA_API_KEY, ZERODHA_API_SECRET
import os


class CallbackHandler(BaseHTTPRequestHandler):
    """Handle OAuth callback"""
    request_token = None

    def do_GET(self):
        """Handle GET request with request token"""
        # Parse URL and extract request token
        query_components = parse_qs(urlparse(self.path).query)

        if 'request_token' in query_components:
            CallbackHandler.request_token = query_components['request_token'][0]

            # Send success response
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            message = """
            <html>
            <body style="font-family: Arial; text-align: center; margin-top: 50px;">
            <h1>✓ Authentication Successful!</h1>
            <p>Your access token has been generated and saved.</p>
            <p>You can close this window and return to the terminal.</p>
            </body>
            </html>
            """
            self.wfile.write(message.encode())
        else:
            self.send_response(400)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            self.wfile.write(b"<h1>Error: No request token received</h1>")

    def log_message(self, format, *args):
        """Suppress logging"""
        pass


def setup_callback_server():
    """Start local server to receive OAuth callback"""
    server = HTTPServer(('127.0.0.1', 8080), CallbackHandler)
    thread = threading.Thread(target=server.serve_forever)
    thread.daemon = True
    thread.start()
    return server


def get_access_token_automated():
    """Automated access token generation"""

    print("\n" + "="*70)
    print("ZERODHA AUTOMATED AUTHENTICATION")
    print("="*70)

    # Validate credentials
    if not ZERODHA_API_KEY:
        print("❌ ZERODHA_API_KEY not configured in .env")
        return False

    if not ZERODHA_API_SECRET:
        print("❌ ZERODHA_API_SECRET not configured in .env")
        return False

    print("\n[1/5] Starting authentication server...")
    server = setup_callback_server()
    print("      ✓ Server listening on http://127.0.0.1:8080")

    # Initialize KiteConnect
    print("\n[2/5] Initializing Zerodha API...")
    kite = KiteConnect(api_key=ZERODHA_API_KEY)
    login_url = kite.login_url()
    print(f"      ✓ Ready to authenticate")

    # Open browser
    print("\n[3/5] Opening Zerodha login page...")
    print(f"      URL: {login_url}")
    try:
        webbrowser.open(login_url)
        print("      ✓ Browser opened (if not, visit the URL above)")
    except:
        print(f"      ⚠ Please visit: {login_url}")

    # Wait for callback
    print("\n[4/5] Waiting for authentication (timeout in 2 minutes)...")
    start_time = time.time()
    timeout = 120  # 2 minutes

    while CallbackHandler.request_token is None:
        if time.time() - start_time > timeout:
            print("      ❌ Timeout: No response received")
            server.shutdown()
            return False
        time.sleep(0.5)

    request_token = CallbackHandler.request_token
    print(f"      ✓ Authentication successful!")
    print(f"      Request token: {request_token[:20]}...")

    # Exchange request token for access token
    print("\n[5/5] Generating access token...")
    try:
        data = kite.generate_session(request_token, api_secret=ZERODHA_API_SECRET)

        access_token = data["access_token"]
        user_id = data["user_id"]

        print(f"      ✓ Access token generated")

        # Save to .env
        print("\n" + "="*70)
        print("SAVING CREDENTIALS")
        print("="*70)

        env_file = ".env"

        # Read current .env
        env_content = ""
        if os.path.exists(env_file):
            with open(env_file, 'r') as f:
                env_content = f.read()

        # Update or add access token
        if "ZERODHA_ACCESS_TOKEN=" in env_content:
            env_content = env_content.split("ZERODHA_ACCESS_TOKEN=")[0] + f"ZERODHA_ACCESS_TOKEN={access_token}\n"
        else:
            env_content += f"\nZERODHA_ACCESS_TOKEN={access_token}\n"

        # Update or add user ID
        if "ZERODHA_USER_ID=" in env_content:
            lines = env_content.split('\n')
            for i, line in enumerate(lines):
                if line.startswith("ZERODHA_USER_ID="):
                    lines[i] = f"ZERODHA_USER_ID={user_id}"
            env_content = '\n'.join(lines)
        else:
            env_content += f"ZERODHA_USER_ID={user_id}\n"

        # Write back to .env
        with open(env_file, 'w') as f:
            f.write(env_content)

        print(f"\n✓ Credentials saved to .env")
        print(f"\n  Access Token: {access_token[:30]}...")
        print(f"  User ID: {user_id}")

        server.shutdown()

        return True

    except Exception as e:
        print(f"      ❌ Error: {e}")
        server.shutdown()
        return False


if __name__ == "__main__":
    try:
        success = get_access_token_automated()

        if success:
            print("\n" + "="*70)
            print("✓ AUTHENTICATION COMPLETE!")
            print("="*70)
            print("\nNext steps:")
            print("  1. Run: python test_setup.py")
            print("  2. Run: python main.py")
            print("="*70 + "\n")
        else:
            print("\n❌ Authentication failed. Please try again.")
            print("   Make sure you completed the login in your browser.\n")

    except KeyboardInterrupt:
        print("\n\nAuthentication cancelled by user")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
