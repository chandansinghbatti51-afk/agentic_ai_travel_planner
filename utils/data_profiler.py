
import json
from pathlib import Path


# Project data directory
DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def inspect_json(file_name):
    """
    Inspect a JSON file and display its basic structure.
    """

    file_path = DATA_DIR / file_name

    print("\n" + "=" * 50)
    print(f"INSPECTING: {file_name}")
    print("=" * 50)

    # Step 1: Check whether file exists
    if not file_path.exists():
        print("ERROR: File does not exist!")
        return

    try:
        # Step 2: Load JSON data
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        # Step 3: Identify structure
        print("JSON loaded successfully!")
        print("Top-level type:", type(data).__name__)

        # Step 4: Count records and inspect fields
        if isinstance(data, list):
            print("Total records:", len(data))

            if data and isinstance(data[0], dict):
                print("Available fields:", list(data[0].keys()))
                print("First record:", data[0])

        elif isinstance(data, dict):
            print("Top-level keys:", list(data.keys()))

            for key, value in data.items():
                if isinstance(value, list):
                    print(f"{key}: {len(value)} records")

            print("Sample data:", str(data)[:1000])

        else:
            print("Unexpected JSON structure.")

    except json.JSONDecodeError as error:
        print("Invalid JSON:", error)

    except OSError as error:
        print("File reading error:", error)


def main():
    files = [
        "flights.json",
        "hotels.json",
        "places.json"
    ]

    for file_name in files:
        inspect_json(file_name)


if __name__ == "__main__":
    main()
