import json
import os

RUNTIME_FILE = "data/runtime_data.json"


def save_runtime(data: dict):
    if not os.path.exists("data"):
        os.makedirs("data")

    with open(RUNTIME_FILE, "w") as f:
        json.dump(data, f, indent=2)


def load_runtime():
    if not os.path.exists("data"):
        return {}

    if not os.path.exists(RUNTIME_FILE):
        return {}

    with open(RUNTIME_FILE, "r") as f:
        return json.load(f)
