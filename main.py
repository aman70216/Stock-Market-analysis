from data_fetcher import fetch_nifty50_list, get_all_stock_data
from analyzer import analyze_momentum
import pandas as pd

def main():
    print("📊 Fetching NIFTY 50 data...")
    nifty_list = fetch_nifty50_list()
    print(f"✅ Fetched {len(nifty_list)} companies from NSE.\n")

    print("⬇️ Downloading recent price data (using Yahoo Finance)...")
    all_data = get_all_stock_data(nifty_list)
    if not all_data:
        print("⚠️ No data fetched. Please check your internet or Yahoo Finance rate limit.")
        return
    print(f"✅ Downloaded recent data for {len(all_data)} stocks.\n")

    print("📈 Analyzing momentum trends...")
    stock_df, sector_df = analyze_momentum(all_data)

    print("\n🏆 Top 3 Performing Sectors:")
    print(sector_df.head(3).to_string(index=False))

    print("\n💾 Saving results...")
    stock_df.to_csv("stocks_momentum.csv", index=False)
    sector_df.to_csv("sectors_momentum.csv", index=False)
    print("✅ Results saved as 'stocks_momentum.csv' and 'sectors_momentum.csv'.")

if __name__ == "__main__":
    pd.set_option('display.max_columns', None)
    main()
