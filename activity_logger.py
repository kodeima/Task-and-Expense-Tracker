import csv
from datetime import datetime
from pathlib import Path

FILENAME = "activity_log.csv"

def log_activity(action):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    file_exists = Path(FILENAME).exists()

    with open(FILENAME, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(["action", "timestamp"])

        writer.writerow([action, timestamp])

    return timestamp