# Hospital Management System

Python OOP console app. Records are stored permanently in CSV files.

## Run

    python main.py

## Structure

- main.py: menus (Patient / Doctor / Appointment)
- file_handler.py: CSVFile class (create, read, append, rewrite)
- models/: Patient, Doctor, Appointment (plain classes)
- managers/base_manager.py: PARENT class with the shared work (add, update, delete, search...)
- managers/patient_manager.py, doctor_manager.py, appointment_manager.py: CHILD classes
- data/: patients.csv, doctors.csv, appointments.csv (created automatically)

## Inheritance and abstraction used

PatientManager, DoctorManager and AppointmentManager inherit from BaseManager.
Children override make_record(), validate() and change_id() with super().
BaseManager is an abstract class (ABC). make_record() is an abstract method, so every child must write it.
