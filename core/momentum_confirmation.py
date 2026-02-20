"""
این ماژول بررسی می‌کند آیا سه کندل پشت سر هم در جهت روند بسته شده‌اند یا خیر.
برای جلوگیری از ورود در پولبک‌های کوچک بسیار کاربردی است.
"""

def three_candle_momentum(df):

    df["bull_momentum"] = (
        (df["close"] > df["open"]) &
        (df["close"].shift(1) > df["open"].shift(1)) &
        (df["close"].shift(2) > df["open"].shift(2))
    )

    df["bear_momentum"] = (
        (df["close"] < df["open"]) &
        (df["close"].shift(1) < df["open"].shift(1)) &
        (df["close"].shift(2) < df["open"].shift(2))
    )

    return df
