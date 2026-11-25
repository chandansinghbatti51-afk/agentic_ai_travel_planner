
import json

from utils.data_cleaner import run_pipeline, PROCESSED_DIR


def test_pipeline_creates_output_files():
    # Execute the complete pipeline
    run_pipeline()

    expected_files = [
        "flights_clean.json",
        "hotels_clean.json",
        "places_clean.json",
        "rejected_records.json",
        "quality_report.json"
    ]

    for file_name in expected_files:
        file_path = PROCESSED_DIR / file_name

        assert file_path.exists(), (
            f"Missing output file: {file_name}"
        )


def test_pipeline_record_counts():
    run_pipeline()

    datasets = {
        "flights_clean.json": 30,
        "hotels_clean.json": 40,
        "places_clean.json": 40
    }

    for file_name, expected_count in datasets.items():

        file_path = PROCESSED_DIR / file_name

        with open(file_path, "r", encoding="utf-8") as file:
            records = json.load(file)

        assert len(records) == expected_count, (
            f"{file_name}: expected {expected_count}, "
            f"got {len(records)}"
        )


def test_pipeline_quality_report():
    run_pipeline()

    report_path = PROCESSED_DIR / "quality_report.json"

    with open(report_path, "r", encoding="utf-8") as file:
        report = json.load(file)

    assert report["datasets"]["flights"]["valid_records"] == 30
    assert report["datasets"]["hotels"]["valid_records"] == 40
    assert report["datasets"]["places"]["valid_records"] == 40


def test_pipeline_rejected_records():
    run_pipeline()

    rejected_path = PROCESSED_DIR / "rejected_records.json"

    with open(rejected_path, "r", encoding="utf-8") as file:
        rejected = json.load(file)

    assert isinstance(rejected, list)
    assert len(rejected) == 0
