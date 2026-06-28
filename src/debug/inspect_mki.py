import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

url = "https://cag.gov.in/en/state-accounts-report?defuat_state_id=64"

response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

mki_tab = soup.find(id="tab-360")

reports = []

for link in mki_tab.find_all("a", href=True):
    text = link.get_text(strip=True)

    if not text:
        continue

    if text.lower() == "download":
        continue

    href = urljoin("https://cag.gov.in", link["href"])

    reports.append({
        "label": text,
        "url": href
    })

print(f"Found {len(reports)} actual reports\n")

for report in reports[:20]:
    print(report)