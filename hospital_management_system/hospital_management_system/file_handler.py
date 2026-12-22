import csv
import os


class CSVFile:
    def __init__(self, path, fieldnames):
        self.path = path
        self.fieldnames = fieldnames
        self.create_if_missing()

    def create_if_missing(self):
        folder = os.path.dirname(self.path)
        if folder != "":
            os.makedirs(folder, exist_ok=True)
        if not os.path.exists(self.path):
            self.write_all([])

    def read_all(self):
        rows = []
        with open(self.path, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                rows.append(row)
        return rows

    def write_all(self, rows):
        with open(self.path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=self.fieldnames)
            writer.writeheader()
            for row in rows:
                writer.writerow(row)

    def append(self, row):
        self.create_if_missing()
        with open(self.path, "a", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=self.fieldnames)
            writer.writerow(row)
