from fastapi import APIRouter
router = APIRouter()

@router.post("")
def record_consent():
    # TODO: persist purpose-limited DPDP consent with timestamp + version
    return {"status": "recorded"}
