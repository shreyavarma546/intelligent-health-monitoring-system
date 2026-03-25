from flask import Flask, render_template, request, redirect, url_for
from rules_engine import RulesEngine
from input_module import InputHandler
from alert_system import get_alert_summary_data
from utils import plot_health_trends
import os
import json
from datetime import datetime

app = Flask(__name__)

# Initialize logic
input_handler = InputHandler(data_dir="data")
engine = RulesEngine()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/input', methods=['GET'])
def input_form():
    return render_template('input.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    try:
        # Extract form data
        data = {
            "age": int(request.form.get('age')) if request.form.get('age') else None,
            "heart_rate": float(request.form.get('heart_rate')),
            "systolic_bp": float(request.form.get('systolic_bp')),
            "diastolic_bp": float(request.form.get('diastolic_bp')),
            "temperature": float(request.form.get('temperature')),
            "spo2": float(request.form.get('spo2')),
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        # Save to history
        input_handler.save_to_history(data)
        
        # Evaluate
        alerts = engine.evaluate(data)
        summary = get_alert_summary_data(data, alerts)
        
        # Store in basic file/temporary global for this prototype instead of session to avoid secret_key requirement
        with open(os.path.join(input_handler.data_dir, 'last_result.json'), 'w') as f:
            json.dump({'data': data, 'summary': summary}, f)
            
        return redirect(url_for('results'))
    except Exception as e:
        return f"Error processing data: {str(e)}", 400

@app.route('/analyze_sample/<int:sample_id>')
def analyze_sample(sample_id):
    sample_file = os.path.join("data", "sample_inputs.json")
    samples = input_handler.load_sample_data(sample_file)
    if not samples or sample_id >= len(samples):
        return "Sample not found", 404
        
    sample = samples[sample_id]
    sample['timestamp'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    input_handler.save_to_history(sample)
    alerts = engine.evaluate(sample)
    summary = get_alert_summary_data(sample, alerts)
    
    with open(os.path.join(input_handler.data_dir, 'last_result.json'), 'w') as f:
        json.dump({'data': sample, 'summary': summary}, f)
        
    return redirect(url_for('results'))

@app.route('/results')
def results():
    try:
        with open(os.path.join(input_handler.data_dir, 'last_result.json'), 'r') as f:
            res = json.load(f)
        return render_template('results.html', data=res['data'], summary=res['summary'])
    except Exception:
        return redirect(url_for('index'))

@app.route('/trends')
def trends():
    img_data = plot_health_trends(input_handler.history_file)
    return render_template('trends.html', img_data=img_data)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
