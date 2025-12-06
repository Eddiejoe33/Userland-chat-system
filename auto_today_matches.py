import requests
import csv
import io
from datetime import datetime
import time

# URL of EPL 2025/26 season CSV
csv_url = "https://www.football-data.co.uk/mmz4281/2526/E0.csv"
csv_path = "/home/userland/today_matches.csv"

def get_today_matches():
    try:
        response = requests.get(csv_url)
        response.raise_for_status()
    except Exception as e:
        print("Error downloading CSV:", e)
        return

    data = response.content.decode('utf-8')
    reader = csv.DictReader(io.StringIO(data))

    today_str = datetime.today().strftime('%d/%m/%Y')

    matches_found = False
    with open(csv_path, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['Date', 'HomeTeam', 'AwayTeam', 'FTHG', 'FTAG', 'FTR'])
        for row in reader:
            if row['Date'] == today_str:
                writer.writerow([row['Date'], row['HomeTeam'], row['AwayTeam'],
                                 row['FTHG'], row['FTAG'], row['FTR']])
                print(row['Date'], row['HomeTeam'], row['AwayTeam'], row['FTHG'], row['FTAG'], row['FTR'])
                matches_found = True

    if not matches_found:
        print("No matches today.")

# ----- Automation loop -----
print("Automation started. Script will run daily at 10:00 AM.")
while True:
    now = datetime.now()
    if now.hour == 10 and now.minute == 0:
        print(f"Running script at {now.strftime('%Y-%m-%d %H:%M:%S')}")
        get_today_matches()
        time.sleep(61)  # Avoid rerunning in the same minute
    time.sleep(30)  # Check every 30 seconds
