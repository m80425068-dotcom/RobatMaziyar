"""
این ماژول بررسی می‌کند آیا DI+ قوی‌تر از DI- است یا برعکس.
کمک می‌کند فقط زمانی وارد شویم که قدرت روند تایید شده باشد.
"""

import ta

def adx_direction_strength(df):

    adx_indicator = ta.trend.ADXIndicator(
        high=df["high"],
        low=df["low"],
        close=df["close"],
        window=14
    )

    df["DI_plus"] = adx_indicator.adx_pos()
    df["DI_minus"] = adx_indicator.adx_neg()

    df["bull_power"] = df["DI_plus"] > df["DI_minus"]
    df["bear_power"] = df["DI_minus"] > df["DI_plus"]

    return df
