"""
این ماژول بررسی می‌کند آیا کندل صعودی با حجم بالا همراه است یا خیر.
برای جلوگیری از شکست‌های فیک بسیار مهم است.
"""

def volume_pressure(df):

    df["bull_volume"] = (df["close"] > df["open"]) & (df["volume"] > df["volume"].rolling(20).mean())
    df["bear_volume"] = (df["close"] < df["open"]) & (df["volume"] > df["volume"].rolling(20).mean())

    return df
