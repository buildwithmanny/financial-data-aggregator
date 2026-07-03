import csv
import json
from pathlib import Path


def file_exists(file_path):
    return Path(file_path).exists()


def load_csv(file_path):
    if not file_exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    with open(file_path, "r", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def load_json(file_path):
    if not file_exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def get_record_count(records):
    return len(records)