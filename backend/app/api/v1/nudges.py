from fastapi import APIRouter
from app.schemas.plan import Plan
from app.services.nudges.dip_message import build_dip_message

router = APIRouter()

@router.post("/dip-message")
def dip_message(plan: Plan):
    return build_dip_message(plan)
