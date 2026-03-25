"""
Main entry point for the Intelligent Health Monitoring System.
Integrates input module, rules engine, and alert system.
"""
import os
import sys

from input_module import InputHandler
from rules_engine import RulesEngine
from alert_system import print_alert_summary
from utils import plot_health_trends

def main():
    print("=" * 50)
    print("Welcome to the Intelligent Health Monitoring System")
    print("=" * 50)
    
    # Initialize logic modules
    input_handler = InputHandler(data_dir="data")
    engine = RulesEngine()
    
    while True:
        print("\nMenu:")
        print("1. Enter new health data manually")
        print("2. Run sample test cases (from JSON)")
        print("3. View health trends (Graphs)")
        print("4. Exit")
        
        choice = input("Select an option (1-4): ")
        
        if choice == '1':
            data = input_handler.get_manual_input()
            if data:
                alerts = engine.evaluate(data)
                print_alert_summary(data, alerts)
                
                # Save to history
                input_handler.save_to_history(data)
                print("-> Data saved to history.")
                
        elif choice == '2':
            sample_file = os.path.join("data", "sample_inputs.json")
            samples = input_handler.load_sample_data(sample_file)
            if not samples:
                print("No samples found.")
                continue
                
            for idx, sample in enumerate(samples):
                print(f"\nEvaluating Sample {idx + 1}: {sample.get('description', 'Unknown')}")
                alerts = engine.evaluate(sample)
                print_alert_summary(sample, alerts)
                # Save to history for trend plotting later
                input_handler.save_to_history(sample)
            print("-> All samples saved to history.")
                
        elif choice == '3':
            print("Generating trend graphs...")
            plot_health_trends(input_handler.history_file)
            
        elif choice == '4':
            print("Exiting system. Stay healthy!")
            sys.exit(0)
            
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
