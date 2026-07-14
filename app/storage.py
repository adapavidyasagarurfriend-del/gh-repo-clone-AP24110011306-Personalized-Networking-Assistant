import json
import os
from typing import Any

DATA_DIR = "data"
HISTORY_FILE = os.path.join(DATA_DIR, "history.json")
FEEDBACK_FILE = os.path.join(DATA_DIR, "feedback.json")


def ensure_data_files():
    """Create data folder and JSON files if they don't exist."""
    os.makedirs(DATA_DIR, exist_ok=True)

    if not os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "w") as f:
            json.dump([], f)

    if not os.path.exists(FEEDBACK_FILE):
        with open(FEEDBACK_FILE, "w") as f:
            json.dump([], f)


def load_json(path: str):
    ensure_data_files()
    with open(path, "r") as f:
        return json.load(f)


def save_json(path: str, data: Any):
    with open(path, "w") as f:
        json.dump(data, f, indent=4)


def save_history(item: dict):
    history = load_json(HISTORY_FILE)
    history.append(item)
    save_json(HISTORY_FILE, history)


def get_history():
    return load_json(HISTORY_FILE)


def save_feedback(item: dict):
    feedback = load_json(FEEDBACK_FILE)
    feedback.append(item)
    save_json(FEEDBACK_FILE, feedback)


def get_feedback():
    return load_json(FEEDBACK_FILE)