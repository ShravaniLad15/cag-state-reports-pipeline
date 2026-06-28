import json
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

with open("data/extracted/states.json", "r", encoding="utf-8") as f:
    states = json.load(f)

inventory = {}

for state in states:
    state_name = state["state"]
    state_url = state["url"]

    print(f"Processing {state_name}...")

    response = requests.get(state_url)
    soup = BeautifulSoup(response.text, "html.parser")

    mki_tab = soup.find(id="tab-360")

    if not mki_tab:
        print(f"Could not find MKI tab for {state_name}")
        continue

    reports = []

    for link in mki_tab.find_all("a", href=True):
        text = link.get_text(strip=True)

        if not text:
            continue

        if text.lower() == "download":
            continue

        reports.append({
            "label": text,
            "url": urljoin("https://cag.gov.in", link["href"])
        })

    inventory[state_name] = reports

with open("data/extracted/state_reports.json", "w", encoding="utf-8") as f:
    json.dump(inventory, f, indent=4)

print("\nInventory saved successfully.")