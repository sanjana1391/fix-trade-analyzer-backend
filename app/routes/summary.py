from fastapi import APIRouter, HTTPException
from app.services.trade_search import search_trade_id
from app.services.lifecycle_service import build_trade_lifecycle
from app.services.lifecycle_summary import summarize_lifecycle

router = APIRouter()

@router.get("/summary")
def trade_summary(trade_id: str):
    if not trade_id:
        raise HTTPException(status_code=400, detail="trade_id is required")

    search_results = search_trade_id(trade_id)

    if not search_results:
        return {
            "trade_id": trade_id,
            "summary": "No FIX messages found for this trade."
        }

    lifecycle = build_trade_lifecycle(search_results)
    summary = summarize_lifecycle(lifecycle)

    return {
        "trade_id": trade_id,
        "summary": summary,
        "event_count": len(lifecycle)
    }
