"""
تبدیل امتیاز به تصمیم معاملاتی
"""

def generate_pro_signal(score):

    if score >= 50:
        return "STRONG_BUY"
    elif score >= 25:
        return "BUY"
    elif score <= -50:
        return "STRONG_SELL"
    elif score <= -25:
        return "SELL"
    else:
        return "NO_TRADE"
