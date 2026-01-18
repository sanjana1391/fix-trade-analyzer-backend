from fastapi import APIRouter, HTTPException
from app.services.trade_search import search_trade_id
from app.services.lifecycle_service import build_trade_lifecycle
from app.services.anomaly_detection import detect_delays_and_anomalies

router = APIRouter()

@router.get("/anomalies")
def trade_anomalies(trade_id: str):
    if not trade_id:
        raise HTTPException(status_code=400, detail="trade_id is required")

    search_results = search_trade_id(trade_id)

    if not search_results:
        return {
            "trade_id": trade_id,
            "issues": [],
            "message": "No FIX messages found"
        }

    lifecycle = build_trade_lifecycle(search_results)
    issues = detect_delays_and_anomalies(lifecycle)

    return {
        "trade_id": trade_id,
        "issue_count": len(issues),
        "issues": issues
    }
