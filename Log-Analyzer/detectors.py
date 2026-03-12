def is_suspicious_event(event):
    failed_login = event.get("eventName") == "ConsoleLogin" and event.get("status") == "Failed"
    privilege_change = event.get("eventName") in ["AddUserToGroup", "AttachRolePolicy"]

    return failed_login or privilege_change
