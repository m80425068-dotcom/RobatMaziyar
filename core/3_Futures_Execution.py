import streamlit as st
from core.futures_api import KucoinFuturesAPI
from core.market_registry import MarketRegistry

st.set_page_config(layout="wide")
st.title("⚡ اجرای معاملات فیوچرز واقعی")

# ---------------- انتخاب ارز ----------------

symbols = MarketRegistry.get_symbols()
symbol = st.selectbox("انتخاب ارز برای معامله", symbols)

# ---------------- ورود اطلاعات API ----------------

st.subheader("🔐 اتصال به حساب فیوچرز")

api_key = st.text_input("API KEY")
api_secret = st.text_input("API SECRET", type="password")
api_pass = st.text_input("API PASSPHRASE", type="password")

# ---------------- تنظیمات معامله ----------------

st.subheader("⚙ تنظیمات معامله")

side = st.selectbox("نوع معامله", ["BUY", "SELL"])
leverage = st.selectbox("اهرم", [5, 10, 20, 50])
size = st.number_input("حجم قرارداد (Size)", min_value=1, value=1)

order_type = st.selectbox("نوع سفارش", ["Market", "Limit"])
price = None

if order_type == "Limit":
    price = st.number_input("قیمت سفارش Limit", min_value=0.0, value=0.0)

# ---------------- دکمه اجرا ----------------

execute = st.button("🚀 اجرای معامله")

# ---------------- اجرای سفارش ----------------

if execute:

    if not api_key or not api_secret or not api_pass:
        st.error("اطلاعات API کامل نیست")
        st.stop()

    api = KucoinFuturesAPI(api_key, api_secret, api_pass)

    try:
        result = api.place_order(
            symbol=symbol,
            side=side.lower(),
            size=size,
            leverage=leverage,
            price=price if order_type == "Limit" else None
        )

        st.success("سفارش ارسال شد")
        st.json(result)

    except Exception as e:
        st.error("خطا در ارسال سفارش")
        st.write(str(e))

# ---------------- بستن پوزیشن ----------------

st.divider()
st.subheader("❌ بستن پوزیشن فعال")

close_btn = st.button("بستن پوزیشن")

if close_btn:

    api = KucoinFuturesAPI(api_key, api_secret, api_pass)

    try:
        result = api.close_position(symbol)
        st.success("پوزیشن بسته شد")
        st.json(result)

    except Exception as e:
        st.error("خطا در بستن پوزیشن")
        st.write(str(e))
