import json
from pathlib import Path


PROJECT_DIR = Path(__file__).resolve().parent.parent
FLIGHTS_FILE = PROJECT_DIR / "data" / "processed" / "flights_clean.json"


def load_flights():
    """Load cleaned flight records from JSON."""

    with open(FLIGHTS_FILE, "r", encoding="utf-8") as file:
        flights = json.load(file)

    return flights
def search_flights(from_city, to_city):
    """
    Search flights between two cities.
    Return matching flights sorted by price.
    """

    flights = load_flights()

    matching_flights = [
        flight
        for flight in flights
        if flight["from"].strip().lower() == from_city.strip().lower()
        and flight["to"].strip().lower() == to_city.strip().lower()
    ]

    matching_flights.sort(key=lambda flight: flight["price"])

    return matching_flights