import pandas as pd
import requests
import yfinance as yf
import time

# NSE API endpoint for NIFTY 50 data
NSE_API_URL = "https://www.nseindia.com/api/equity-stockIndices?index=NIFTY%2050"


def _get_sector_from_yahoo(symbol):
    """Try to get sector/industry using yfinance as fallback."""
    try:
        t = yf.Ticker(symbol if symbol.endswith(".NS") else f"{symbol}.NS")
        info = t.info
        # prefer 'sector', else try 'industry'
        sector = info.get("sector") or info.get("industry")
        if sector:
            return sector
    except Exception:
        pass
    return None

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
    all_data = {}
    print("\n📥 Downloading historical price data...")

    for i, row in nifty_df.iterrows():
        symbol = row["Symbol"]
        yahoo_symbol = f"{symbol}.NS"
        try:
            data = yf.download(yahoo_symbol, period="20d", interval="1d", progress=False)
            if data.empty:
                print(f"⚠️ No price data for {symbol}")
                continue

            # keep OHLCV + attach symbol + determine sector
            data = data[['Open','High','Low','Close','Volume']].dropna()
            data["Symbol"] = symbol

            # try to get sector from row if present, else fallback to Yahoo
            sector = row.get("Industry") if 'Industry' in row.index else None
            if not sector or sector in (None, 'Unknown', ''):
                sector = _get_sector_from_yahoo(symbol)
            data["Sector"] = sector or "Unknown"

            all_data[symbol] = data
            print(f"✅ {symbol} fetched ({len(data)} rows) sector={data['Sector'].iloc[-1]}")
        except Exception as e:
            print(f"❌ Error fetching {symbol}: {e}")
        time.sleep(0.6)  # polite delay
    return all_data
