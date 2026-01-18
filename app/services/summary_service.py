from app.services.trade_search import search_trade_id
from app.services.lifecycle_service import build_trade_lifecycle

def generate_trade_summary(trade_id: str):
    """
    Generate a human-readable summary for a trade.
    """

    search_results = search_trade_id(trade_id)

    if not search_results:
        return {
            "trade_id": trade_id,
            "summary": "",
            "event_count": 0
        }

    lifecycle = build_trade_lifecycle(search_results)
    events = [e["event"] for e in lifecycle]

    parts = []

    if "New Order Sent" in events:
        parts.append("The order was submitted")
    if "Order Acknowledged" in events:
        parts.append("and acknowledged by the exchange")
    if "Partial Fill" in events:
        parts.append("It was partially filled")
    if "Full Fill" in events:
        parts.append("before being fully executed")
    if "Trade Cleared" not in events:
        parts.append("Clearing confirmation was not detected")

    summary = " ".join(parts) + "."

    return {
        "trade_id": trade_id,
        "summary": summary,
        "event_count": len(events)
    }
