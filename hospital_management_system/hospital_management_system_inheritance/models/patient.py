class Patient:
    FIELDS = ["id", "name", "age", "gender", "phone", "address"]

    def __init__(self, patient_id, name, age, gender, phone, address):
        self.id = patient_id
        self.name = name
        self.age = age
        self.gender = gender
        self.phone = phone
        self.address = address

    def to_dict(self):
        return {"id": self.id, "name": self.name, "age": self.age,
                "gender": self.gender, "phone": self.phone,
                "address": self.address}

    def __str__(self):
        return (f"id: {self.id} | name: {self.name} | age: {self.age} | "
                f"gender: {self.gender} | phone: {self.phone} | "
                f"address: {self.address}")
