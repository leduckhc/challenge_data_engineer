import json


def save_statistics(statistics: dict):
    with open("statistics.json", "w") as f:
        json.dump(statistics, f)


def load_statistics() -> dict:
    with open("statistics.json", "r") as f:
        return json.load(f)
