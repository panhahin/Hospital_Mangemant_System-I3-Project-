"""Hospital Management System - Group 3 (data stored in CSV files)."""
from managers.patient_manager import PatientManager
from managers.doctor_manager import DoctorManager
from managers.appointment_manager import AppointmentManager

UPDATE_OPTIONS = {
    "Patient": [("Name", "name"), ("Age", "age"), ("Gender", "gender"),
                ("Phone", "phone"), ("Address", "address"), ("ID", "id")],
    "Doctor": [("Name", "name"), ("Specialty", "specialty"),
               ("Phone", "phone"), ("ID", "id")],
    "Appointment": [("Patient ID", "patient_id"), ("Doctor ID", "doctor_id"),
                    ("Date", "date"), ("Time", "time"), ("Reason", "reason")],
}


def ask_fields(fields):
    data = {}
    for field in fields:
        data[field] = input(f"  {field}: ").strip()
    return data


def show(records):
    if len(records) == 0:
        print("  No records found.")
    for record in records:
        print("  " + str(record))


def update_record(title, manager):
    record_id = input("  Enter ID to update: ").strip()
    if manager.find_by_id(record_id) is None:
        print("Error: ID not found.")
        return

    options = UPDATE_OPTIONS[title]
    back_number = len(options) + 1

    while True:
        print(f"\n========== UPDATE {title.upper()} ==========\n")
        number = 1
        for label, field in options:
            print(f"{number}. Update {label}")
            number = number + 1
        print(f"{back_number}. Back\n")

        choice = input("Choose an option: ").strip()
        if choice == str(back_number):
            return
        if not choice.isdigit() or int(choice) < 1 or int(choice) > len(options):
            print("Invalid choice.")
            continue

        label, field = options[int(choice) - 1]
        value = input(f"  New {label}: ").strip()
        if value == "":
            print("Empty value. Nothing was changed.")
            continue

        if field == "id":
            error = manager.change_id(record_id, value)
            if error is None:
                record_id = value
        else:
            error = manager.update(record_id, {field: value})

        if error:
            print(error)
        else:
            print(f"{label} updated successfully.")


def operations_menu(title, manager):
    print(f"\n--- {title} Menu ---")
    print("1. Add  2. View all  3. Search  4. Update  5. Delete  0. Back")
    choice = input("Choose: ").strip()

    if choice == "1":
        data = ask_fields(manager.fields)
        if data["id"] == "":
            print("Error: ID is required.")
        else:
            error = manager.add(data)
            print(error or "Saved to CSV.")
    elif choice == "2":
        show(manager.get_all())
    elif choice == "3":
        keyword = input("  Keyword: ")
        show(manager.search(keyword))
    elif choice == "4":
        update_record(title, manager)
    elif choice == "5":
        record_id = input("  ID to delete: ").strip()
        error = manager.delete(record_id)
        print(error or "Deleted.")
    elif choice != "0":
        print("Invalid choice.")

    return choice != "0"


def main():
    patients = PatientManager()
    doctors = DoctorManager()
    appointments = AppointmentManager(patients, doctors)

    menus = {
        "1": ("Patient", patients),
        "2": ("Doctor", doctors),
        "3": ("Appointment", appointments),
    }

    while True:
        print("\n=== Hospital Management System ===")
        print("1. Patient  2. Doctor  3. Appointment  0. Exit")
        choice = input("Choose: ").strip()

        if choice == "0":
            break
        if choice not in menus:
            print("Invalid choice.")
            continue

        title, manager = menus[choice]
        if operations_menu(title, manager):
            again = input("\nPerform another operation? (y/n): ").strip().lower()
            if again != "y":
                break
    print("Goodbye!")


if __name__ == "__main__":
    main()
