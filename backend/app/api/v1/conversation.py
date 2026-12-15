from fastapi import APIRouter
from app.schemas.conversation import UnderstandRequest
from app.services.conversation.extractor import extract_facts

router = APIRouter()

@router.post("/understand")
def understand(req: UnderstandRequest):
    return extract_facts(req.text, req.lang)
