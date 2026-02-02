from datetime import datetime

def evaluate_system_mode(state):
    hr = state["health"]["hr"]
    spo2 = state["health"]["spo2"]

    alerts = state.get("alerts", [])

    if spo2 < 85:
        alerts.append({
            "type": "CRITICAL",
            "message": "SpO₂ dropped below safe level",
            "time": datetime.now().strftime("%H:%M:%S")
        })
        state["alerts"] = alerts
        return "CRITICAL"

    if hr <= 0:
        alerts.append({
            "type": "FATAL",
            "message": "No heart rate detected",
            "time": datetime.now().strftime("%H:%M:%S")
        })
        state["alerts"] = alerts
        return "CRITICAL"

    return "NORMAL"
