import pandas as pd

def analyze_momentum(all_data, last_n_sessions=5):
    """
    all_data: dict {symbol: DataFrame} where each df has Date index and columns: Open,High,Low,Close,Volume,Symbol,Sector
    Returns: (stocks_df, sector_df)
    """
    rows = []
    for symbol, df in all_data.items():
        # ensure chronological ascending order
        df = df.sort_index()
        closes = df['Close'].dropna()
        if len(closes) < 2:
            continue
        # take last_n_sessions closes
        closes_n = closes.iloc[-last_n_sessions:] if len(closes) >= last_n_sessions else closes
        if len(closes_n) < 2:
            continue
        first_close = float(closes_n.iloc[0])
        last_close = float(closes_n.iloc[-1])
        pct_change = (last_close / first_close - 1.0) * 100.0

        # metadata
        company = df['Symbol'].iloc[-1] if 'Symbol' in df.columns else symbol
        sector = df['Sector'].iloc[-1] if 'Sector' in df.columns else "Unknown"
        first_date = closes_n.index[0].strftime("%Y-%m-%d")
        last_date = closes_n.index[-1].strftime("%Y-%m-%d")

        rows.append({
            "Company": company,
            "Symbol": symbol,
            "Sector": sector,
            "FirstDate": first_date,
            "LastDate": last_date,
            "FirstClose": first_close,
            "LastClose": last_close,
            "PctChange_5sessions": pct_change
        })

    stocks_df = pd.DataFrame(rows)
    if stocks_df.empty:
        return stocks_df, pd.DataFrame()

    # drop NaNs and sort
    stocks_df = stocks_df.dropna(subset=["PctChange_5sessions"]).sort_values("PctChange_5sessions", ascending=False)

    # sector aggregation
    sector_stats = (
        stocks_df.groupby("Sector", dropna=False)["PctChange_5sessions"]
        .agg(["count", "mean"])
        .reset_index()
        .rename(columns={"mean": "AvgPctChange", "count": "StockCount"})
        .sort_values("AvgPctChange", ascending=False)
        .reset_index(drop=True)
    )

    # save CSVs
    stocks_df.to_csv("stocks_momentum.csv", index=False)
    sector_stats.to_csv("sectors_momentum.csv", index=False)

    return stocks_df, sector_stats
