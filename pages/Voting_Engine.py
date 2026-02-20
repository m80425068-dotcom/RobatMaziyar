import streamlit as st
from core.data_provider import get_kucoin_klines
from core.indicators import add_indicators
from core.weighted_voting_engine import weighted_voting_system

st.title("🗳 موتور رأی‌گیری وزنی اندیکاتورها")

symbol = st.text_input("نماد", "BTC-USDT")
interval = st.selectbox("تایم فریم", ["5min", "15min", "1hour", "4hour"])

df = get_kucoin_klines(symbol, interval, 300)

if df is not None and not df.empty:

    df = add_indicators(df)

    last = df.iloc[-1]
    market_score = 0

    direction, confidence, reasons = weighted_voting_system(df, market_score)

    st.write("جهت رأی نهایی:", direction)
    st.write("قدرت رأی:", confidence, "%")

    st.markdown("### دلایل:")
    for r in reasons:
        st.write("✔", r)

else:
    st.warning("داده‌ای دریافت نشد")
