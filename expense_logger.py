import csv
from datetime import datetime
from pathlib import Path

FILENAME = "expense.csv"

def add_expense(description, category, amount):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    file_exists = Path(FILENAME).exists()

    with open(FILENAME, "a", newline="", encoding="utf-8") as file: 
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(["description", "category", "amount", "timestamp"])

        writer.writerow([description, category, amount, timestamp])

    return timestamp