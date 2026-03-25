"""
Handles manual input, sample data loading, and saving to CSV.
"""
import json
import csv
import os
from datetime import datetime

class InputHandler:
    def __init__(self, data_dir="data"):
        self.data_dir = data_dir
        
        # We need an absolute path to the data dir from the project root.
        base_dir = os.path.dirname(os.path.abspath(__file__))
        self.full_data_dir = os.path.join(base_dir, self.data_dir)
        self.history_file = os.path.join(self.full_data_dir, "history.csv")
        
        # Ensure data dir exists
        if not os.path.exists(self.full_data_dir):
            os.makedirs(self.full_data_dir)

    def load_sample_data(self, json_path):
        """Load sample cases from a JSON file."""
        base_dir = os.path.dirname(os.path.abspath(__file__))
        full_json_path = os.path.join(base_dir, json_path)
        
        if not os.path.exists(full_json_path):
            print(f"Sample data file {full_json_path} not found.")
            return []
        with open(full_json_path, 'r') as f:
            return json.load(f)

    def save_to_history(self, health_data):
        """Save a health record to the CSV history."""
        file_exists = os.path.exists(self.history_file)
        
        if 'timestamp' not in health_data:
            health_data['timestamp'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        fieldnames = ['timestamp', 'age', 'heart_rate', 'systolic_bp', 'diastolic_bp', 'temperature', 'spo2']

        with open(self.history_file, 'a', newline='') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            if not file_exists:
                writer.writeheader()
            
            # Write only the relevant fields
            row = {field: health_data.get(field, "") for field in fieldnames}
            writer.writerow(row)

    def get_manual_input(self):
        """Gather health parameters via CLI input."""
        print("\n--- Enter Patient Health Data ---")
        try:
            age_str = input("Age (optional, press enter to skip): ")
            age = int(age_str) if age_str.strip() else None
            
            hr = float(input("Heart Rate (bpm): "))
            sys_bp = float(input("Systolic Blood Pressure (mmHg): "))
            dia_bp = float(input("Diastolic Blood Pressure (mmHg): "))
            temp = float(input("Body Temperature (C): "))
            spo2 = float(input("Oxygen Saturation (SpO2 %): "))
            
            return {
                "age": age,
                "heart_rate": hr,
                "systolic_bp": sys_bp,
                "diastolic_bp": dia_bp,
                "temperature": temp,
                "spo2": spo2,
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
        except ValueError:
            print("Invalid input. Please enter numeric values.")
            return None
