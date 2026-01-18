from datetime import datetime
from app.services.fix_decoder import parse_fix_message

# ----------------------------
# Constants
# ----------------------------

TIMESTAMP_FORMAT = "%Y-%m-%d %H:%M:%S"

# ----------------------------
# Helper functions
# ----------------------------

def extract_timestamp(raw_fix: str):
    """
    Extract timestamp from the beginning of a log line.
    Expected format: YYYY-MM-DD HH:MM:SS
    """
    try:
        ts_str = raw_fix[:19]
        return datetime.strptime(ts_str, TIMESTAMP_FORMAT)
    except Exception:
        return None


def detect_system(file_name: str):
    """
    Detect source system based on log file name.
    """
    name = file_name.lower()

    if "oms" in name:
        return "OMS"
    if "exchange" in name:
        return "EXCHANGE"
    if "clearing" in name:
        return "CLEARING"

    return "UNKNOWN"


def classify_event(parsed_fix: dict, system: str):
    """
    Classify FIX message into a lifecycle event
    based on system and FIX tags.
    """
    msg_type = parsed_fix.get("35")
    exec_type = parsed_fix.get("150")
    ord_status = parsed_fix.get("39")

    # OMS
    if system == "OMS":
        if msg_type == "D":
            return "New Order Sent"

    # Exchange
    if system == "EXCHANGE":
        if msg_type == "8":
            if exec_type == "0":
                return "Order Acknowledged"
            if exec_type == "1":
                return "Partial Fill"
            if exec_type == "2":
                return "Full Fill"
            if ord_status == "8":
                return "Order Rejected"

    # Clearing
    if system == "CLEARING":
        if msg_type == "AE":
            return "Trade Cleared"

    return None


# ----------------------------
# Flat lifecycle (optional)
# ----------------------------

def build_trade_lifecycle(search_results: list):
    """
    Build a flat, time-ordered lifecycle list.
    """
    lifecycle = []

    for entry in search_results:
        raw_fix = entry["raw_fix"]
        parsed = parse_fix_message(raw_fix)

        system = detect_system(entry["file"])
        event = classify_event(parsed, system)

        if not event:
            continue

        timestamp = extract_timestamp(raw_fix)

        lifecycle.append({
            "timestamp": timestamp.strftime(TIMESTAMP_FORMAT) if timestamp else None,
            "event": event,
            "system": system,
            "file": entry["file"],
            "raw_fix": raw_fix
        })

    lifecycle.sort(
        key=lambda x: (
            datetime.strptime(x["timestamp"], TIMESTAMP_FORMAT)
            if x["timestamp"] else datetime.max
        )
    )

    return lifecycle


# ----------------------------
# Grouped lifecycle (USED BY UI)
# ----------------------------

def build_trade_lifecycle_by_file(search_results: list):
    """
    Group lifecycle events by log file.
    """
    grouped = {}

    for entry in search_results:
        raw_fix = entry["raw_fix"]
        parsed = parse_fix_message(raw_fix)

        system = detect_system(entry["file"])
        event = classify_event(parsed, system)

        if not event:
            continue

        timestamp = extract_timestamp(raw_fix)
        file_name = entry["file"]

        grouped.setdefault(file_name, []).append({
            "timestamp": timestamp.strftime(TIMESTAMP_FORMAT) if timestamp else None,
            "event": event,
            "system": system,
            "raw_fix": raw_fix
        })

    return grouped
