"""
نسخه ایمن موتور امتیازدهی
در صورتی که برخی اندیکاتورها وجود نداشته باشند،
مقدار پیش‌فرض استفاده می‌شود تا خطای KeyError رخ ندهد
"""

def calculate_market_score(last, structure_bias, htf_trend):

    score = 0

    # دریافت امن مقادیر
    ema20 = last.get("EMA20", None)
    ema50 = last.get("EMA50", None)
    adx = last.get("ADX", 20)
    rsi = last.get("RSI", 50)

    # روند EMA
    if ema20 and ema50:
        if ema20 > ema50:
            score += 15
        else:
            score -= 15

    # قدرت روند ADX
    if adx > 25:
        score += 10

    # ساختار 20 کندل اخیر
    if structure_bias == "BULLISH":
        score += 20
    elif structure_bias == "BEARISH":
        score -= 20

    # تایم فریم بالاتر
    if htf_trend == "صعودی":
        score += 20
    elif htf_trend == "نزولی":
        score -= 20

    # RSI جهت‌دار
    if rsi > 55:
        score += 10
    elif rsi < 45:
        score -= 10

    return score
