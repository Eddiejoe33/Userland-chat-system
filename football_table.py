import requests
from bs4 import BeautifulSoup
import csv

url = "https://www.football-data.co.uk/englandm.php"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

# Find the first table on the page
table = soup.find('table')

# Open CSV file to save data
with open('matches.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    
    # Loop through rows
    for row in table.find_all('tr'):
        cols = row.find_all('td')
        cols = [ele.text.strip() for ele in cols]
        if cols:  # skip empty rows
            writer.writerow(cols)
            print(cols)
