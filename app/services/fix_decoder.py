from app.models.fix_tags import FIX_TAGS, MSG_TYPE, EXEC_TYPE, ORD_STATUS, SIDE

SOH = "|"

def parse_fix_message(raw_fix: str):
    """
    Parses raw FIX message into tag-value dict
    """
    parsed = {}

    fields = raw_fix.split(SOH)
    for field in fields:
        if "=" in field:
            tag, value = field.split("=", 1)
            parsed[tag] = value

    return parsed


def decode_fix_message(raw_fix: str):
    parsed = parse_fix_message(raw_fix)

    decoded = {}
    enriched = {}

    for tag, value in parsed.items():
        tag_name = FIX_TAGS.get(tag, f"Unknown({tag})")
        decoded[tag_name] = value

    # Enrich enums
    if "MsgType" in decoded:
        enriched["Message Type"] = MSG_TYPE.get(decoded["MsgType"], decoded["MsgType"])

    if "ExecType" in decoded:
        enriched["Execution Type"] = EXEC_TYPE.get(decoded["ExecType"], decoded["ExecType"])

    if "OrdStatus" in decoded:
        enriched["Order Status"] = ORD_STATUS.get(decoded["OrdStatus"], decoded["OrdStatus"])

    if "Side" in decoded:
        enriched["Side"] = SIDE.get(decoded["Side"], decoded["Side"])

    return {
        "raw_fix": raw_fix,
        "parsed": parsed,
        "decoded": decoded,
        "enriched": enriched
    }
