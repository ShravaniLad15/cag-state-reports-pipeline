import requests
from bs4 import BeautifulSoup

url = "https://cag.gov.in/en/state-accounts-report?defuat_state_id=64"

response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

pdfs = []

for link in soup.find_all("a", href=True):
    href = link["href"]

    if ".pdf" in href.lower():
        pdfs.append(href)

print(f"Found {len(pdfs)} PDFs\n")

for pdf in pdfs[:20]:
    print(pdf)