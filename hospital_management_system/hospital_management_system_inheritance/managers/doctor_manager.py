from managers.base_manager import BaseManager
from models.doctor import Doctor


class DoctorManager(BaseManager):
    def __init__(self):
        super().__init__("doctors.csv", Doctor.FIELDS)

    def make_record(self, row):
        return Doctor(row["id"], row["name"], row["specialty"], row["phone"])

    def change_id(self, old_id, new_id):
        error = super().change_id(old_id, new_id)
        if error is None:
            self.replace_in_appointments("doctor_id", old_id, new_id)
        return error
