import os

UPLOAD_DIR = "uploads"

def search_trade_id(trade_id: str):
    """
    Recursively searches all extracted log files for the given trade_id.
    """

    matches = []

    if not os.path.exists(UPLOAD_DIR):
        return matches

    for root, _, files in os.walk(UPLOAD_DIR):
        for file_name in files:

            # Skip zip files
            if file_name.endswith(".zip"):
                continue

            file_path = os.path.join(root, file_name)

            try:
                with open(file_path, "r", errors="ignore") as file:
                    for line_number, line in enumerate(file, start=1):
                        if trade_id in line:
                            matches.append({
                                "file": file_name,
                                "path": file_path,
                                "line_number": line_number,
                                "raw_fix": line.strip()
                            })
            except Exception:
                continue

    return matches
