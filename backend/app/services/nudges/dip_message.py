from app.schemas.plan import Plan
from app.services.guardrails.banned_phrases import enforce

def build_dip_message(plan: Plan) -> dict:
    text = (f"Markets dipped today. Your ₹{int(plan.monthly_amount)}/month plan is built for "
            f"{plan.horizon_years} years, so short falls are expected. You can also lower the amount instead of stopping.")
    return {"message": enforce(text)}
