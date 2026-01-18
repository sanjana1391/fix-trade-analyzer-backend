from fastapi import APIRouter, HTTPException
from app.services.trade_search import search_trade_id

router = APIRouter()

@router.get("/search")
def search_trade(trade_id: str):
    if not trade_id:
        raise HTTPException(status_code=400, detail="trade_id is required")

    results = search_trade_id(trade_id)

    if not results:
        return {
            "message": "No matching FIX messages found",
            "trade_id": trade_id,
            "matches": []
        }

    return {
        "trade_id": trade_id,
        "match_count": len(results),
        "matches": results
    }
