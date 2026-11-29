import json

# Load student records
with open("data/students.json", "r") as file:
    students = json.load(file)


# Main menu
while True:
    print("\n========== GradeScope ==========")
    print("1. Search Student")
    print("2. Calculate GWA")
    print("3. Academic Ranking")
    print("4. Honors Screening")
    print("5. Subject Analyzer")
    print("6. Section Analyzer")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        search = input("Enter student ID or name: ").strip().lower()

        if not search:
            print("Search cannot be empty.")
            continue

        found = False

        for student in students:
            if search == str(student["id"]) or search in student["name"].lower():
                print("\nStudent Found!")
                print("ID:", student["id"])
                print("Name:", student["name"])
                print("Section:", student["section"])
                found = True
                break

        if not found:
            print("Student not found.")

    elif choice == "2":
        search = input("Enter student ID or name: ").strip().lower()

        if not search:
            print("Search cannot be empty.")
            continue

        found = False

        for student in students:
            if search == str(student["id"]) or search in student["name"].lower():
                grades = student["subjects"].values()
                gwa = sum(grades) / len(student["subjects"])

                print("\nStudent:", student["name"])
                print("Section:", student["section"])
                print("GWA:", round(gwa, 2))

                found = True
                break

        if not found:
            print("Student not found.")

    elif choice == "3":
        ranked_students = sorted(
            students,
            key=lambda student: sum(student["subjects"].values()) / len(student["subjects"])
        )

        print("\n========== Academic Ranking ==========")

        rank = 1

        for student in ranked_students:
            gwa = sum(student["subjects"].values()) / len(student["subjects"])

            print(rank, "-", student["name"], "|", student["section"], "| GWA:", round(gwa, 2))
            rank += 1

    elif choice == "4":
        print("\n========== Honors Screening ==========")

        honors_students = []

        for student in students:
            gwa = sum(student["subjects"].values()) / len(student["subjects"])

            if gwa <= 1.50:
                honors_students.append(student)

        if honors_students:
            for student in honors_students:
                gwa = sum(student["subjects"].values()) / len(student["subjects"])

                print(student["name"], "|", student["section"], "| GWA:", round(gwa, 2))
        else:
            print("No students qualified for honors.")

    elif choice == "5":
        print("\n========== Subject Analyzer ==========")

        subject_totals = {}

        for student in students:
            for subject, grade in student["subjects"].items():
                if subject not in subject_totals:
                    subject_totals[subject] = []

                subject_totals[subject].append(grade)

        subject_averages = {}

        for subject, grades in subject_totals.items():
            average = sum(grades) / len(grades)
            subject_averages[subject] = average

        for subject, average in subject_averages.items():
            print(subject, "| Average:", round(average, 2))

        best_subject = min(subject_averages, key=subject_averages.get)
        worst_subject = max(subject_averages, key=subject_averages.get)

        print("\nBest-performing subject:", best_subject,
              "| Average:", round(subject_averages[best_subject], 2))

        print("Lowest-performing subject:", worst_subject,
              "| Average:", round(subject_averages[worst_subject], 2))

    elif choice == "6":
        print("\n========== Section Analyzer ==========")

        section_totals = {}

        for student in students:
            section = student["section"]
            gwa = sum(student["subjects"].values()) / len(student["subjects"])

            if section not in section_totals:
                section_totals[section] = []

            section_totals[section].append(gwa)

        section_averages = {}

        for section, grades in section_totals.items():
            average = sum(grades) / len(grades)
            section_averages[section] = average

        ranked_sections = sorted(section_averages.items(), key=lambda item: item[1])

        for section, average in ranked_sections:
            print(section, "| Average GWA:", round(average, 2))

        best_section = min(section_averages, key=section_averages.get)

        print("\nBest-performing section:", best_section,
              "| Average GWA:", round(section_averages[best_section], 2))

    elif choice == "7":
        print("Thank you for using GradeScope!")
        break

    else:
        print("Invalid choice. Please try again.")