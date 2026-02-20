import ta

def atr_expansion_filter(df, window=20):
    
    # اگر ATR در دیتافریم وجود نداشت، محاسبه کن
    if "ATR" not in df.columns:
        atr_indicator = ta.volatility.AverageTrueRange(
            high=df["high"],
            low=df["low"],
            close=df["close"],
            window=14
        )
        df["ATR"] = atr_indicator.average_true_range()

    # میانگین ATR
    df["ATR_mean"] = df["ATR"].rolling(window=window).mean()

    # تشخیص انفجار نوسان
    df["volatility_expansion"] = df["ATR"] > df["ATR_mean"]

    return df
