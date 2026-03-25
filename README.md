# Intelligent Health Monitoring System

An expert rule-based system that analyzes user health data and generates early warning alerts based on predefined medical thresholds. **Upgraded to a fully web-based interface built with Flask.**

## Features
- **Web Interface**: Clean, modern glassmorphism UI replacing the original CLI.
- **Rule-Based Inference Engine**: Uses IF-THEN determinist rules to evaluate health conditions.
- **Alert System**: Categorizes health status as NORMAL, WARNING, or CRITICAL.
- **Visualization**: Renders `matplotlib` trend graphs directly in your browser.

## Run Instructions

1. **Install Python dependencies**:
   Run the following inside the `health_monitor` directory:
   ```bash
   pip install -r requirements.txt
   ```
2. **Start the Web Server**:
   ```bash
   python app.py
   ```
3. **Open your browser** and go to:
   [http://127.0.0.1:5000](http://127.0.0.1:5000)

## How it Works
The application defines routes (e.g., `/`, `/input`, `/analyze`) using Flask. The `/analyze` endpoint extracts form data and sends it to the `RulesEngine` which evaluates constraints. The output categorizes the overall health risk and returns recommendations, displayed aesthetically on the Results page.
