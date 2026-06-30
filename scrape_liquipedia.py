import requests
from bs4 import BeautifulSoup

URL = "https://liquipedia.net/"

response = requests.get(URL)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")
element = soup.find(class_="wiki-card__link")

if element:
    print(element.get_text(strip=True))
else:
    print("No element with class 'wiki-card__link' found.")
