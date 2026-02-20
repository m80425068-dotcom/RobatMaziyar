"""
حد ضرر بر اساس آخرین Swing واقعی
نه فقط ATR
"""

def calculate_structural_sl_tp(df, signal, rr_ratio=2):

    recent = df.tail(20)

    entry = df.iloc[-1]["close"]

    if signal in ["BUY", "STRONG_BUY"]:

        swing_low = recent["low"].min()
        sl = swing_low
        tp = entry + (entry - sl) * rr_ratio

    elif signal in ["SELL", "STRONG_SELL"]:

        swing_high = recent["high"].max()
        sl = swing_high
        tp = entry - (sl - entry) * rr_ratio

    else:
        return None, None, None

    rr = round(abs((tp - entry) / (entry - sl)), 2)

    return sl, tp, rr
