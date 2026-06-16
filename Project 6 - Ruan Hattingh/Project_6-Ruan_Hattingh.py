# === CITYHEALTH CLINIC — APPOINTMENT MANAGER ===

# Initial patient records stored as tuples (name, age, condition, doctor)
appointments = [
    ('Zanele Mokoena', 34, 'Flu', 'Dr Naidoo'),
    ('Thabo Sithole', 28, 'Back Pain', 'Dr Adams'),
    ('Mpho Dlamini', 40, 'Diabetes', 'Dr Patel')
]

# Function to add a new patient
def add_patient(appointments, patient_tuple):
    appointments.append(patient_tuple)   # append new patient to list
    return appointments

# Function to show all appointments
def show_appointments(appointments):
    if not appointments:
        print("No appointments booked.")
    else:
        for i, patient in enumerate(appointments, start=1):
            # tuple indexing used to access fields
            print(f"{i}. {patient[0]} | Age: {patient[1]} | Condition: {patient[2]} | {patient[3]}")

# Function to cancel an appointment by patient name
def cancel_appointment(appointments, name):
    for patient in appointments:
        if patient[0] == name:   # check name field
            appointments.remove(patient)
            print(f"Appointment for {name} has been cancelled.")
            return
    print("Patient not found.")

def sort_appointments(appointments):
    # sorted() with key on patient name (index 0)
    return sorted(appointments, key=lambda p: p[0])

def search_by_doctor(appointments, doctor_name):
    found = [p for p in appointments if p[3] == doctor_name]
    if found:
        print(f"Patients seeing {doctor_name}:")
        for patient in found:
            print(f"- {patient[0]} | Age: {patient[1]} | Condition: {patient[2]}")
    else:
        print(f"No patients found for {doctor_name}.")

# Menu loop
while True:
    print("\n=== CITYHEALTH CLINIC — APPOINTMENT MANAGER ===")
    print("1. View appointments")
    print("2. Add patient")
    print("3. Cancel appointment")
    print("4. Sort appointments by name")
    print("5. Search by doctor")
    print("6. Exit")
    
    choice = input("> ")
    
    if choice == "1":
        show_appointments(appointments)
    elif choice == "2":
        name = input("Enter patient name: ")
        age = int(input("Enter patient age: "))
        condition = input("Enter patient condition: ")
        doctor = input("Enter doctor name: ")
        new_patient = (name, age, condition, doctor)
        add_patient(appointments, new_patient)
        print(f"Patient {name} added successfully.")
    elif choice == "3":
        name = input("Enter patient name to cancel: ")
        cancel_appointment(appointments, name)
    elif choice == "4":
        appointments = sort_appointments(appointments)
        print("Appointments sorted alphabetically by patient name.")
    elif choice == "5":
        doctor_name = input("Enter doctor name to search: ")
        search_by_doctor(appointments, doctor_name)
    elif choice == "6":
        print("Exiting Appointment Manager. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")
