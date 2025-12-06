from pathlib import Path
import csv
from datetime import datetime

# Paths
CSV_PATH = Path("/home/userland/today_matches.csv")
TIP_FILE = Path("/home/userland/daily_tips.txt")

today_str = datetime.now().strftime("%d/%m/%Y")
matches_today = []

# Read CSV
with open(CSV_PATH, newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    print("DEBUG: CSV content")
    for row in reader:
        print(row)  # shows each row
        if row['Date'] == today_str and row['Sport'] == "Basketball":
            matches_today.append(f"{row['Home Team']} vs {row['Away Team']}")

# Prepare tip
if matches_today:
    tip_today = " | ".join(matches_today)
else:
    tip_today = "No matches today."

tip_with_date = f"{today_str} Tip: {tip_today}"

# Save tip to file
TIP_FILE.touch(exist_ok=True)
with open(TIP_FILE, "a", encoding="utf-8") as f:
    f.write(tip_with_date + "\n")

# Display dashboard
print(" ^=^o^` Basketball Tips Dashboard  ^=^o^`")
print("="*40)
print(tip_with_date)
print("="*40)
