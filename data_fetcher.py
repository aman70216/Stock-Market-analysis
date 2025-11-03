import pandas as pd
import requests
import yfinance as yf
import time

# NSE API endpoint for NIFTY 50 data
NSE_API_URL = "https://www.nseindia.com/api/equity-stockIndices?index=NIFTY%2050"


def fetch_nifty50_list():
    """Fetch NIFTY 50 company list (Company, Symbol, Industry) from NSE India API."""
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
        "Accept-Language": "en-US,en;q=0.9",
        "Referer": "https://www.nseindia.com/",
    }

    response = requests.get(NSE_API_URL, headers=headers, timeout=15)
    if response.status_code != 200:
        raise Exception(f"Failed to fetch NIFTY 50 list. Status code: {response.status_code}")

    data = response.json()
    df = pd.DataFrame(data["data"])

    # Debugging info (optional)
    print("Available columns from NSE API:", df.columns.tolist())

    # Pick only useful columns if available
    possible_cols = ["symbol", "identifier", "industry", "lastPrice", "meta"]
    cols = [c for c in possible_cols if c in df.columns]
    df = df[cols]

    # Rename columns for consistency
    rename_map = {
        "symbol": "Symbol",
        "identifier": "Company",
        "industry": "Industry",
        "lastPrice": "LastPrice"
    }
    df.rename(columns=rename_map, inplace=True)

    # If 'Industry' column not found, fill it
    if "Industry" not in df.columns:
        df["Industry"] = "Unknown"

    print(f"✅ Fetched {len(df)} companies from NSE.")
    return df[["Company", "Symbol", "Industry"]]


def get_all_stock_data(nifty_df):
    """
    Download recent stock price data for each NIFTY 50 company using Yahoo Finance.
    Returns a dictionary of DataFrames {symbol: price_data}.
    """
    all_data = {}
    print("\n📥 Downloading historical price data...")

    for i, row in nifty_df.iterrows():
        symbol = row["Symbol"]
        yahoo_symbol = f"{symbol}.NS"
        try:
            data = yf.download(yahoo_symbol, period="3mo", interval="1d", progress=False)
            if not data.empty:
                data["Symbol"] = symbol
                all_data[symbol] = data
                print(f"✅ {symbol} fetched ({len(data)} rows)")
            else:
                print(f"⚠️ No data found for {symbol}")
        except Exception as e:
            print(f"❌ Error fetching {symbol}: {e}")
        time.sleep(1)  # delay to avoid Yahoo rate limiting

    print("\n✅ All stock data fetched successfully!")
    return all_data
