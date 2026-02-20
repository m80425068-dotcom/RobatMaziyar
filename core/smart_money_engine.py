from core.smart_candles import detect_hammer, detect_bullish_engulfing, detect_bearish_engulfing
from core.order_block import detect_order_blocks


def smart_money_decision(df):

    last = df.iloc[-1]
    prev = df.iloc[-2]

    bullish_ob, bearish_ob = detect_order_blocks(df)

    hammer = detect_hammer(last)
    bullish_eng = detect_bullish_engulfing(prev, last)
    bearish_eng = detect_bearish_engulfing(prev, last)

    decision = "HOLD"
    reason = []

    # Smart Money Logic

    if bullish_eng or hammer:
        if bullish_ob:
            decision = "BUY"
            reason.append("Bullish OB + Confirmation Candle")

    if bearish_eng:
        if bearish_ob:
            decision = "SELL"
            reason.append("Bearish OB + Engulfing")

    return decision, reason
