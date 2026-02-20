import streamlit as st

st.set_page_config(layout="wide")
st.title("🔄 تبدیل سیگنال انگلیسی به فارسی")

st.markdown("این صفحه فقط برای تبدیل خروجی‌های BUY / SELL / NO TRADE به نسخه فارسی طراحی شده است.")

# ---------------- ورودی ----------------

signal_input = st.selectbox(
    "انتخاب سیگنال",
    ["BUY", "SELL", "NO TRADE"]
)

# ---------------- تبدیل ----------------

def translate_signal(signal):
    mapping = {
        "BUY": "🟢 خرید",
        "SELL": "🔴 فروش",
        "NO TRADE": "⛔ عدم ورود"
    }
    return mapping.get(signal, "نامشخص")

translated = translate_signal(signal_input)

# ---------------- نمایش ----------------

st.subheader("📢 خروجی فارسی")

if signal_input == "BUY":
    st.success(translated)
elif signal_input == "SELL":
    st.error(translated)
else:
    st.warning(translated)

st.markdown("---")
st.info("این ماژول جداگانه است و در صورت نیاز می‌توان آن را به موتور اصلی متصل کرد.")
