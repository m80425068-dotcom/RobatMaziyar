"""
این ماژول برای جلوگیری از سیگنال‌های فیک در کراس EMA استفاده می‌شود.
به جای اینکه فقط EMA20 > EMA50 بررسی شود،
شیب EMA هم بررسی می‌شود تا روند واقعی باشد نه صرفاً کراس موقتی.
"""

import numpy as np

def ema_slope_confirmation(df, period=5):

    # محاسبه شیب EMA20
    df["EMA20_slope"] = df["EMA20"] - df["EMA20"].shift(period)

    # اگر شیب مثبت باشد روند صعودی واقعی‌تر است
    df["strong_uptrend"] = df["EMA20_slope"] > 0

    # اگر شیب منفی باشد روند نزولی واقعی‌تر است
    df["strong_downtrend"] = df["EMA20_slope"] < 0

    return df
