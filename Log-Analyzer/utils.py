def extract_fields(entry):
    return {
        "timestamp": entry.get("eventTime"),
        "eventName": entry.get("eventName"),
        "user": entry.get("userIdentity", {}).get("userName"),
        "ip": entry.get("sourceIPAddress"),
        "status": entry.get("responseElements", {}).get("ConsoleLogin", "Unknown")
    }
