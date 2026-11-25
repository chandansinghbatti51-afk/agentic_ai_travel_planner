import json
from pathlib import Path


PROJECT_DIR = Path(__file__).resolve().parent.parent
HOTELS_FILE = PROJECT_DIR / "data" / "processed" / "hotels_clean.json"


def load_hotels():
    """Load cleaned hotel records from JSON."""

    with open(HOTELS_FILE, "r", encoding="utf-8") as file:
        hotels = json.load(file)

    return hotels
def recommend_hotels(city, max_budget=None, min_stars=1):
    """
    Recommend hotels based on city, budget and minimum star rating.
    """

    hotels = load_hotels()

    matching_hotels = [
        hotel
        for hotel in hotels
        if hotel["city"].strip().lower() == city.strip().lower()
        and hotel["stars"] >= min_stars
        and (
            max_budget is None
            or hotel["price_per_night"] <= max_budget
        )
    ]

    matching_hotels.sort(
        key=lambda hotel: (-hotel["stars"], hotel["price_per_night"])
    )

    return matching_hotels