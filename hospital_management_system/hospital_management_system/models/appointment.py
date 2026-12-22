class Appointment:
    FIELDS = ["id", "patient_id", "doctor_id", "date", "time", "reason"]

    def __init__(self, appointment_id, patient_id, doctor_id, date, time, reason):
        self.id = appointment_id
        self.patient_id = patient_id
        self.doctor_id = doctor_id
        self.date = date
        self.time = time
        self.reason = reason

    def to_dict(self):
        return {"id": self.id, "patient_id": self.patient_id,
                "doctor_id": self.doctor_id, "date": self.date,
                "time": self.time, "reason": self.reason}

    def __str__(self):
        return (f"id: {self.id} | patient_id: {self.patient_id} | "
                f"doctor_id: {self.doctor_id} | date: {self.date} | "
                f"time: {self.time} | reason: {self.reason}")
