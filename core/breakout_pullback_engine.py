"""
موتور حرفه‌ای تشخیص شکست و پولبک
همراه با تعیین حد ضرر و حد سود ساختاری
"""

def breakout_pullback_signal(df, market_score):

    lookback = 20
    recent = df.tail(lookback)

    last = df.iloc[-1]
    prev = df.iloc[-2]

    recent_high = recent["high"].max()
    recent_low = recent["low"].min()

    volume_mean = df["volume"].rolling(20).mean().iloc[-1]

    signal = "NO_TRADE"
    entry = None

    # شکست صعودی
    if (
        last["close"] > recent_high and
        last["volume"] > volume_mean and
        market_score > 25
    ):
        signal = "BREAKOUT_BUY"
        entry = last["close"]

    # پولبک صعودی
    elif (
        prev["close"] > recent_high and
        last["low"] <= recent_high and
        last["close"] > recent_high and
        market_score > 25
    ):
        signal = "PULLBACK_BUY"
        entry = last["close"]

    # شکست نزولی
    elif (
        last["close"] < recent_low and
        last["volume"] > volume_mean and
        market_score < -25
    ):
        signal = "BREAKOUT_SELL"
        entry = last["close"]

    # پولبک نزولی
    elif (
        prev["close"] < recent_low and
        last["high"] >= recent_low and
        last["close"] < recent_low and
        market_score < -25
    ):
        signal = "PULLBACK_SELL"
        entry = last["close"]

    return signal, entry


def breakout_sl_tp(df, signal, rr_ratio=2):

    recent = df.tail(20)
    entry = df.iloc[-1]["close"]

    if "BUY" in signal:
        sl = recent["low"].min()
        tp = entry + (entry - sl) * rr_ratio

    elif "SELL" in signal:
        sl = recent["high"].max()
        tp = entry - (sl - entry) * rr_ratio

    else:
        return None, None, None

    rr = round(abs((tp - entry) / (entry - sl)), 2)

    return sl, tp, rr
