# FIX tag → name mapping (minimal but realistic)
FIX_TAGS = {
    "8": "BeginString",
    "9": "BodyLength",
    "35": "MsgType",
    "49": "SenderCompID",
    "56": "TargetCompID",
    "11": "ClOrdID",
    "17": "ExecID",
    "37": "OrderID",
    "39": "OrdStatus",
    "54": "Side",
    "55": "Symbol",
    "38": "OrderQty",
    "32": "LastQty",
    "44": "Price",
    "150": "ExecType",
    "571": "TradeID"
}

# Enum decoding
MSG_TYPE = {
    "D": "New Order Single",
    "8": "Execution Report",
    "AE": "Trade Capture Report"
}

EXEC_TYPE = {
    "0": "New",
    "1": "Partial Fill",
    "2": "Fill",
    "F": "Trade"
}

ORD_STATUS = {
    "0": "New",
    "1": "Partially Filled",
    "2": "Filled",
    "8": "Rejected"
}

SIDE = {
    "1": "Buy",
    "2": "Sell"
}
