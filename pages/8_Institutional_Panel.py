import streamlit as st
from core.market_registry import MarketRegistry
from core.data_provider import get_kucoin_klines
from core.indicators import add_indicators
from core.strategy import generate_signal
from core.smart_money_engine import smart_money_decision
from core.leverage_engine import leverage_decision

st.set_page_config(layout="wide")
st.title("🏛 Institutional Market Status Panel")

symbols = MarketRegistry.get_symbols()

interval = "1hour"

st.markdown("### وضعیت کلی ارزها بر اساس موتور اصلی")

for symbol in symbols:

    df = get_kucoin_klines(symbol, interval, 300)

    if df is None or df.empty:
        st.warning(f"{symbol} → دریافت داده ناموفق")
        continue

    df = add_indicators(df)
    last = df.iloc[-1]

    signal = generate_signal(last)
    sm_decision, sm_reason = smart_money_decision(df)

    final_signal = signal
    if sm_decision in ["BUY", "SELL"]:
        final_signal = sm_decision

    ema20 = last["EMA20"]
    ema50 = last["EMA50"]
    adx = last.get("ADX", 20)

    if ema20 > ema50:
        trend = "صعودی"
    elif ema20 < ema50:
        trend = "نزولی"
    else:
        trend = "رنج"

    signal_data = {
        "trend_alignment": trend != "رنج",
        "multi_timeframe": True,
        "order_block": "OB" in str(sm_reason),
        "engulfing": "Engulfing" in str(sm_reason),
        "hammer": "Hammer" in str(sm_reason),
        "liquidity_sweep": "Liquidity" in str(sm_reason),
        "smart_money": sm_decision in ["BUY", "SELL"],
        "volume_spike": True,
        "adx_strong": adx > 25
    }

    leverage_result = leverage_decision(signal_data)
    confidence = leverage_result["confidence"]

    # -------- تعیین رنگ --------

    if confidence >= 90:
        color = "🟢"
        status_text = "Institutional Setup"
        explanation = "همگرایی کامل فاکتورهای ساختاری و قدرت روند بالا"

    elif confidence >= 75:
        color = "🟢"
        status_text = "قابل معامله"
        explanation = "اکثر فاکتورها همسو هستند"

    elif confidence >= 60:
        color = "🟡"
        status_text = "احتیاط"
        explanation = "بخشی از شرایط تایید شده ولی ریسک وجود دارد"

    else:
        color = "🔴"
        status_text = "No Trade Zone"
        explanation = "عدم همگرایی کافی یا ضعف روند"

    # -------- نمایش --------

    st.markdown("---")
    st.markdown(f"## {symbol}  →  {color}  {status_text}")
    st.write("روند:", trend)
    st.write("سطح اطمینان:", confidence, "%")
    st.write("توضیح:", explanation)
