from fastapi import APIRouter
from app.services.fix_decoder import decode_fix_message

router = APIRouter()

@router.post("/decode")
def decode_fix(raw_fix: str):
    return decode_fix_message(raw_fix)
