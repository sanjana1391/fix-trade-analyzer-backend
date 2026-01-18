from fastapi import APIRouter, HTTPException
from fastapi.responses import PlainTextResponse
from app.services.export_service import build_trade_export
from app.services.summary_service import generate_trade_summary

router = APIRouter()

@router.get("/export", response_class=PlainTextResponse)
def export_trade(trade_id: str):
    summary_data = generate_trade_summary(trade_id)
    summary = summary_data.get("summary", "")

    content = build_trade_export(trade_id, summary)

    if not content:
        raise HTTPException(status_code=404, detail="Trade not found")

    return content
