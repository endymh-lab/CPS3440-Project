"""Load and prepare NVDA price data."""
import pandas as pd


def load_prices(csv_path, start=None, end=None, price_col=None):
    """Read a price CSV. Returns (dates, prices) sorted by date.

    Column names are matched case-insensitively. Uses 'Close' by default.
    start / end are optional 'YYYY-MM-DD' strings to pick a time period.
    """
    df = pd.read_csv(csv_path)
    cols = {c.lower().strip(): c for c in df.columns}
    date_col = cols.get("date") or df.columns[0]
    col = cols.get((price_col or "close").lower())
    if col is None:
        raise ValueError(f"Price column not found. Columns: {list(df.columns)}")
    df[date_col] = pd.to_datetime(df[date_col], errors="coerce", utc=True).dt.tz_localize(None)
    df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.dropna(subset=[date_col, col]).sort_values(date_col)
    if start:
        df = df[df[date_col] >= pd.Timestamp(start)]
    if end:
        df = df[df[date_col] <= pd.Timestamp(end)]
    return list(df[date_col]), [float(x) for x in df[col]]


def download_nvda(path="data/NVDA.csv", start="2015-01-01"):
    """Optional: download daily NVDA prices with yfinance (for years the Kaggle file lacks)."""
    import yfinance as yf
    df = yf.download("NVDA", start=start, auto_adjust=False, progress=False)
    df.columns = [c[0] if isinstance(c, tuple) else c for c in df.columns]
    df.reset_index().to_csv(path, index=False)
    return path


def extend_to(prices, n):
    """Make a longer series by chaining the real daily returns end to end.

    ONLY for scalability tests (100K / 1M rows). Document this clearly in the
    paper, and prefer adding real data from more tickers if you can.
    """
    if n <= len(prices):
        return list(prices[:n])
    returns = [prices[i + 1] / prices[i] for i in range(len(prices) - 1)]
    out, value, k = [prices[0]], prices[0], 0
    while len(out) < n:
        value *= returns[k % len(returns)]
        out.append(value)
        k += 1
    return out
