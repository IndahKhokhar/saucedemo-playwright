"""Helpers that read external test data files for data-driven tests."""
import csv
import json
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def load_json(file_name):
    with open(DATA_DIR / file_name, encoding="utf-8") as fh:
        return json.load(fh)


def load_csv(file_name):
    """Returns a list of dicts, one per CSV row. Empty cells stay as ''."""
    with open(DATA_DIR / file_name, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def money(text):
    """Turns '$29.99' or 'Item total: $39.98' into a float 29.99 / 39.98."""
    return float(text.split("$")[-1].strip())
