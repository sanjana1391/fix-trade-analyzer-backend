from datetime import datetime
from app.services.trade_search import search_trade_id
from app.services.lifecycle_service import extract_timestamp

def build_trade_export(trade_id: str, summary: str):
    """
    Build a text export containing:
    - Ordered FIX messages
    - Summary at the bottom
    """

    search_results = search_trade_id(trade_id)

    if not search_results:
        return None

    # Sort FIX logs by timestamp
    sorted_logs = sorted(
        search_results,
        key=lambda x: extract_timestamp(x["raw_fix"]) or datetime.max
    )

    lines = []
    lines.append(f"TRADE ID: {trade_id}")
    lines.append("=" * 50)
    lines.append("")
    lines.append("FIX MESSAGES (TIME ORDERED)")
    lines.append("")

    current_file = None

    for entry in sorted_logs:
        file_name = entry["file"]
        raw_fix = entry["raw_fix"]

        if file_name != current_file:
            lines.append(f"\n--- {file_name} ---")
            current_file = file_name

        ts = extract_timestamp(raw_fix)
        ts_str = ts.strftime("%Y-%m-%d %H:%M:%S") if ts else "UNKNOWN_TIME"

        lines.append(f"{ts_str} | {raw_fix}")

    lines.append("\n" + "=" * 50)
    lines.append("SUMMARY")
    lines.append("")
    lines.append(summary if summary else "No summary available.")

    return "\n".join(lines)
