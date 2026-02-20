def calculate_signal_score(row):

    score = 0

    # EMA Trend Power
    if row["EMA20"] > row["EMA50"]:
        score += 2
    elif row["EMA20"] < row["EMA50"]:
        score -= 2

    # RSI Strength
    if row["RSI"] > 60:
        score += 1
    elif row["RSI"] < 40:
        score -= 1

    return score
