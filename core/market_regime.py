def detect_market_regime(df):

    last = df.iloc[-1]

    adx = last.get("ADX", 20)
    atr = last.get("ATR", 0)
    close = last.get("close", 0)

    volatility_ratio = (atr / close) * 100 if close != 0 else 0

    regime = "نامشخص"
    explanation = []

    # تشخیص روند قوی
    if adx >= 25 and volatility_ratio < 3:
        regime = "روند قوی"
        explanation.append("قدرت روند بالا است (ADX بالای 25)")
        explanation.append("نوسان کنترل‌شده و سالم است")

    # بازار رنج
    elif adx < 20:
        regime = "بازار رنج"
        explanation.append("قدرت روند پایین است (ADX زیر 20)")
        explanation.append("احتمال نوسانات رفت و برگشتی بالا است")

    # نوسان شدید
    elif volatility_ratio >= 3:
        regime = "نوسان شدید"
        explanation.append("ATR نسبت به قیمت بالا است")
        explanation.append("احتمال شکست‌های سریع و حرکات انفجاری وجود دارد")

    else:
        regime = "روند ضعیف"
        explanation.append("بازار در حالت گذار بین رنج و روند است")

    return regime, explanation
