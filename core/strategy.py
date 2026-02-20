def generate_signal(row):
    """
    تولید سیگنال حرفه‌ای با کنترل داده ناقص
    """

    try:
        ema20 = row["EMA20"]
        ema50 = row["EMA50"]
        rsi = row["RSI"]

    except KeyError:
        return "HOLD"

    if any(val is None for val in [ema20, ema50, rsi]):
        return "HOLD"

    # روند صعودی
    if ema20 > ema50 and rsi < 70:
        return "BUY"

    # روند نزولی
    if ema20 < ema50 and rsi > 30:
        return "SELL"

    return "HOLD"
