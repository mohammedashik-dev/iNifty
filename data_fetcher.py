import pandas as pd
import requests
from datetime import datetime, timedelta
from kiteconnect import KiteConnect
from config import ZERODHA_API_KEY, ZERODHA_ACCESS_TOKEN


class DataFetcher:
    def __init__(self):
        self.kite = None
        self._init_kite()

    def _init_kite(self):
        """Initialize KiteConnect if credentials available"""
        if ZERODHA_API_KEY:
            try:
                self.kite = KiteConnect(api_key=ZERODHA_API_KEY)

                # If access token is provided, use it directly
                if ZERODHA_ACCESS_TOKEN:
                    self.kite.set_access_token(ZERODHA_ACCESS_TOKEN)
                    print("✓ KiteConnect initialized with access token")
                else:
                    # Otherwise, generate login URL for OAuth flow
                    login_url = self.kite.login_url()
                    print(f"⚠ No access token. Please visit: {login_url}")
                    print("   Then run: python get_access_token.py")

            except Exception as e:
                print(f"⚠ KiteConnect initialization failed: {e}")

    def get_nifty_instruments(self):
        """Get list of NIFTY50 instruments from KiteConnect"""
        try:
            if not self.kite:
                return []

            instruments = self.kite.instruments(exchange="NSE")
            nifty_stocks = [
                i for i in instruments
                if i.get("segment") == "NSE" and i.get("index_token")
            ]
            return nifty_stocks
        except Exception as e:
            print(f"Error fetching instruments: {e}")
            return []

    def fetch_historical_data(
        self, instrument_token, from_date, to_date, interval="15minute"
    ):
        """
        Fetch historical data from KiteConnect
        interval: '1minute', '5minute', '15minute', '30minute', '60minute', 'day'
        """
        try:
            if not self.kite:
                raise Exception("KiteConnect not initialized")

            data = self.kite.historical_data(
                instrument_token=instrument_token,
                from_date=from_date,
                to_date=to_date,
                interval=interval,
            )

            df = pd.DataFrame(data)
            df["date"] = pd.to_datetime(df["date"])
            df = df.sort_values("date").reset_index(drop=True)

            return df
        except Exception as e:
            print(f"Error fetching historical data: {e}")
            return None

    def fetch_nifty_index_data(self, from_date, to_date, interval="15minute"):
        """Fetch NIFTY50 index data"""
        nifty_token = 256265099  # NIFTY50 token in KiteConnect

        try:
            if self.kite:
                return self.fetch_historical_data(
                    nifty_token, from_date, to_date, interval
                )
        except Exception as e:
            print(f"Error fetching NIFTY data: {e}")

        # Fallback to free data source
        return self._fetch_nifty_fallback(from_date, to_date)

    def _fetch_nifty_fallback(self, from_date, to_date):
        """Fallback: fetch NIFTY data from free sources"""
        try:
            # Using Yahoo Finance as fallback (requires yfinance)
            # For now, return sample structure
            print("⚠ Using fallback data source (would need yfinance installed)")
            return None
        except Exception as e:
            print(f"Fallback data fetch failed: {e}")
            return None

    def get_live_quote(self, instrument_token):
        """Get live quote for an instrument"""
        try:
            if not self.kite:
                raise Exception("KiteConnect not initialized")

            quote = self.kite.quote(instrument_tokens=[instrument_token])
            return quote[instrument_token] if instrument_token in quote else None
        except Exception as e:
            print(f"Error fetching live quote: {e}")
            return None

    def get_multiple_quotes(self, instrument_tokens):
        """Get live quotes for multiple instruments"""
        try:
            if not self.kite:
                raise Exception("KiteConnect not initialized")

            quotes = self.kite.quote(instrument_tokens=instrument_tokens)
            return quotes
        except Exception as e:
            print(f"Error fetching multiple quotes: {e}")
            return {}


class DataCleaner:
    @staticmethod
    def clean_ohlc_data(df):
        """Clean and prepare OHLC data for analysis"""
        df = df.copy()

        # Ensure required columns exist
        required_cols = ["open", "high", "low", "close", "volume"]
        for col in required_cols:
            if col not in df.columns:
                raise ValueError(f"Missing required column: {col}")

        # Remove duplicates
        df = df.drop_duplicates(subset=["date"], keep="last")

        # Handle missing values
        df = df.ffill()

        # Convert to numeric types
        for col in required_cols:
            df[col] = pd.to_numeric(df[col], errors="coerce")

        return df

    @staticmethod
    def add_volume_analysis(df):
        """Add volume-based analysis columns"""
        df = df.copy()
        df["volume_sma"] = df["volume"].rolling(window=20).mean()
        df["volume_ratio"] = df["volume"] / df["volume_sma"]
        return df
