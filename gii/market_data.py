"""Market data adapters. Quotes are indicative and carry source timestamps."""
from datetime import datetime, timezone
import pandas as pd
import yfinance as yf
from .config import SYMBOLS

def fetch_market_snapshot(period="5d", interval="1h"):
    rows = []
    for label, symbol in SYMBOLS.items():
        try:
            hist = yf.Ticker(symbol).history(period=period, interval=interval, auto_adjust=False)
            if hist is None or hist.empty:
                rows.append({"market": label, "symbol": symbol, "price": None, "change_pct": None,
                             "status": "unavailable", "observed_at": None})
                continue
            close = hist["Close"].dropna()
            price = float(close.iloc[-1])
            change = float((close.iloc[-1] / close.iloc[-2] - 1) * 100) if len(close) > 1 and close.iloc[-2] else None
            observed = hist.index[-1].to_pydatetime()
            rows.append({"market": label, "symbol": symbol, "price": price, "change_pct": change,
                         "status": "ok", "observed_at": observed.isoformat()})
        except Exception as exc:
            rows.append({"market": label, "symbol": symbol, "price": None, "change_pct": None,
                         "status": f"error: {type(exc).__name__}", "observed_at": None})
    return pd.DataFrame(rows)

def fetch_gold_history(period="1y", interval="1d"):
    try:
        df = yf.Ticker("XAUUSD=X").history(period=period, interval=interval, auto_adjust=False)
        if df is None or df.empty:
            return pd.DataFrame()
        df = df.reset_index()
        df.columns = [str(c) for c in df.columns]
        return df
    except Exception:
        return pd.DataFrame()
