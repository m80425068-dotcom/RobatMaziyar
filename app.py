import streamlit as st
from core.data_provider import get_kucoin_klines
from core.indicators import add_indicators
from core.market_registry import MarketRegistry
from core.smart_money_engine import smart_money_decision
from core.leverage_engine import leverage_decision
from core.signal_translator import translate_signal
from core.market_regime import detect_market_regime
from core.position_sizer import dynamic_position_size

from core.pro_trend_filter import ema_slope_confirmation
from core.adx_power_filter import adx_direction_strength
from core.volatility_expansion import atr_expansion_filter
from core.volume_pressure import volume_pressure
from core.momentum_confirmation import three_candle_momentum

from core.structure_bias import calculate_structure_bias
from core.scoring_engine import calculate_market_score
from core.pro_signal_engine import generate_pro_signal
from core.advanced_risk_management import calculate_structural_sl_tp

from core.breakout_pullback_engine import breakout_pullback_signal, breakout_sl_tp
from core.advanced_price_action_engine import (
    detect_fake_breakout,
    detect_liquidity_grab,
    calculate_trade_probability
)

from core.weighted_voting_engine import weighted_voting_system

st.set_page_config(layout="wide")
st.title("🚀 Ultra Pro Futures Engine")

symbols = MarketRegistry.get_symbols()
symbol = st.selectbox("انتخاب ارز", symbols)

interval_map = {
    "5 دقیقه": "5min",
    "15 دقیقه": "15min",
    "1 ساعت": "1hour",
    "4 ساعت": "4hour",
    "1 روز": "1day"
}

interval_choice = st.selectbox("انتخاب تایم‌فریم", list(interval_map.keys()))
interval = interval_map[interval_choice]

df = get_kucoin_klines(symbol, interval, 500)

if df is None or df.empty:
    st.error("❌ داده‌ای دریافت نشد")
    st.stop()

# ===== اندیکاتورها =====
df = add_indicators(df)
df = ema_slope_confirmation(df)
df = adx_direction_strength(df)
df = atr_expansion_filter(df)
df = volume_pressure(df)
df = three_candle_momentum(df)

# ===== تایم بالاتر =====
higher_tf = "4hour" if interval in ["5min", "15min", "1hour"] else "1day"
df_htf = get_kucoin_klines(symbol, higher_tf, 200)

if df_htf is not None and not df_htf.empty:
    df_htf = add_indicators(df_htf)
    htf_last = df_htf.iloc[-1]
    htf_trend = "صعودی" if htf_last["EMA20"] > htf_last["EMA50"] else "نزولی"
else:
    htf_trend = None

last = df.iloc[-1]
price = last["close"]
adx = last.get("ADX", 20)

# ===== ساختار و اسکور =====
structure_bias = calculate_structure_bias(df)
market_score = calculate_market_score(last, structure_bias, htf_trend)

# ===== Voting Engine =====
vote_direction, vote_confidence, vote_reasons = weighted_voting_system(df, market_score)

if vote_confidence > 60:
    final_signal = vote_direction
else:
    final_signal = "NO_TRADE"

# ===== Breakout & Pullback =====
bp_signal, bp_entry = breakout_pullback_signal(df, market_score)

if bp_signal != "NO_TRADE" and vote_confidence > 55:
    final_signal = bp_signal
    entry = bp_entry
else:
    entry = price

# ===== Fake Breakout / Liquidity =====
fake_breakout, fake_reasons = detect_fake_breakout(df)
liquidity_grab, liquidity_reasons = detect_liquidity_grab(df)

# ===== Smart Money =====
sm_decision, sm_reason = smart_money_decision(df)

signal_data = {
    "trend_alignment": structure_bias != "NEUTRAL",
    "multi_timeframe": True if htf_trend else False,
    "smart_money": sm_decision in ["BUY", "SELL"],
    "adx_strong": adx > 25
}

leverage_result = leverage_decision(signal_data)
confidence = leverage_result["confidence"]
leverage_mode = leverage_result["leverage_mode"]
risk_level = leverage_result["risk_level"]

probability, probability_reasons = calculate_trade_probability(
    market_score,
    confidence,
    fake_breakout,
    liquidity_grab,
    structure_bias
)

if probability < 65:
    final_signal = "NO_TRADE"

translated_signal = translate_signal(final_signal)

regime, regime_explanation = detect_market_regime(df)
position_size, size_explanation = dynamic_position_size(confidence, regime)

# ===== SL / TP =====
if "BREAKOUT" in str(final_signal) or "PULLBACK" in str(final_signal):
    sl, tp, rr = breakout_sl_tp(df, final_signal)
else:
    sl, tp, rr = calculate_structural_sl_tp(df, final_signal)

# ================= UI =================

st.subheader("📊 تحلیل بازار")

st.write("Bias ساختاری:", structure_bias)
st.write("روند تایم بالاتر:", htf_trend)
st.write("امتیاز بازار:", market_score)

# ===== نمایش کامل اندیکاتورها =====
st.subheader("📈 وضعیت اندیکاتورها")

st.write("EMA20:", round(last.get("EMA20", 0), 4))
st.write("EMA50:", round(last.get("EMA50", 0), 4))
st.write("RSI:", round(last.get("RSI", 0), 2))
st.write("ADX:", round(last.get("ADX", 0), 2))
st.write("ATR:", round(last.get("ATR", 0), 4))
st.write("DI+:", round(last.get("DI_plus", 0), 2))
st.write("DI-:", round(last.get("DI_minus", 0), 2))
st.write("Volatility Expansion:", last.get("volatility_expansion", False))
st.write("Bull Volume:", last.get("bull_volume", False))
st.write("Bear Volume:", last.get("bear_volume", False))
st.write("Bull Momentum:", last.get("bull_momentum", False))
st.write("Bear Momentum:", last.get("bear_momentum", False))

# ===== Voting =====
st.subheader("🗳 موتور رأی‌گیری وزنی")
st.write("جهت رأی:", vote_direction)
st.write("قدرت رأی:", vote_confidence, "%")

for r in vote_reasons:
    st.write("✔", r)

# ===== Probability =====
st.subheader("🎯 احتمال موفقیت")
st.write("درصد احتمال:", probability, "%")

for r in probability_reasons:
    st.write("✔", r)

# ===== Fake & Liquidity =====
if fake_breakout:
    st.error("⚠ Fake Breakout تشخیص داده شد")
    for r in fake_reasons:
        st.write("•", r)

if liquidity_grab:
    st.success("💧 Liquidity Grab تشخیص داده شد")
    for r in liquidity_reasons:
        st.write("•", r)

# ===== Leverage =====
st.write("اهرم پیشنهادی:", leverage_mode)
st.write("سطح ریسک:", risk_level)

# ===== سیگنال نهایی =====
st.subheader("📢 سیگنال نهایی")

if translated_signal["color"] == "success":
    st.success(translated_signal["fa"])
elif translated_signal["color"] == "error":
    st.error(translated_signal["fa"])
else:
    st.warning(translated_signal["fa"])

# ===== تنظیمات معامله =====
if final_signal not in ["NO_TRADE", None] and sl and tp:
    st.subheader("💰 تنظیمات معامله")

    st.write("نقطه ورود:", round(entry, 6))
    st.write("حد ضرر:", round(sl, 6))
    st.write("حد سود:", round(tp, 6))
    st.write("نسبت ریسک به ریوارد:", rr)
else:
    st.info("در حال حاضر شرایط مناسب برای ورود وجود ندارد")
