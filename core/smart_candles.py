def detect_hammer(row):
    body = abs(row["close"] - row["open"])
    lower_wick = min(row["open"], row["close"]) - row["low"]
    upper_wick = row["high"] - max(row["open"], row["close"])

    if lower_wick > body * 2 and upper_wick < body:
        return True
    return False


def detect_bullish_engulfing(prev_row, row):
    if (
        prev_row["close"] < prev_row["open"] and
        row["close"] > row["open"] and
        row["close"] > prev_row["open"] and
        row["open"] < prev_row["close"]
    ):
        return True
    return False


def detect_bearish_engulfing(prev_row, row):
    if (
        prev_row["close"] > prev_row["open"] and
        row["close"] < row["open"] and
        row["open"] > prev_row["close"] and
        row["close"] < prev_row["open"]
    ):
        return True
    return False
