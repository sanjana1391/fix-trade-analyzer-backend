from datetime import datetime

# SLA thresholds (seconds) – tweakable
SLA = {
    "ack_delay": 2,        # OMS → Exchange Ack
    "fill_delay": 5,       # Partial → Full Fill
    "clearing_delay": 10   # Execution → Clearing
}


def parse_ts(ts):
    return datetime.strptime(ts, "%Y-%m-%d %H:%M:%S")


def detect_delays_and_anomalies(lifecycle: list):
    issues = []
    events = {e["event"]: e for e in lifecycle if "timestamp" in e and e["timestamp"]}

    # ---- Delay checks ----

    if "New Order Sent" in events and "Order Acknowledged" in events:
        delta = (
            parse_ts(events["Order Acknowledged"]["timestamp"]) -
            parse_ts(events["New Order Sent"]["timestamp"])
        ).total_seconds()

        if delta > SLA["ack_delay"]:
            issues.append({
                "type": "Delay",
                "stage": "Order Acknowledgement",
                "delay_seconds": delta,
                "message": "Order acknowledgement exceeded SLA"
            })

    if "Partial Fill" in events and "Full Fill" in events:
        delta = (
            parse_ts(events["Full Fill"]["timestamp"]) -
            parse_ts(events["Partial Fill"]["timestamp"])
        ).total_seconds()

        if delta > SLA["fill_delay"]:
            issues.append({
                "type": "Delay",
                "stage": "Order Execution",
                "delay_seconds": delta,
                "message": "Execution completion exceeded SLA"
            })

    if "Full Fill" in events and "Trade Cleared" in events:
        delta = (
            parse_ts(events["Trade Cleared"]["timestamp"]) -
            parse_ts(events["Full Fill"]["timestamp"])
        ).total_seconds()

        if delta > SLA["clearing_delay"]:
            issues.append({
                "type": "Delay",
                "stage": "Trade Clearing",
                "delay_seconds": delta,
                "message": "Trade clearing exceeded SLA"
            })

    # ---- Anomaly checks ----

    if "New Order Sent" in events and "Order Acknowledged" not in events:
        issues.append({
            "type": "Anomaly",
            "stage": "Acknowledgement",
            "message": "Order was sent but never acknowledged"
        })

    if "Partial Fill" in events and "Full Fill" not in events:
        issues.append({
            "type": "Anomaly",
            "stage": "Execution",
            "message": "Order was partially filled but never fully executed"
        })

    if "Full Fill" in events and "Trade Cleared" not in events:
        issues.append({
            "type": "Anomaly",
            "stage": "Clearing",
            "message": "Trade executed but not cleared"
        })

    return issues
