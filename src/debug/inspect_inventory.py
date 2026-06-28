import json

with open(
    "data/extracted/state_reports.json",
    "r",
    encoding="utf-8"
) as f:
    data = json.load(f)

print("States:", len(data))

first_state = list(data.keys())[0]

print("\nState:", first_state)

print("\nFirst 5 reports:\n")

for report in data[first_state][:5]:
    print(report)