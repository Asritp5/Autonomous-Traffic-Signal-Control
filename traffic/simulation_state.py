
import json
import os
import time

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATE_FILE = os.path.join(PROJECT_ROOT, "simulation_state.json")


def update_state(data):
    temp_file = STATE_FILE + ".tmp"

    with open(temp_file, "w") as file:
        json.dump(data, file)

    # Retry if Windows temporarily locks the destination file.
    for attempt in range(40):
        try:
            os.replace(temp_file, STATE_FILE)
            return
        except PermissionError:
            if attempt == 39:
                raise
            time.sleep(0.05)


def read_state():
    if not os.path.exists(STATE_FILE):
        return {}

    try:
        with open(STATE_FILE, "r") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return {}
