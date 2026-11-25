
import json
from pathlib import Path
from collections import Counter
from datetime import datetime


DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def load_dataset(file_name):
    """Load and return JSON records."""

    file_path = DATA_DIR / file_name

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def check_missing_values(records, fields):
    """Identify missing and empty fields."""

    print("\nMISSING VALUE ANALYSIS")

    for field in fields:
        missing = sum(
            record.get(field) is None
            or (
                isinstance(record.get(field), str)
                and not record.get(field).strip()
            )
            for record in records
        )

        print(f"{field}: {missing} missing")


def check_duplicate_ids(records, id_field):
    """Identify duplicate identifiers."""

    print("\nDUPLICATE ID ANALYSIS")

    ids = [record.get(id_field) for record in records]

    counts = Counter(ids)

    duplicates = {
        key: count
        for key, count in counts.items()
        if key is None or count > 1
    }

    if duplicates:
        print("Duplicate or missing IDs:", duplicates)
    else:
        print("No duplicate IDs found.")


def check_flights(records):
    """Validate flight-specific fields."""

    print("\nFLIGHT VALIDATION")

    for index, flight in enumerate(records):

        price = flight.get("price")

        if (
            not isinstance(price, (int, float))
            or isinstance(price, bool)
            or price <= 0
        ):
            print(f"Invalid price at record {index}")

        try:
            departure = datetime.fromisoformat(
                flight["departure_time"]
            )

            arrival = datetime.fromisoformat(
                flight["arrival_time"]
            )

            if arrival <= departure:
                print(f"Invalid flight duration at record {index}")

        except (ValueError, TypeError, KeyError):
            print(f"Invalid timestamp at record {index}")


def check_hotels(records):
    """Validate hotel-specific fields."""

    print("\nHOTEL VALIDATION")

    for index, hotel in enumerate(records):

        price = hotel.get("price_per_night")
        stars = hotel.get("stars")

        if (
            not isinstance(price, (int, float))
            or isinstance(price, bool)
            or price <= 0
        ):
            print(f"Invalid hotel price at record {index}")

        if (
            not isinstance(stars, int)
            or isinstance(stars, bool)
            or not 1 <= stars <= 5
        ):
            print(f"Invalid hotel stars at record {index}")


def check_places(records):
    """Validate place-specific fields."""

    print("\nPLACE VALIDATION")

    for index, place in enumerate(records):

        rating = place.get("rating")

        if (
            not isinstance(rating, (int, float))
            or isinstance(rating, bool)
            or not 0 <= rating <= 5
        ):
            print(f"Invalid place rating at record {index}")


def main():

    # Flights
    flights = load_dataset("flights.json")

    print("\n========== FLIGHTS ==========")

    check_missing_values(
        flights,
        [
            "flight_id",
            "airline",
            "from",
            "to",
            "departure_time",
            "arrival_time",
            "price"
        ]
    )

    check_duplicate_ids(flights, "flight_id")
    check_flights(flights)

    # Hotels
    hotels = load_dataset("hotels.json")

    print("\n========== HOTELS ==========")

    check_missing_values(
        hotels,
        [
            "hotel_id",
            "name",
            "city",
            "stars",
            "price_per_night",
            "amenities"
        ]
    )

    check_duplicate_ids(hotels, "hotel_id")
    check_hotels(hotels)

    # Places
    places = load_dataset("places.json")

    print("\n========== PLACES ==========")

    check_missing_values(
        places,
        [
            "place_id",
            "name",
            "city",
            "type",
            "rating"
        ]
    )

    check_duplicate_ids(places, "place_id")
    check_places(places)


if __name__ == "__main__":
    main()
