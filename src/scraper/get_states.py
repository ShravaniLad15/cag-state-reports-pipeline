import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import json

BASE_URL = "https://cag.gov.in/en/state-accounts-report"

response = requests.get(BASE_URL)
soup = BeautifulSoup(response.text, "html.parser")

states = []

for link in soup.find_all("a", href=True):
    href = link["href"]
    text = link.get_text(strip=True)

    if "state-accounts-report?defuat_state_id=" in href:
        full_url = urljoin("https://cag.gov.in", href)

        states.append({
            "state": text,
            "url": full_url
        })

seen = set()
unique_states = []

for state in states:
    if state["url"] not in seen:
        seen.add(state["url"])
        unique_states.append(state)

with open("data/extracted/states.json", "w", encoding="utf-8") as f:
    json.dump(unique_states, f, indent=4)

print(f"Saved {len(unique_states)} states")