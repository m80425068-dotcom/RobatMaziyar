import streamlit as st
from core.data_provider import get_kucoin_klines
from core.indicators import add_indicators
from core.strategy import generate_signal
from core.market_registry import MarketRegistry
from core.signal_scoring import calculate_signal_score

st.title("📡 مانیتورینگ چند ارزی زنده")

symbols = MarketRegistry.get_symbols()

results = []

for symbol in symbols:

    df = get_kucoin_klines(symbol, "1hour", 200)

    if df is None or df.empty:
        continue

    df = add_indicators(df)
    last = df.iloc[-1]

    signal = generate_signal(last)
    score = calculate_signal_score(last)

    results.append({
        "ارز": symbol,
        "قیمت": round(last["close"], 6),
        "RSI": round(last["RSI"], 2),
        "EMA20": round(last["EMA20"], 6),
        "EMA50": round(last["EMA50"], 6),
        "سیگنال": signal,
        "قدرت سیگنال": score
    })

if results:
    st.dataframe(results, use_container_width=True)
else:
    st.warning("داده‌ای برای نمایش وجود ندارد")
