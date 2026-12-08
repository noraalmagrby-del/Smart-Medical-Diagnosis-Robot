
# ==========================================
#       SMART MEDICAL DIAGNOSIS ROBOT
# ==========================================

def medical_robot():

    print("=" * 50)
    print("       SMART MEDICAL DIAGNOSIS ROBOT")
    print("=" * 50)

    print("\nWelcome to the Smart Medical Diagnosis System")

    # Patient Information
    name = input("\nEnter Patient Name: ")

    while True:
        try:
            age = int(input("Enter Patient Age: "))
            if age > 0:
                break
            print("Please enter a valid age.")
        except ValueError:
            print("Please enter numbers only.")

    # Symptoms Menu
    print("\n========== SYMPTOMS MENU ==========")
    print("1. Headache")
    print("2. Fever")
    print("3. Cough")
    print("4. Sore Throat")
    print("5. Stomach Pain")
    print("6. Fatigue")
    print("7. Shortness of Breath")
    print("8. Nausea")
    print("9. Dizziness")
    print("===================================")

    symptoms = input(
        "\nEnter symptom numbers separated by commas: "
    )

    try:
        selected = {
            int(x.strip()) for x in symptoms.split(",")
        }

        if not selected or not selected.issubset(set(range(1, 10))):
            raise ValueError

    except ValueError:
        print("Invalid symptom selection.")
        return

    # Analyze Symptoms
    print("\nAnalyzing Patient Symptoms...")

    if 7 in selected:
        diagnosis = "Breathing difficulty - Urgent evaluation needed"
        advice = "Seek emergency medical care immediately."

    elif 2 in selected and 3 in selected:
        diagnosis = "Possible respiratory infection"
        advice = "Consult a healthcare professional."

    elif 2 in selected and 4 in selected:
        diagnosis = "Possible throat infection"
        advice = "Visit a doctor for examination."

    elif 5 in selected and 8 in selected:
        diagnosis = "Possible digestive problem"
        advice = "Seek medical evaluation."

    elif 1 in selected and 9 in selected:
        diagnosis = "Headache with dizziness"
        advice = "Get medical evaluation."

    elif 1 in selected and 6 in selected:
        diagnosis = "Headache and fatigue"
        advice = "Rest and seek medical advice if symptoms persist."

    else:
        diagnosis = "Symptoms require further assessment"
        advice = "Consult a healthcare professional."

    # Medical Report
    print("\n" + "=" * 50)
    print("             MEDICAL REPORT")
    print("=" * 50)

    print("Patient Name:", name)
    print("Patient Age:", age)
    print("Selected Symptoms:", sorted(selected))
    print("-----------------------------------")
    print("Possible Assessment:", diagnosis)
    print("Medical Advice:", advice)

    print("=" * 50)
    print("Thank you for using our medical robot!")
    print("=" * 50)

    print("\nDISCLAIMER:")
    print("This program is for educational purposes only.")
    print("It does not provide a confirmed medical diagnosis.")


# Run Program
medical_robot()
