def classify_email(email):
    raise RuntimeError("Real AI model not connected")


def route_email(email):
    category = classify_email(email).strip()
    if category == "billing":
        return "Billing department"

    if category == "technical":
        return "IT department"

    return "General support"