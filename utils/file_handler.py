import csv
import shutil
import os


def save_csv(records, output_path):
    """
    Saves list of dictionaries to a CSV file.
    """

    if not records:
        print(f"No records found for {output_path}")
        return

    # Create folder if it doesn't exist
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    with open(output_path, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=records[0].keys())
        writer.writeheader()
        writer.writerows(records)


def save_valid_records(valid_records):
    """
    Saves valid records.
    """
    output_path = "data/processed/valid_transactions.csv"
    save_csv(valid_records, output_path)


def save_invalid_records(invalid_records):
    """
    Saves invalid records.
    """
    output_path = "data/rejected/rejected_transactions.csv"
    save_csv(invalid_records, output_path)


def archive_input_file(input_file):
    """
    Moves processed input file to archive folder.
    """

    archive_folder = "data/archive"

    os.makedirs(archive_folder, exist_ok=True)

    destination = os.path.join(
        archive_folder,
        os.path.basename(input_file)
    )

    shutil.move(input_file, destination)