import pandas as pd

def percent_change(df):
    """Calculate % change over the given period."""
    if len(df) < 2:
        return None
    first = df["Close"].iloc[0]
    last = df["Close"].iloc[-1]
    return ((last - first) / first) * 100
