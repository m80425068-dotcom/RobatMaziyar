"""
این فایل روند تایم‌فریم بالاتر را بررسی می‌کند
هدف: جلوگیری از معامله خلاف روند اصلی
"""

import ta

def higher_tf_trend(df):
    ema_fast = ta.trend.EMAIndicator(df['close'], window=50).ema_indicator()
    ema_slow = ta.trend.EMAIndicator(df['close'], window=200).ema_indicator()

    df['higher_trend'] = ema_fast > ema_slow
    return df
