from abc import ABC, abstractmethod
from file_handler import CSVFile
from models.appointment import Appointment


class BaseManager(ABC):
    def __init__(self, filename, fields):
        self.fields = fields
        self.file = CSVFile("data/" + filename, fields)

    @abstractmethod
    def make_record(self, row):
        pass

    def validate(self, data):
        return None

    def get_all(self):
        records = []
        for row in self.file.read_all():
            records.append(self.make_record(row))
        return records

    def find_by_id(self, record_id):
        for row in self.file.read_all():
            if row["id"] == record_id:
                return self.make_record(row)
        return None

    def add(self, data):
        if self.find_by_id(data["id"]) is not None:
            return "Error: ID already exists."
        error = self.validate(data)
        if error:
            return error
        record = self.make_record(data)
        self.file.append(record.to_dict())
        return None

    def update(self, record_id, changes):
        rows = self.file.read_all()
        for row in rows:
            if row["id"] == record_id:
                new_data = row.copy()
                new_data.update(changes)
                error = self.validate(new_data)
                if error:
                    return error
                row.update(changes)
                self.file.write_all(rows)
                return None
        return "Error: ID not found."

    def change_id(self, old_id, new_id):
        if self.find_by_id(new_id) is not None:
            return "Error: new ID already exists."
        rows = self.file.read_all()
        for row in rows:
            if row["id"] == old_id:
                row["id"] = new_id
                self.file.write_all(rows)
                return None
        return "Error: ID not found."

    def replace_in_appointments(self, column, old_id, new_id):
        appointments = CSVFile("data/appointments.csv", Appointment.FIELDS)
        rows = appointments.read_all()
        for row in rows:
            if row[column] == old_id:
                row[column] = new_id
        appointments.write_all(rows)

    def delete(self, record_id):
        rows = self.file.read_all()
        remaining = []
        for row in rows:
            if row["id"] != record_id:
                remaining.append(row)
        if len(remaining) == len(rows):
            return "Error: ID not found."
        self.file.write_all(remaining)
        return None

    def search(self, keyword):
        keyword = keyword.lower()
        found = []
        for row in self.file.read_all():
            for value in row.values():
                if keyword in value.lower():
                    found.append(self.make_record(row))
                    break
        return found
