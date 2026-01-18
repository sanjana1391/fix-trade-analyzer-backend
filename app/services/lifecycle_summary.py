def summarize_lifecycle(lifecycle_events: list):
    """
    Generates a plain-English summary from lifecycle events.
    """

    events = [e["event"] for e in lifecycle_events]

    if not events:
        return "No lifecycle events were found for this trade."

    summary_parts = []

    if "New Order Sent" in events:
        summary_parts.append("The order was successfully submitted")

    if "Order Acknowledged" in events:
        summary_parts.append("and acknowledged by the exchange")

    if "Partial Fill" in events and "Full Fill" in events:
        summary_parts.append(
            "It was partially filled before being fully executed"
        )
    elif "Partial Fill" in events:
        summary_parts.append("It was partially filled")
    elif "Full Fill" in events:
        summary_parts.append("It was fully executed")

    if "Order Rejected" in events:
        summary_parts.append("However, the order was rejected")

    if "Trade Cleared" in events:
        summary_parts.append("and the trade was successfully cleared")

    # Build final sentence
    summary = ". ".join(summary_parts) + "."

    return summary

def summarize_per_file(grouped_events: dict):
    summaries = {}

    for file, events in grouped_events.items():
        event_names = {e["event"] for e in events}

        if "Trade Cleared" in event_names:
            summaries[file] = "Clearing activity completed for this trade"
        elif "Full Fill" in event_names:
            summaries[file] = "Trade execution handled by this system"
        elif "New Order Sent" in event_names:
            summaries[file] = "Order originated from this system"
        else:
            summaries[file] = "Supporting trade-related activity"

    return summaries

