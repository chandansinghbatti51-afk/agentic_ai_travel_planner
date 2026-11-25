
import json
from pathlib import Path
from datetime import datetime
from pydantic import ValidationError

from models.flight import Flight
from models.hotel import Hotel
from models.place import Place


# Project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_DIR / "data" / "raw"
PROCESSED_DIR = PROJECT_DIR / "data" / "processed"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)


def load_json(file_name):
    """Load raw JSON records."""

    file_path = RAW_DIR / file_name

    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, list):
        raise ValueError(f"{file_name} must contain a JSON list")

    return data


def normalize_city(value):
    """Normalize city names."""

    if not isinstance(value, str):
        return value

    return " ".join(value.strip().split()).title()


def normalize_text(value):
    """Remove unnecessary whitespace without changing case."""

    if isinstance(value, str):
        return " ".join(value.strip().split())

    return value


def validate_positive_number(value):
    """Check whether a value is a positive number."""

    return (
        isinstance(value, (int, float))
        and not isinstance(value, bool)
        and value > 0
    )


def validate_datetime(value):
    """Convert an ISO datetime string into a datetime object."""

    if not isinstance(value, str):
        raise ValueError("Timestamp must be a string")

    return datetime.fromisoformat(value)


def clean_flight(record):
    """Clean and validate one flight record."""

    item = record.copy()

    required_fields = [
        "flight_id",
        "airline",
        "from",
        "to",
        "departure_time",
        "arrival_time",
        "price"
    ]

    for field in required_fields:
        if field not in item or item[field] is None:
            raise ValueError(f"Missing field: {field}")

    for field in required_fields:
        if isinstance(item[field], str) and not item[field].strip():
            raise ValueError(f"Empty field: {field}")

    item["flight_id"] = normalize_text(item["flight_id"])
    item["airline"] = normalize_text(item["airline"])
    item["from"] = normalize_city(item["from"])
    item["to"] = normalize_city(item["to"])

    if item["from"] == item["to"]:
        raise ValueError("Departure and destination cannot be the same")

    if not validate_positive_number(item["price"]):
        raise ValueError("Invalid flight price")

    departure = validate_datetime(item["departure_time"])
    arrival = validate_datetime(item["arrival_time"])

    if arrival <= departure:
        raise ValueError("Arrival must be after departure")

    # Keep the original ISO representation in output.
    item["departure_time"] = departure.isoformat()
    item["arrival_time"] = arrival.isoformat()

    return item


def clean_hotel(record):
    """Clean and validate one hotel record."""

    item = record.copy()

    required_fields = [
        "hotel_id",
        "name",
        "city",
        "stars",
        "price_per_night",
        "amenities"
    ]

    for field in required_fields:
        if field not in item or item[field] is None:
            raise ValueError(f"Missing field: {field}")

    for field in required_fields:
        if isinstance(item[field], str) and not item[field].strip():
            raise ValueError(f"Empty field: {field}")

    item["hotel_id"] = normalize_text(item["hotel_id"])
    item["name"] = normalize_text(item["name"])
    item["city"] = normalize_city(item["city"])

    if (
        not isinstance(item["stars"], int)
        or isinstance(item["stars"], bool)
        or not 1 <= item["stars"] <= 5
    ):
        raise ValueError("Hotel stars must be an integer from 1 to 5")

    if not validate_positive_number(item["price_per_night"]):
        raise ValueError("Invalid hotel price")

    if not isinstance(item["amenities"], list):
        raise ValueError("Amenities must be a list")

    if not all(
        isinstance(a, str) and a.strip()
        for a in item["amenities"]
    ):
        raise ValueError("Amenities must contain non-empty strings")

    item["amenities"] = sorted({
        normalize_text(a).lower()
        for a in item["amenities"]
    })

    return item


def clean_place(record):
    """Clean and validate one tourist attraction."""

    item = record.copy()

    required_fields = [
        "place_id",
        "name",
        "city",
        "type",
        "rating"
    ]

    for field in required_fields:
        if field not in item or item[field] is None:
            raise ValueError(f"Missing field: {field}")

    for field in required_fields:
        if isinstance(item[field], str) and not item[field].strip():
            raise ValueError(f"Empty field: {field}")

    item["place_id"] = normalize_text(item["place_id"])
    item["name"] = normalize_text(item["name"])
    item["city"] = normalize_city(item["city"])
    item["type"] = normalize_text(item["type"]).lower()

    rating = item["rating"]

    if (
        not isinstance(rating, (int, float))
        or isinstance(rating, bool)
        or not 0 <= rating <= 5
    ):
        raise ValueError("Place rating must be between 0 and 5")

    return item


