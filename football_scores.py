import requests
from bs4 import BeautifulSoup

# URL of the page with football scores
url = "https://www.football-data.co.uk/englandm.php"
response = requests.get(url)

# Parse HTML
soup = BeautifulSoup(response.text, "html.parser")

# Example: find all links on the page
links = soup.find_all('a')
for link in links[:10]:  # show first 10 links
    print(link.text, "-", link.get('href'))
