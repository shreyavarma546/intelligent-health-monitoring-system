"""
Inference engine for the rule-based expert system.
Evaluates health data against defined rules.
"""

# Store rules in a structured format (list of dictionaries)
# Each rule has a parameter, condition, threshold, resulting alert, and severity.
RULES = [
    {"param": "heart_rate", "condition": ">", "threshold": 100, "alert": "High Heart Rate (Tachycardia)", "severity": "Warning"},
    {"param": "heart_rate", "condition": ">", "threshold": 130, "alert": "Critical High Heart Rate", "severity": "Critical"},
    {"param": "heart_rate", "condition": "<", "threshold": 60, "alert": "Low Heart Rate (Bradycardia)", "severity": "Warning"},
    
    {"param": "systolic_bp", "condition": ">", "threshold": 140, "alert": "High Systolic Blood Pressure", "severity": "Warning"},
    {"param": "systolic_bp", "condition": ">", "threshold": 180, "alert": "Critical High Blood Pressure (Crisis)", "severity": "Critical"},
    
    {"param": "diastolic_bp", "condition": ">", "threshold": 90, "alert": "High Diastolic Blood Pressure", "severity": "Warning"},
    {"param": "diastolic_bp", "condition": ">", "threshold": 120, "alert": "Critical Diastolic Blood Pressure", "severity": "Critical"},
    
    {"param": "temperature", "condition": ">", "threshold": 38.0, "alert": "Fever Detected", "severity": "Warning"},
    {"param": "temperature", "condition": ">", "threshold": 39.5, "alert": "High Fever Detected", "severity": "Critical"},
    {"param": "temperature", "condition": "<", "threshold": 35.0, "alert": "Hypothermia Detected", "severity": "Critical"},

    {"param": "spo2", "condition": "<", "threshold": 92, "alert": "Low Oxygen Level (Warning)", "severity": "Warning"},
    {"param": "spo2", "condition": "<", "threshold": 88, "alert": "Critical Low Oxygen Level", "severity": "Critical"}
]

class RulesEngine:
    def __init__(self, rules=RULES):
        self.rules = rules

    def evaluate(self, health_data):
        """
        Evaluate the health data against the rule set.
        health_data: dictionary containing health parameters.
        Returns: list of triggered alerts
        """
        triggered_alerts = []
        for rule in self.rules:
            param = rule["param"]
            if param in health_data and health_data[param] is not None:
                value = float(health_data[param])
                threshold = float(rule["threshold"])
                condition = rule["condition"]
                
                # Evaluate the condition
                if condition == ">" and value > threshold:
                    triggered_alerts.append(rule)
                elif condition == "<" and value < threshold:
                    triggered_alerts.append(rule)
                elif condition == ">=" and value >= threshold:
                    triggered_alerts.append(rule)
                elif condition == "<=" and value <= threshold:
                    triggered_alerts.append(rule)
                elif condition == "==" and value == threshold:
                    triggered_alerts.append(rule)
                    
        return self._filter_redundant_alerts(triggered_alerts)

    def _filter_redundant_alerts(self, alerts):
        """
        Filter out warning alerts if a critical alert for the same parameter exists.
        """
        final_alerts = []
        # Group by param
        param_map = {}
        for alert in alerts:
            param = alert["param"]
            if param not in param_map:
                param_map[param] = []
            param_map[param].append(alert)
            
        for param, param_alerts in param_map.items():
            criticals = [a for a in param_alerts if a["severity"] == "Critical"]
            if criticals:
                # Add only the most severe
                final_alerts.extend(criticals)
            else:
                final_alerts.extend(param_alerts)
                
        return final_alerts
