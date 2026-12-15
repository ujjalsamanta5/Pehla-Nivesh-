from fastapi import APIRouter
router = APIRouter()

@router.post("/mandate")
def create_mandate():
    # TODO: call services.integrations.upi_autopay (stubbed in pilot)
    return {"status": "stubbed"}
