import streamlit as st
from core.data_provider import get_kucoin_klines
from core.indicators import add_indicators
from core.strategy import generate_signal
from core.market_registry import MarketRegistry
from core.advanced_backtest import run_advanced_backtest

st.title("🏦 بک‌تست سطح پراپ (Advanced Engine)")

symbols = MarketRegistry.get_symbols()

symbol = st.selectbox("انتخاب ارز", symbols)
interval = st.selectbox("تایم‌فریم", ["1hour", "4hour", "1day"])
risk_percent = st.slider("درصد ریسک هر معامله", 1, 5, 1)

df = get_kucoin_klines(symbol, interval, 10000)

if df is None or df.empty:
    st.error("خطا در دریافت داده بازار")
    st.stop()

df = add_indicators(df)
df["signal"] = df.apply(generate_signal, axis=1)

results = run_advanced_backtest(df, 1000, risk_percent)

st.subheader("📊 گزارش عملکرد حرفه‌ای")

st.write("سرمایه نهایی:", results["final_balance"])
st.write("تعداد معاملات:", results["total_trades"])
st.write("Win Rate:", results["winrate"], "%")
st.write("Profit Factor:", results["profit_factor"])
st.write("Expectancy:", results["expectancy"])
st.write("Max Drawdown:", results["max_drawdown"], "%")
st.write("بیشترین برد متوالی:", results["max_win_streak"])
st.write("بیشترین باخت متوالی:", results["max_loss_streak"])

st.subheader("📈 نمودار رشد سرمایه")
st.line_chart(results["equity_curve"])
