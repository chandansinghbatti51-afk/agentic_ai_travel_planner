import json
from pathlib import Path


PROJECT_DIR = Path(__file__).resolve().parent.parent
PLACES_FILE = PROJECT_DIR / "data" / "processed" / "places_clean.json"


def load_places():
    """Load cleaned tourist places from JSON."""

    with open(PLACES_FILE, "r", encoding="utf-8") as file:
        places = json.load(file)

    return places
def discover_places(city, category=None, min_rating=0):
    """
    Discover tourist places based on city, category and rating.
    """

    places = load_places()

    matching_places = [
        place
        for place in places
        if place["city"].strip().lower() == city.strip().lower()
        and (
            category is None
            or place["type"].strip().lower() == category.strip().lower()
        )
        and place["rating"] >= min_rating
    ]

    matching_places.sort(
        key=lambda place: place["rating"],
        reverse=True
    )

    return matching_places