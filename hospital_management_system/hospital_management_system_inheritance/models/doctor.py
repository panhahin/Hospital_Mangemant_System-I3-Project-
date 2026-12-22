class Doctor:
    FIELDS = ["id", "name", "specialty", "phone"]

    def __init__(self, doctor_id, name, specialty, phone):
        self.id = doctor_id
        self.name = name
        self.specialty = specialty
        self.phone = phone

    def to_dict(self):
        return {"id": self.id, "name": self.name,
                "specialty": self.specialty, "phone": self.phone}

    def __str__(self):
        return (f"id: {self.id} | name: {self.name} | "
                f"specialty: {self.specialty} | phone: {self.phone}")
