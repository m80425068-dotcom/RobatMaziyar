def translate_signal(signal):
    mapping = {
        "BUY": {
            "fa": "🟢 خرید",
            "color": "success"
        },
        "SELL": {
            "fa": "🔴 فروش",
            "color": "error"
        },
        "NO TRADE": {
            "fa": "⛔ عدم ورود",
            "color": "warning"
        }
    }

    return mapping.get(signal, {
        "fa": "نامشخص",
        "color": "warning"
    })
