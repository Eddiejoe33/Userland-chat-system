import requests
import csv
import io
from datetime import datetime, timedelta
import time

# ----------------- CONFIG -----------------
CSV_URL = "https://www.football-data.co.uk/mmz4281/2526/E0.csv"
CSV_PATH = "/home/userland/today_matches.csv"  # Where results will be saved
CHECK_HOUR = 10  # 24-hour format (10 = 10 AM)
DAYS_AHEAD = 1  # 1 for today, 2+ for upcoming days
# -----------------------------------------

def fetch_matches():
    try:
        response = requests.get(CSV_URL)
        response.raise_for_status()
    except Exception as e:
        print("Error downloading CSV:", e)
        return

    data = response.content.decode('utf-8')
    reader = csv.DictReader(io.StringIO(data))

    today = datetime.today()
    target_dates = [(today + timedelta(days=i)).strftime('%d/%m/%Y') for i in range(DAYS_AHEAD)]

    matches_found = False
    with open(CSV_PATH, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['Date', 'HomeTeam', 'AwayTeam', 'FTHG', 'FTAG', 'FTR'])
        for row in reader:
            if row['Date'] in target_dates:
                writer.writerow([row['Date'], row['HomeTeam'], row['AwayTeam'],
                                 row['FTHG'], row['FTAG'], row['FTR']])
                print(row['Date'], row['HomeTeam'], "vs", row['AwayTeam'], "| Result:", row['FTR'])
                matches_found = True

    if not matches_found:
        print("No matches found for today/upcoming days.")

# ----- AUTOMATION LOOP -----
print(f"Automation started. Checking matches daily at {CHECK_HOUR}:00.")
while True:
    now = datetime.now()
    if now.hour == CHECK_HOUR and now.minute == 0:
        print(f"Running script at {now.strftime('%Y-%m-%d %H:%M:%S')}")
        fetch_matches()
        time.sleep(61)  # Avoid running twice in the same minute
    time.sleep(30)
