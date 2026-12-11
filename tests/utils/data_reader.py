import csv
import json
import os

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "test_data")


def load_config():
    with open(os.path.join(DATA_DIR, "config.json"), "r", encoding="utf-8") as f:
        return json.load(f)


def load_csv(filename):
    path = os.path.join(DATA_DIR, filename)
    with open(path, "r", encoding="utf-8") as f:
        return list(csv.DictReader(f))
