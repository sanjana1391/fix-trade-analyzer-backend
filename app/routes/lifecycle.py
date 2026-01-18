from fastapi import APIRouter, HTTPException
from app.services.trade_search import search_trade_id
from app.services.lifecycle_service import build_trade_lifecycle
from app.services.lifecycle_service import build_trade_lifecycle_by_file

router = APIRouter()

@router.get("/lifecycle")
def trade_lifecycle(trade_id: str):
    if not trade_id:
        raise HTTPException(status_code=400, detail="trade_id is required")

    search_results = search_trade_id(trade_id)

    if not search_results:
        return {
            "trade_id": trade_id,
            "message": "No FIX messages found"
        }

    lifecycle = build_trade_lifecycle(search_results)

    return {
        "trade_id": trade_id,
        "event_count": len(lifecycle),
        "lifecycle": lifecycle
    }

@router.get("/lifecycle/grouped")
def trade_lifecycle_grouped(trade_id: str):
    search_results = search_trade_id(trade_id)

    if not search_results:
        return {
            "trade_id": trade_id,
            "files": {}
        }

    grouped = build_trade_lifecycle_by_file(search_results)

    return {
        "trade_id": trade_id,
        "files": grouped
    }