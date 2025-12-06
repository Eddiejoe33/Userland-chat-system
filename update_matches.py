import csv
from datetime import datetime, timedelta

CSV_PATH = "/home/userland/today_matches.csv"

# Example: add new matches for today automatically
def add_today_matches():
    today = datetime.today().strftime('%d/%m/%Y')
    
    # Example matches – you can replace with real data
    matches = [
        {"Date": today, "HomeTeam": "Arsenal", "AwayTeam": "Man United", "FTHG": "2", "FTAG": "1", "FTR": "H"},
        {"Date": today, "HomeTeam": "Chelsea", "AwayTeam": "Liverpool", "FTHG": "1", "FTAG": "1", "FTR": "D"}
    ]
    
    # Open CSV in append mode
    with open(CSV_PATH, "a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["Date","HomeTeam","AwayTeam","FTHG","FTAG","FTR"])
        for match in matches:
            writer.writerow(match)
    print(f"Added {len(matches)} matches for {today}.")

# Run updater
add_today_matches()
