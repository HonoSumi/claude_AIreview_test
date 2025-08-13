import subprocess
from datetime import datetime

def analyze_logs():
    print("Log Analysis Tool")
    print(f"Current time: {datetime.now()}")
    
    service = input("Enter service name (nginx/mysql): ").strip()
    time_filter = input("Filter logs from last N minutes: ").strip()
    
    

if __name__ == "__main__":
    analyze_logs()