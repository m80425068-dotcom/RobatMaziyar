import sys
import os

# اضافه کردن مسیر ریشه پروژه برای جلوگیری از خطای import
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import streamlit as st
from core.data_provider import get_kucoin_klines
from core.indicators import add_indicators
from core.strategy import generate_signal
from core.smart_money_engine import smart_money_decision
from core.market_registry import MarketRegistry
from core.leverage_engine import leverage_decision

# تلاش برای ایمپورت futures_api (اگر وجود نداشت برنامه کرش نکند)
try:
    from core.futures_api import KucoinFuturesAPI
    FUTURES_AVAILABLE = True
except:
    FUTURES_AVAILABLE = False

st.set_page_config(layout="wide")
st.title("🔍 Market Scanner + Auto Execution")

symbols = MarketRegistry.get_symbols()

interval_map = {
    "5m": "5min",
    "15m": "15min",
    "1h": "1hour",
    "4h": "4hour"
}

interval_choice = st.selectbox("تایم‌فریم اسکن", list(interval_map.keys()))
interval = interval_map[interval_choice]

min_confidence = st.slider("حداقل Confidence برای اجرا", 70, 95, 85)

# ---------------- Auto Trading Toggle ----------------

st.sidebar.subheader("🤖 Auto Execution Settings")

auto_mode = st.sidebar.toggle("فعال‌سازی معامله خودکار")

api_key = st.sidebar.text_input("API KEY")
api_secret = st.sidebar.text_input("API SECRET", type="password")
api_pass = st.sidebar.text_input("API PASSPHRASE", type="password")

leverage_choice = st.sidebar.selectbox("اهرم پیش‌فرض", [5, 10, 20])

if not FUTURES_AVAILABLE:
    st.sidebar.warning("ماژول futures_api یافت نشد - فقط حالت اسکن فعال است")

scan_button = st.button("🚀 شروع اسکن")

if scan_button:

    results = []
    progress = st.progress(0)

    for i, symbol in enumerate(symbols):

        df = get_kucoin_klines(symbol, interval, 300)

        if df is None or df.empty:
            continue

        df = add_indicators(df)
        last = df.iloc[-1]

        signal = generate_signal(last)
        sm_decision, sm_reason = smart_money_decision(df)

        final_signal = sm_decision if sm_decision in ["BUY", "SELL"] else signal

        ema20 = last["EMA20"]
        ema50 = last["EMA50"]
        adx = last.get("ADX", 20)

        trend_alignment = ema20 != ema50

        signal_data = {
            "trend_alignment": trend_alignment,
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

        if confidence >= min_confidence and final_signal in ["BUY", "SELL"]:

            results.append({
                "symbol": symbol,
                "signal": final_signal,
                "confidence": confidence,
                "leverage_mode": leverage_result["leverage_mode"]
            })

            # ---------------- Auto Execution ----------------

            if (
                FUTURES_AVAILABLE
                and auto_mode
                and api_key
                and api_secret
                and api_pass
            ):
                try:
                    api = KucoinFuturesAPI(api_key, api_secret, api_pass)

                    side = "buy" if final_signal == "BUY" else "sell"

                    api.place_order(
                        symbol=symbol,
                        side=side,
                        size=1,
                        leverage=leverage_choice
                    )

                except Exception as e:
                    st.error(f"خطا در اجرای معامله {symbol}: {str(e)}")

        progress.progress((i + 1) / len(symbols))

    st.divider()

    if results:

        st.success(f"{len(results)} ستاپ قوی پیدا شد")

        sorted_results = sorted(results, key=lambda x: x["confidence"], reverse=True)

        for r in sorted_results:

            if r["confidence"] >= 90:
                st.success(r)
            elif r["confidence"] >= 80:
                st.warning(r)
            else:
                st.info(r)

    else:
        st.error("ستاپ مناسب پیدا نشد")
