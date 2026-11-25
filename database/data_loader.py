import json
from pathlib import Path

from database.connection import get_connection


# Project directory
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Processed data directory
PROCESSED_DIR = PROJECT_DIR / "data" / "processed"


def load_json(filename):
    """Read and return records from a JSON file."""

    file_path = PROCESSED_DIR / filename

    with open(file_path, "r", encoding="utf-8") as file:
        records = json.load(file)

    return records

# Flights
def insert_flights(cursor, flights):
    """Insert flight records into PostgreSQL."""

    query = """
        INSERT INTO flights (
            flight_id,
            airline,
            from_city,
            to_city,
            departure_time,
            arrival_time,
            price
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """

    for flight in flights:
        cursor.execute(
            query,
            (
                flight["flight_id"],
                flight["airline"],
                flight["from"],
                flight["to"],
                flight["departure_time"],
                flight["arrival_time"],
                flight["price"]
            )
        )

    print(f"Inserted {len(flights)} flights.")
# Hotals    
def insert_hotels(cursor, hotels):
    """Insert hotel records into PostgreSQL."""

    query = """
        INSERT INTO hotels (
            hotel_id,
            name,
            city,
            stars,
            price_per_night,
            amenities
        )
        VALUES (%s, %s, %s, %s, %s, %s)
    """

    for hotel in hotels:
        cursor.execute(
            query,
            (
                hotel["hotel_id"],
                hotel["name"],
                hotel["city"],
                hotel["stars"],
                hotel["price_per_night"],
                hotel["amenities"]
            )
        )

    print(f"Inserted {len(hotels)} hotels.")


# Place 
def insert_places(cursor, places):
    """Insert tourist places into PostgreSQL."""

    query = """
        INSERT INTO places (
            place_id,
            name,
            city,
            type,
            rating
        )
        VALUES (%s, %s, %s, %s, %s)
    """

    for place in places:
        cursor.execute(
            query,
            (
                place["place_id"],
                place["name"],
                place["city"],
                place["type"],
                place["rating"]
            )
        )

    print(f"Inserted {len(places)} places.")

def main():
    """Load cleaned JSON data into PostgreSQL."""

    flights = load_json("flights_clean.json")
    hotels = load_json("hotels_clean.json")
    places = load_json("places_clean.json")

    connection = get_connection()

    try:
        with connection.cursor() as cursor:
            insert_flights(cursor, flights)
            insert_hotels(cursor, hotels)
            insert_places(cursor, places)

        connection.commit()
        print("\nAll datasets inserted successfully!")

    except Exception as error:
        connection.rollback()
        print("\nDatabase insertion failed!")
        print("Error:", error)

    finally:
        connection.close()


if __name__ == "__main__":
    main()