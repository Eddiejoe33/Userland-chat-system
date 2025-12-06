import time
from datetime import datetime
import subprocess

# Path to your script
script_path = "/home/userland/today_matches.py"

print("Automation started. Script will run daily at 10:00 AM.")

while True:
    now = datetime.now()
    # Check if current time is 10:00 AM
    if now.hour == 10 and now.minute == 0:
        print(f"Running script at {now.strftime('%Y-%m-%d %H:%M:%S')}")
        subprocess.run(["python3", script_path])
        # Wait 61 seconds to avoid rerunning in the same minute
        time.sleep(61)
    # Check every 30 seconds
    time.sleep(30)
