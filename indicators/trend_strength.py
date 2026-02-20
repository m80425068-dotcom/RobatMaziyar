"""
این فایل قدرت روند را با استفاده از ADX محاسبه می‌کند.
هدف: جلوگیری از ورود در بازار رنج
اگر ADX کمتر از 20 باشد → بازار رنج است
اگر ADX بالاتر از 25 باشد → روند معتبر است
"""

import pandas as pd
import ta

def calculate_adx(df, period=14):
    df['adx'] = ta.trend.ADXIndicator(
        high=df['high'],
        low=df['low'],
        close=df['close'],
        window=period
    ).adx()
    return df
