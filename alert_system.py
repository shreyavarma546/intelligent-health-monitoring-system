"""
Handles alert generation, severity categorization, and user suggestions.
"""

def generate_suggestions(triggered_alerts):
    """
    Generate recommendations based on triggered alerts.
    """
    if not triggered_alerts:
        return ["Maintain a healthy lifestyle.", "Routine health checkup recommended."]
        
    suggestions = set()
    has_critical = any(alert["severity"] == "Critical" for alert in triggered_alerts)
    has_warning = any(alert["severity"] == "Warning" for alert in triggered_alerts)
    
    if has_critical:
        suggestions.add("SEEK IMMEDIATE MEDICAL HELP.")
        suggestions.add("Call emergency services if symptoms worsen.")
    elif has_warning:
        suggestions.add("Consult a doctor soon.")
        suggestions.add("Monitor your parameters regularly.")
        
    # Specific suggestions based on parameter
    for alert in triggered_alerts:
        if alert["param"] == "spo2":
            suggestions.add("Practice deep breathing exercises. If feeling breathless, seek help.")
        elif alert["param"] == "temperature":
            suggestions.add("Stay hydrated and rest.")
            
    return list(suggestions)

def determine_overall_risk(triggered_alerts):
    if any(alert["severity"] == "Critical" for alert in triggered_alerts):
        return "Critical"
    elif any(alert["severity"] == "Warning" for alert in triggered_alerts):
        return "Warning"
    return "Normal"

def get_alert_summary_data(health_data, triggered_alerts):
    """
    Returns a dictionary of the health status summary for the web view.
    """
    risk_level = determine_overall_risk(triggered_alerts)
    suggestions = generate_suggestions(triggered_alerts)
    
    return {
        "risk_level": risk_level,
        "triggered_alerts": triggered_alerts,
        "suggestions": suggestions,
        "is_normal": len(triggered_alerts) == 0
    }
