from fastapi import APIRouter
from app.schemas.plan import Facts
from app.services.decision.planner import build_plan

router = APIRouter()

@router.post("")
def create_plan(facts: Facts):
    return build_plan(facts)
