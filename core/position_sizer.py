def dynamic_position_size(confidence, regime):

    base_risk = 1  # پایه ریسک 1R

    explanation = []
    size_multiplier = 1

    # تاثیر Confidence
    if confidence >= 90:
        size_multiplier += 0.5
        explanation.append("اعتماد بسیار بالا است، افزایش حجم مجاز است")

    elif confidence >= 80:
        size_multiplier += 0.2
        explanation.append("اعتماد خوب است، افزایش جزئی حجم انجام شد")

    elif confidence < 70:
        size_multiplier -= 0.5
        explanation.append("اعتماد پایین است، کاهش حجم انجام شد")

    # تاثیر Regime
    if regime == "روند قوی":
        size_multiplier += 0.3
        explanation.append("بازار در روند قوی است، شرایط مناسب برای افزایش حجم")

    elif regime == "بازار رنج":
        size_multiplier -= 0.5
        explanation.append("بازار رنج است، کاهش حجم برای جلوگیری از ضرر")

    elif regime == "نوسان شدید":
        size_multiplier -= 0.3
        explanation.append("نوسان بالا است، کاهش حجم برای مدیریت ریسک")

    final_risk = round(base_risk * size_multiplier, 2)

    return final_risk, explanation
