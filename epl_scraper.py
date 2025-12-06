import requests
import csv
import io

# URL of EPL 2022/23 CSV file (example)
url = "https://www.football-data.co.uk/mmz4281/2223/E0.csv"

# Download CSV data
response = requests.get(url)
data = response.content.decode('utf-8')

# Parse CSV
reader = csv.DictReader(io.StringIO(data))

# Open a new CSV to save cleaned data
with open('epl_clean.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    # Write header
    writer.writerow(['Date', 'HomeTeam', 'AwayTeam', 'FTHG', 'FTAG', 'FTR'])
    
    # Write each match row
    for row in reader:
        writer.writerow([row['Date'], row['HomeTeam'], row['AwayTeam'],
                         row['FTHG'], row['FTAG'], row['FTR']])
        print(row['Date'], row['HomeTeam'], row['AwayTeam'], row['FTHG'], row['FTAG'], row['FTR'])

print("Clean CSV saved as epl_clean.csv")
