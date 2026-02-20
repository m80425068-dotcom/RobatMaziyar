"""
موتور پیشرفته پرایس اکشن شامل:

1- تشخیص Fake Breakout
2- تشخیص Liquidity Grab
3- محاسبه درصد احتمال موفقیت معامله
"""

def detect_fake_breakout(df):

    recent = df.tail(20)
    last = df.iloc[-1]

    recent_high = recent["high"].max()
    recent_low = recent["low"].min()

    reasons = []

    # فیک بریک صعودی
    if last["high"] > recent_high and last["close"] < recent_high:
        reasons.append("شکست سقف رخ داد اما قیمت داخل محدوده برگشت (Fake Breakout صعودی)")
        return True, reasons

    # فیک بریک نزولی
    if last["low"] < recent_low and last["close"] > recent_low:
        reasons.append("شکست کف رخ داد اما قیمت برگشت داخل محدوده (Fake Breakout نزولی)")
        return True, reasons

    return False, reasons


def detect_liquidity_grab(df):

    recent = df.tail(20)
    last = df.iloc[-1]

    recent_high = recent["high"].max()
    recent_low = recent["low"].min()

    reasons = []

    # لیکوییدیتی گرب بالای سقف
    if last["high"] > recent_high and last["close"] < last["open"]:
        reasons.append("جمع‌آوری نقدینگی بالای سقف و بازگشت نزولی")
        return True, reasons

    # لیکوییدیتی گرب پایین کف
    if last["low"] < recent_low and last["close"] > last["open"]:
        reasons.append("جمع‌آوری نقدینگی زیر کف و بازگشت صعودی")
        return True, reasons

    return False, reasons


def calculate_trade_probability(
    market_score,
    confidence,
    fake_breakout,
    liquidity_grab,
    structure_bias
):

    probability = 50
    reasons = []

    # امتیاز بازار
    probability += abs(market_score) * 0.3
    reasons.append(f"تاثیر امتیاز بازار: {round(abs(market_score)*0.3,1)}%")

    # اطمینان موتور اهرم
    probability += confidence * 0.2
    reasons.append(f"تاثیر همگرایی سیگنال‌ها: {round(confidence*0.2,1)}%")

    # جریمه فیک بریک
    if fake_breakout:
        probability -= 25
        reasons.append("کاهش احتمال به دلیل Fake Breakout")

    # لیکوییدیتی گرب مثبت
    if liquidity_grab:
        probability += 10
        reasons.append("افزایش احتمال به دلیل Liquidity Grab تایید شده")

    # Bias ساختاری
    if structure_bias == "BULLISH":
        probability += 5
        reasons.append("ساختار بازار صعودی است")
    elif structure_bias == "BEARISH":
        probability += 5
        reasons.append("ساختار بازار نزولی است")

    probability = max(0, min(95, round(probability, 1)))

    return probability, reasons
