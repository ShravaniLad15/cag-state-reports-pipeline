import requests
from bs4 import BeautifulSoup

url = "https://cag.gov.in/en/state-accounts-report"

response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

for link in soup.find_all("a", href=True):
    href = link["href"]
    text = link.get_text(strip=True)

    if text and text in [
        "Andhra Pradesh",
        "Assam",
        "Bihar",
        "Gujarat",
        "Karnataka"
    ]:
        print(text)
        print(href)
        print("-" * 50)