# def process_dataset(records, cleaner, id_field, dataset_name):
#     """Clean records and quarantine invalid or duplicate records."""

#     valid_records = []
#     rejected_records = []
#     seen_ids = set()

#     for index, record in enumerate(records):

#         try:
#             if not isinstance(record, dict):
#                 raise ValueError("Record must be a JSON object")

#             cleaned = cleaner(record)

#             record_id = cleaned[id_field]

#             if record_id in seen_ids:
#                 raise ValueError(f"Duplicate ID: {record_id}")

#             seen_ids.add(record_id)
#             valid_records.append(cleaned)

#         except (ValueError, TypeError, KeyError) as error:

#             rejected_records.append({
#                 "dataset": dataset_name,
#                 "record_index": index,
#                 "record": record,
#                 "reason": str(error)
#             })

#     return valid_records, rejected_records
def process_dataset(records, cleaner, model, id_field, dataset_name):
    """Clean, validate and quarantine dataset records."""

    valid_records = []
    rejected_records = []
    seen_ids = set()

    for index, record in enumerate(records):

        try:
            if not isinstance(record, dict):
                raise ValueError("Record must be a JSON object")

            # Step 1: Clean the raw record
            cleaned = cleaner(record)

            # Step 2: Validate using Pydantic
            validated = model.model_validate(cleaned)

            # Step 3: Convert back to JSON-compatible dictionary
            validated_record = validated.model_dump(
                by_alias=True,
                mode="json"
            )

            # Step 4: Check duplicate IDs
            record_id = validated_record[id_field]

            if record_id in seen_ids:
                raise ValueError(f"Duplicate ID: {record_id}")

            seen_ids.add(record_id)
            valid_records.append(validated_record)

        except (ValueError, TypeError, KeyError, ValidationError) as error:

            rejected_records.append({
                "dataset": dataset_name,
                "record_index": index,
                "record": record,
                "reason": str(error)
            })

    return valid_records, rejected_records

def save_json(file_name, data):
    """Save processed JSON data."""

    output_path = PROCESSED_DIR / file_name

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)


def run_pipeline():

    datasets = [
        {
            "name": "flights",
            "file": "flights.json",
            "cleaner": clean_flight,
            "model" : Flight,
            "id_field": "flight_id"
        },
        {
            "name": "hotels",
            "file": "hotels.json",
            "cleaner": clean_hotel,
            "model": Hotel,
            "id_field": "hotel_id"
        },
        {
            "name": "places",
            "file": "places.json",
            "cleaner": clean_place,
            "model" : Place,
            "id_field": "place_id"
        }
    ]

    report = {
        "pipeline": "Travel Dataset Cleaning",
        "datasets": {}
    }

    all_rejected = []

    for dataset in datasets:

        name = dataset["name"]

        print(f"\nProcessing {name}...")

        raw_records = load_json(dataset["file"])

        valid, rejected = process_dataset(
            raw_records,
            dataset["cleaner"],
            dataset["model"],
            dataset["id_field"],
            name
        )

        save_json(f"{name}_clean.json", valid)

        all_rejected.extend(rejected)

        total = len(raw_records)
        valid_count = len(valid)
        rejected_count = len(rejected)

        quality_percentage = (
            (valid_count / total) * 100
            if total > 0 else 0
        )

        report["datasets"][name] = {
            "total_records": total,
            "valid_records": valid_count,
            "rejected_records": rejected_count,
            "quality_percentage": round(quality_percentage, 2)
        }

        print("Total:", total)
        print("Valid:", valid_count)
        print("Rejected:", rejected_count)
        print("Quality:", round(quality_percentage, 2), "%")

    save_json("rejected_records.json", all_rejected)
    save_json("quality_report.json", report)

    print("\nPipeline completed successfully!")


if __name__ == "__main__":
    run_pipeline()
