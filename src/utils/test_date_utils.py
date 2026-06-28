from src.utils.date_utils import get_month, get_fy

tests = [
    "April, 2025",
    "March, 2026",
    "March(Pre), 2025",
    "March(Sup), 2024",
    "2026 - 27",
    "Click Here"
]

for t in tests:
    print(t)
    try:
        print("Month:", get_month(t))
        print("FY:", get_fy(t))
    except ValueError as e:
        print("Error:", e)
    print()