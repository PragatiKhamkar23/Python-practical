
import threading

class Patient:
    def __init__(self, patient_id, patient_name, disease_name):
        self.patient_id = patient_id
        self.patient_name = patient_name
        self.disease_name = disease_name

    def registration(self):
        print("\n--- Patient Registration ---")
        print("Patient ID:", self.patient_id)
        print("Patient Name:", self.patient_name)
        print("Disease Name:", self.disease_name)

    def consultation(self):
        print("\n--- Consultation Details ---")
        print("Patient:", self.patient_name)
        print("Consultation Status: In Progress")


try:
    # Accept patient details
    pid = input("Enter Patient ID: ")

    if not pid.isdigit():
        raise ValueError("Patient ID must be numeric!")

    name = input("Enter Patient Name: ")

    if name.strip() == "":
        raise ValueError("Patient Name cannot be empty!")

    disease = input("Enter Disease Name: ")

    if disease.strip() == "":
        raise ValueError("Disease Name cannot be empty!")

    # Create Patient object
    p = Patient(pid, name, disease)

    # Create two threads
    t1 = threading.Thread(target=p.registration)
    t2 = threading.Thread(target=p.consultation)

    # Start threads
    t1.start()
    t2.start()

    # Wait for both threads
    t1.join()
    t2.join()

except ValueError as e:
    print("Error:", e)

except Exception as e:
    print("Unexpected Error:", e)
