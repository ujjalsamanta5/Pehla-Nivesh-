from fastapi import APIRouter
from app.schemas.plan import Plan
from app.services.simulation.monte_carlo import regret_simulation

router = APIRouter()

@router.post("/regret")
def regret(plan: Plan):
    return regret_simulation(plan.monthly_amount, plan.horizon_years, plan.fd_rate)
