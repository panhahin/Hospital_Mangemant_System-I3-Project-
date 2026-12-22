from managers.base_manager import BaseManager
from models.patient import Patient


class PatientManager(BaseManager):
    def __init__(self):
        super().__init__("patients.csv", Patient.FIELDS)

    def make_record(self, row):
        return Patient(row["id"], row["name"], row["age"],
                       row["gender"], row["phone"], row["address"])

    def validate(self, data):
        if not data["age"].isdigit():
            return "Error: age must be a number."
        return None

    def change_id(self, old_id, new_id):
        error = super().change_id(old_id, new_id)
        if error is None:
            self.replace_in_appointments("patient_id", old_id, new_id)
        return error
