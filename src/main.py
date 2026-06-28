import os
import json
import sys
from pathlib import Path


if __package__ in (None, ""):
    sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from src.excel.state_workbook_builder import (
    build_state_workbook
)


ROOT_DIR = Path(__file__).resolve().parents[1]
STATES_TO_PROCESS = [
    "Pondicherry",
]


def main():

    with open(
        ROOT_DIR / "data" / "extracted" / "state_reports.json",
        "r",
        encoding="utf-8"
    ) as f:
        all_reports = json.load(f)

    states = [
        state
        for state in STATES_TO_PROCESS
        if state in all_reports
    ]

    print(f"Found {len(states)} states")

    missing_states = [
        state
        for state in STATES_TO_PROCESS
        if state not in all_reports
    ]

    for state in missing_states:
        print(f"Missing state in state_reports.json: {state}")

    for i, state in enumerate(states, start=1):

        print("\n" + "=" * 60)
        print(f"[{i}/{len(states)}] {state}")
        print("=" * 60)

        try:
            build_state_workbook(state)

        except Exception as e:

            print(
                f"FAILED STATE: {state}"
            )

            print(e)

    print("\nDONE")


if __name__ == "__main__":
    main()