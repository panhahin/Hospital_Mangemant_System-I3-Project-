from datetime import datetime
from managers.base_manager import BaseManager
from models.appointment import Appointment


class AppointmentManager(BaseManager):
    def __init__(self, patient_manager, doctor_manager):
        super().__init__("appointments.csv", Appointment.FIELDS)
        self.patients = patient_manager
        self.doctors = doctor_manager

    def make_record(self, row):
        return Appointment(row["id"], row["patient_id"], row["doctor_id"],
                           row["date"], row["time"], row["reason"])

    def doctor_is_busy(self, data):
        for row in self.file.read_all():
            if row["id"] == data["id"]:
                continue
            if (row["doctor_id"] == data["doctor_id"]
                    and row["date"] == data["date"]
                    and row["time"] == data["time"]):
                return True
        return False

    def validate(self, data):
        if self.patients.find_by_id(data["patient_id"]) is None:
            return "Error: patient ID does not exist."
        if self.doctors.find_by_id(data["doctor_id"]) is None:
            return "Error: doctor ID does not exist."
        try:
            datetime.strptime(data["date"], "%Y-%m-%d")
            datetime.strptime(data["time"], "%H:%M")
        except ValueError:
            return "Error: use date YYYY-MM-DD and time HH:MM."
        if self.doctor_is_busy(data):
            return "Error: this doctor already has an appointment at that date and time."
        return None
