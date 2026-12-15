from fastapi import APIRouter
from . import conversation, plan, simulation, nudges, consent, autopay

router = APIRouter()
router.include_router(conversation.router, prefix="/conversation", tags=["conversation"])
router.include_router(plan.router, prefix="/plan", tags=["plan"])
router.include_router(simulation.router, prefix="/simulation", tags=["simulation"])
router.include_router(nudges.router, prefix="/nudges", tags=["nudges"])
router.include_router(consent.router, prefix="/consent", tags=["consent"])
router.include_router(autopay.router, prefix="/autopay", tags=["autopay"])
