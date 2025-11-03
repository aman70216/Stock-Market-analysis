import pandas as pd

def analyze_momentum(all_data):
    """Compute % change for each stock and sector averages."""
    stock_frames = []

    for df in all_data:
        df = df.copy()
        df["Return_%"] = ((df["Close"] - df["Close"].iloc[0]) / df["Close"].iloc[0]) * 100
        latest = df.iloc[-1][["Symbol", "Industry", "Return_%"]]
        stock_frames.append(latest)

    stock_df = pd.DataFrame(stock_frames)
    stock_df = stock_df.sort_values(by="Return_%", ascending=False)

    sector_df = (
        stock_df.groupby("Industry")["Return_%"]
        .mean()
        .reset_index()
        .sort_values(by="Return_%", ascending=False)
    )

    return stock_df, sector_df
