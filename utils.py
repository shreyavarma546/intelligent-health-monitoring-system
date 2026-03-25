"""
Utility functions for data visualization.
"""
import os
import io
import base64

def plot_health_trends(csv_path):
    """
    Plots the health trends from the history CSV and returns it as a base64 string.
    """
    if not os.path.exists(csv_path):
        return None

    try:
        import matplotlib
        matplotlib.use('Agg') # Headless backend
        import pandas as pd
        import matplotlib.pyplot as plt
    except ImportError:
        return None

    try:
        df = pd.read_csv(csv_path)
        if df.empty:
            return None
            
        # Ensure timestamp is datetime
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        df = df.sort_values(by='timestamp')

        fig, axs = plt.subplots(2, 2, figsize=(10, 6))
        
        # We style it to look modern
        fig.patch.set_facecolor('#0f172a')
        
        for ax in axs.flat:
            ax.set_facecolor('#1e293b')
            ax.tick_params(colors='#f8fafc', labelsize=8)
            ax.xaxis.label.set_color('#f8fafc')
            ax.yaxis.label.set_color('#f8fafc')
            ax.title.set_color('#f8fafc')
            for spine in ax.spines.values():
                spine.set_color('#334155')

        # Plot Heart Rate
        axs[0, 0].plot(df['timestamp'], df['heart_rate'], marker='o', color='#ff4d4f')
        axs[0, 0].set_title('Heart Rate (bpm)', fontsize=10)
        axs[0, 0].tick_params(axis='x', rotation=45)

        # Plot Blood Pressure
        axs[0, 1].plot(df['timestamp'], df['systolic_bp'], marker='o', label='Systolic', color='#1890ff')
        axs[0, 1].plot(df['timestamp'], df['diastolic_bp'], marker='x', label='Diastolic', color='#13c2c2')
        axs[0, 1].set_title('Blood Pressure (mmHg)', fontsize=10)
        axs[0, 1].legend(fontsize=8, facecolor='#1e293b', edgecolor='#334155', labelcolor='#f8fafc')
        axs[0, 1].tick_params(axis='x', rotation=45)

        # Plot Temperature
        axs[1, 0].plot(df['timestamp'], df['temperature'], marker='o', color='#faad14')
        axs[1, 0].set_title('Temperature (°C)', fontsize=10)
        axs[1, 0].tick_params(axis='x', rotation=45)

        # Plot SpO2
        axs[1, 1].plot(df['timestamp'], df['spo2'], marker='o', color='#52c41a')
        axs[1, 1].set_title('SpO2 (%)', fontsize=10)
        axs[1, 1].tick_params(axis='x', rotation=45)

        plt.tight_layout()
        
        # Save to BytesIO
        buf = io.BytesIO()
        plt.savefig(buf, format='png', dpi=100, facecolor=fig.get_facecolor(), transparent=False)
        buf.seek(0)
        img_base64 = base64.b64encode(buf.getvalue()).decode('utf-8')
        plt.close(fig)
        return img_base64
    except Exception as e:
        print(f"Error plotting trends: {e}")
        return None
