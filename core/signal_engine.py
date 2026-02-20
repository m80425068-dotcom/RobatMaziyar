"""
این موتور اصلی تولید سیگنال است.
فقط زمانی سیگنال می‌دهد که:
- ADX > 25
- حجم تایید شود
- شکست ساختار رخ داده باشد
- تایم فریم بالاتر هم‌جهت باشد
"""

def generate_signal(df):

    latest = df.iloc[-1]

    if (
        latest['adx'] > 25 and
        latest['volume_confirmed'] and
        latest['bos_bullish'] and
        latest['higher_trend']
    ):
        return "LONG"

    if (
        latest['adx'] > 25 and
        latest['volume_confirmed'] and
        latest['bos_bearish'] and
        not latest['higher_trend']
    ):
        return "SHORT"

    return "NO_TRADE"
