# core/leverage_engine.py

def calculate_confidence(signal_data: dict) -> int:
    """
    محاسبه امتیاز اعتماد (0 تا 100)
    """

    score = 0

    if signal_data.get("trend_alignment"):
        score += 20

    if signal_data.get("multi_timeframe"):
        score += 15

    if signal_data.get("order_block"):
        score += 15

    if signal_data.get("engulfing") or signal_data.get("hammer"):
        score += 10

    if signal_data.get("liquidity_sweep"):
        score += 15

    if signal_data.get("smart_money"):
        score += 15

    if signal_data.get("volume_spike"):
        score += 10

    if signal_data.get("adx_strong"):
        score += 10

    return min(score, 100)


def classify_leverage(confidence: int) -> dict:
    """
    تعیین سطح اهرم بر اساس امتیاز
    """

    if confidence >= 85:
        return {
            "mode": "20x–50x",
            "label": "Sniper Mode",
            "risk": "High Risk – Professional Only"
        }

    elif confidence >= 75:
        return {
            "mode": "10x–20x",
            "label": "Aggressive Mode",
            "risk": "Medium Risk"
        }

    elif confidence >= 65:
        return {
            "mode": "5x–10x",
            "label": "Safe Mode",
            "risk": "Controlled Risk"
        }

    else:
        return {
            "mode": "No Trade",
            "label": "Weak Setup",
            "risk": "Avoid Trading"
        }


def leverage_decision(signal_data: dict) -> dict:
    """
    خروجی نهایی موتور اهرم
    """

    confidence = calculate_confidence(signal_data)
    leverage_info = classify_leverage(confidence)

    return {
        "confidence": confidence,
        "leverage_mode": leverage_info["mode"],
        "mode_label": leverage_info["label"],
        "risk_level": leverage_info["risk"]
    }
