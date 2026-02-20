"""
این ماژول جهت غالب 20 کندل اخیر را تشخیص می‌دهد
اگر HH و HL بیشتر باشد → بازار صعودی ساختاری
اگر LH و LL بیشتر باشد → بازار نزولی ساختاری
"""

def calculate_structure_bias(df, lookback=20):

    recent = df.tail(lookback)

    higher_highs = (recent["high"] > recent["high"].shift(1)).sum()
    lower_lows = (recent["low"] < recent["low"].shift(1)).sum()

    if higher_highs > lower_lows:
        return "BULLISH"
    elif lower_lows > higher_highs:
        return "BEARISH"
    else:
        return "NEUTRAL"
