def get_grade_band(percentage):
    """
    Converts percentage into a simple grade band.
    Adjust this later if your college uses a different scale.
    """
    if percentage >= 90:
        return "A+ / Excellent"
    elif percentage >= 85:
        return "A / Very Strong"
    elif percentage >= 80:
        return "A- / Strong"
    elif percentage >= 75:
        return "B+ / Good"
    elif percentage >= 70:
        return "B / Solid"
    elif percentage >= 65:
        return "C+ / Fairly Good"
    elif percentage >= 60:
        return "C / Average"
    elif percentage >= 50:
        return "D / Weak Pass"
    else:
        return "F / High Risk"


def calculate_likely_grade(evaluation_result):
    """
    Calculates an overall likely grade from criterion scores.
    """
    results = evaluation_result.get("results", [])

    if not results:
        return {"error": "No evaluation results found."}

    total_earned = 0
    total_possible = 0
    strengths = []
    weak_areas = []
    breakdown = []

    for item in results:
        criterion = item.get("criterion", "Unnamed Criterion")
        score = item.get("score_estimate", 0)
        max_score = item.get("max_score", 5)

        try:
            score = float(score)
        except:
            score = 0

        try:
            max_score = float(max_score)
        except:
            max_score = 5

        total_earned += score
        total_possible += max_score

        percent_for_item = (score / max_score * 100) if max_score > 0 else 0

        if percent_for_item >= 80:
            strengths.append(criterion)
        elif percent_for_item <= 40:
            weak_areas.append(criterion)

        breakdown.append({
            "criterion": criterion,
            "score": score,
            "max_score": max_score,
            "percent": round(percent_for_item, 1),
            "status": item.get("status", "unknown")
        })

    if total_possible == 0:
        overall_percentage = 0
    else:
        overall_percentage = round((total_earned / total_possible) * 100, 1)

    grade_band = get_grade_band(overall_percentage)
    points_at_risk = round(total_possible - total_earned, 1)

    return {
        "likely_percentage": overall_percentage,
        "grade_band": grade_band,
        "total_earned": round(total_earned, 1),
        "total_possible": round(total_possible, 1),
        "points_at_risk": points_at_risk,
        "strengths": strengths[:3],
        "weak_areas": weak_areas[:3],
        "breakdown": breakdown
    }