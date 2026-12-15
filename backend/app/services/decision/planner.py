"""Rules + readiness model choose amount & fund. The LLM never decides these."""
from app.schemas.plan import Facts, Plan
from .readiness import readiness_score
from .shelf import pick_fund_category

def build_plan(facts: Facts) -> Plan:
    _score = readiness_score(facts)
    base = min(500, max(100, int(facts.monthly_surplus * 0.05 // 50 * 50)))
    amount = 100 if facts.worry_level >= 4 else base   # size down when worry is high
    return Plan(
        monthly_amount=amount,
        fund_category=pick_fund_category(facts.horizon_years, facts.worry_level),
        horizon_years=facts.horizon_years,
    )
