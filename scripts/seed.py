"""Carga datos de ejemplo para probar el dashboard."""
import random
import sys
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from expense_dashboard import repository
from expense_dashboard.database import init_db

SAMPLES = {
    "Food": (3, 40, ["Groceries", "Restaurant", "Coffee"]),
    "Transport": (2, 30, ["Bus pass", "Fuel", "Taxi"]),
    "Housing": (400, 600, ["Rent"]),
    "Utilities": (20, 90, ["Electricity", "Internet", "Water"]),
    "Health": (10, 80, ["Pharmacy", "Doctor"]),
    "Leisure": (8, 60, ["Cinema", "Streaming", "Concert"]),
    "Shopping": (15, 150, ["Clothes", "Books", "Gadgets"]),
}


def main(days=180, seed=42):
    random.seed(seed)
    init_db()
    ids = {name: cat_id for cat_id, name in repository.list_categories()}
    today = date.today()

    for offset in range(days):
        day = today - timedelta(days=offset)
        for _ in range(random.choice([0, 1, 1, 2])):
            category = random.choice([c for c in SAMPLES if c != "Housing"])
            low, high, descriptions = SAMPLES[category]
            repository.add_expense(
                round(random.uniform(low, high), 2),
                random.choice(descriptions),
                ids[category],
                day,
            )
        if day.day == 1:
            low, high, descriptions = SAMPLES["Housing"]
            repository.add_expense(
                round(random.uniform(low, high), 2), descriptions[0], ids["Housing"], day
            )


if __name__ == "__main__":
    main()
