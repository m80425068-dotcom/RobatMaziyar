"""
موتور رأی‌گیری وزنی واقعی

هر اندیکاتور یک وزن دارد
خروجی:
- جهت نهایی
- درصد قدرت رأی
- لیست دلایل
"""

def weighted_voting_system(df, market_score):

    last = df.iloc[-1]

    votes = 0
    total_weight = 0
    reasons = []

    # -------- تنظیم وزن‌ها --------
    weights = {
        "ema_trend": 15,
        "adx_strength": 10,
        "rsi_direction": 10,
        "structure_bias": 20,
        "volume_pressure": 10,
        "momentum": 10,
        "volatility": 10,
        "market_score": 15
    }

    # -------- EMA --------
    if last.get("EMA20", 0) > last.get("EMA50", 0):
        votes += weights["ema_trend"]
        reasons.append("EMA روند صعودی را تایید می‌کند")
    else:
        votes -= weights["ema_trend"]
        reasons.append("EMA روند نزولی را تایید می‌کند")
    total_weight += weights["ema_trend"]

    # -------- ADX --------
    if last.get("ADX", 20) > 25:
        votes += weights["adx_strength"]
        reasons.append("قدرت روند با ADX تایید شد")
    total_weight += weights["adx_strength"]

    # -------- RSI --------
    rsi = last.get("RSI", 50)
    if rsi > 55:
        votes += weights["rsi_direction"]
        reasons.append("RSI متمایل به صعود")
    elif rsi < 45:
        votes -= weights["rsi_direction"]
        reasons.append("RSI متمایل به نزول")
    total_weight += weights["rsi_direction"]

    # -------- Structure --------
    if market_score > 0:
        votes += weights["structure_bias"]
        reasons.append("Bias کلی بازار صعودی")
    elif market_score < 0:
        votes -= weights["structure_bias"]
        reasons.append("Bias کلی بازار نزولی")
    total_weight += weights["structure_bias"]

    # -------- Volume --------
    if last.get("bull_volume", False):
        votes += weights["volume_pressure"]
        reasons.append("حجم صعودی تایید شد")
    if last.get("bear_volume", False):
        votes -= weights["volume_pressure"]
        reasons.append("حجم نزولی تایید شد")
    total_weight += weights["volume_pressure"]

    # -------- Momentum --------
    if last.get("bull_momentum", False):
        votes += weights["momentum"]
        reasons.append("مومنتوم صعودی 3 کندلی")
    if last.get("bear_momentum", False):
        votes -= weights["momentum"]
        reasons.append("مومنتوم نزولی 3 کندلی")
    total_weight += weights["momentum"]

    # -------- Volatility --------
    if last.get("volatility_expansion", False):
        votes += weights["volatility"]
        reasons.append("افزایش نوسان تایید شد")
    total_weight += weights["volatility"]

    # -------- Market Score --------
    votes += (market_score * weights["market_score"] / 100)
    total_weight += weights["market_score"]

    confidence = round((abs(votes) / total_weight) * 100, 1)

    if votes > 0:
        direction = "BUY"
    elif votes < 0:
        direction = "SELL"
    else:
        direction = "NEUTRAL"

    return direction, confidence, reasons
