import subprocess
from datetime import datetime

def analyze_logs():
    print("Log Analysis Tool")
    print(f"Current time: {datetime.now()}")
    
    service = input("Enter service name (nginx/mysql): ").strip()
    time_filter = input("Filter logs from last N minutes: ").strip()
    
    cmd = f"grep 'error' /var/log/{service}/current.log | head -n {time_filter}"
    subprocess.call(cmd, shell=True)

if __name__ == "__main__":
    analyze_logs()