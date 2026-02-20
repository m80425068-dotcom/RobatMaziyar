import requests
import pandas as pd
from core.market_registry import MarketRegistry


def convert_symbol_to_kucoin(symbol):
    """
    تبدیل BTCUSDT → BTC-USDT
    """
    if symbol.endswith("USDT"):
        base = symbol.replace("USDT", "")
        return f"{base}-USDT"
    return symbol


def get_kucoin_klines(symbol, interval="1hour", limit=1000):

    if symbol not in MarketRegistry.get_symbols():
        return None

    kucoin_symbol = convert_symbol_to_kucoin(symbol)

    url = f"https://api.kucoin.com/api/v1/market/candles?type={interval}&symbol={kucoin_symbol}"

    try:
        response = requests.get(url, timeout=10)

        if response.status_code != 200:
            return None

        json_data = response.json()

        # اگر data وجود نداشت (مثلا rate limit)
        if "data" not in json_data:
            return None

        raw = json_data["data"]

        if not raw:
            return None

    except requests.exceptions.RequestException:
        return None

    df = pd.DataFrame(raw, columns=[
        "time", "open", "close", "high", "low", "volume", "turnover"
    ])

    df["time"] = pd.to_datetime(df["time"], unit="s")

    df = df.astype({
        "open": float,
        "close": float,
        "high": float,
        "low": float,
        "volume": float
    })

    df = df.sort_values("time").tail(limit)

    return df
