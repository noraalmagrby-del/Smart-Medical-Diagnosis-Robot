
import json
from datetime import datetime


# الكلاس الأساسي
class Person:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_info(self):
        print("Patient Name:", self.name)
        print("Patient Age:", self.age)


# كلاس المريض يرث من Person
class Patient(Person):

    def __init__(self, name, age, symptoms):
        super().__init__(name, age)
        self.symptoms = symptoms


# كلاس الروبوت الطبي
class MedicalDiagnosisRobot:

    def diagnose(self, symptoms):

        if "fever" in symptoms and "cough" in symptoms:
            return "Possible respiratory infection"

        elif "headache" in symptoms and "dizziness" in symptoms:
            return "Possible need for medical evaluation"

        elif "stomach pain" in symptoms and "nausea" in symptoms:
            return "Possible digestive problem"

        elif "shortness of breath" in symptoms:
            return "Urgent medical evaluation is needed"

        else:
            return "Symptoms need further evaluation"

    def show_result(self, patient, result):

        print("\n----- Medical Report -----")
        patient.display_info()
        print("Symptoms:", patient.symptoms)
        print("Result:", result)
        print("Date:", datetime.now().strftime("%Y-%m-%d %H:%M"))


# دالة استقبال الأعراض
def get_symptoms():

    print("\nChoose your symptoms:")
    print("1. Fever")
    print("2. Cough")
    print("3. Headache")
    print("4. Dizziness")
    print("5. Stomach pain")
    print("6. Nausea")
    print("7. Shortness of breath")

    choices = {
        "1": "fever",
        "2": "cough",
        "3": "headache",
        "4": "dizziness",
        "5": "stomach pain",
        "6": "nausea",
        "7": "shortness of breath"
    }

    symptoms = []

    while True:
        choice = input("Enter symptom number (0 to finish): ")

        if choice == "0":
            break

        elif choice in choices:
            symptoms.append(choices[choice])

        else:
            print("Invalid choice, try again.")

    return symptoms


# دالة حفظ التقرير
def save_report(patient, result):

    report = {
        "name": patient.name,
        "age": patient.age,
        "symptoms": patient.symptoms,
        "result": result,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M")
    }

    with open("medical_report.json", "w") as file:
        json.dump(report, file, indent=4)

    print("\nReport saved successfully!")


# الدالة الرئيسية
def main():

    print("Welcome to Smart Medical Diagnosis Robot")

    try:
        name = input("Enter patient name: ")
        age = int(input("Enter patient age: "))

        if age <= 0:
            print("Age must be greater than zero.")
            return

        symptoms = get_symptoms()

        if not symptoms:
            print("No symptoms were entered.")
            return

        # إنشاء كائن من Patient
        patient = Patient(name, age, symptoms)

        # إنشاء كائن من MedicalDiagnosisRobot
        robot = MedicalDiagnosisRobot()

        result = robot.diagnose(patient.symptoms)

        robot.show_result(patient, result)

        save_report(patient, result)

    except ValueError:
        print("Please enter a valid age.")


main()

