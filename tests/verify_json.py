
import json
from pathlib import Path

processed_dir = Path("data/processed")

files = [
    "flights_clean.json",
    "hotels_clean.json",
    "places_clean.json"
]

for filename in files:
    file_path = processed_dir / filename

    with open(file_path, "r", encoding="utf-8") as file:
        records = json.load(file)

    print(f"{filename}: {len(records)} records")
