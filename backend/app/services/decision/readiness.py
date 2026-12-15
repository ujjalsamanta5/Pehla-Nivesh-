from app.schemas.plan import Facts

def readiness_score(f: Facts) -> float:
    """Rule-based stand-in; replaced by trained model after pilot."""
    score = 0.5
    score += 0.1 if f.monthly_surplus >= 3000 else -0.1
    score -= 0.05 * (f.worry_level - 3)
    return max(0.0, min(1.0, score))
